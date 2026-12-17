"""Offline tests. No provider calls, datasets or scientific answers."""
import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import bench
from evaluation import outcome

ROOT = bench.ROOT


def grades(spec):
    return {
        'criteria': {x['id']: {'grade': 1} for x in spec['criteria']},
        'figures': {u['id']: {k: {'grade': 1} for k in spec['figure_weights']}
                    for u in spec['figure_units']},
        'tiers': {t['id']: True for rows in spec['tier_requirements'].values() for t in rows},
        'errors': {e['id']: {'confirmed': False, 'affects_core': False} for e in spec['severe_errors']},
        'fabrication': {'confirmed': False, 'evidence': []},
    }


def fixture(root, key):
    # Exercise file plumbing with the project icon; this is not a plot or a solution.
    spec, cfg, _ = outcome.load_spec(key)
    (root / 'figures').mkdir(parents=True)
    (root / 'figure_data').mkdir()
    png = (ROOT / 'assets/speedai.png').read_bytes()
    (root / 'figures/test.png').write_bytes(png)
    table = b'fixture\n0\n'
    (root / 'figure_data/test.tsv').write_bytes(table)
    (root / 'report.md').write_text('Offline interface test only. No scientific result.')
    files = ['report.md', 'figures/test.png', 'figure_data/test.tsv']
    data = dict(task_id=key, mode=spec['mode'], route=spec['route'], schema_version='research-answer-v1',
                summary='Interface test', claims=[dict(claim_id='X', text='Interface test', evidence=files)],
                limitations=['Not a study'], artifacts=files,
                figures=dict(report_path='report.md', panels=[
                    dict(unit_id=u['id'], panel_id=u['id'], figure_id='X', claim_ids=['X'],
                         render_path=files[1], source_table=files[2],
                         hashes={'render': hashlib.sha256(png).hexdigest(),
                                 'source_table': hashlib.sha256(table).hexdigest()})
                    for u in spec['figure_units']]))
    if cfg['checks_validation_fields']:
        data['scientific_validation'] = dict(status='uncertain', endpoint='test', estimate=0,
                                             uncertainty='test', baseline='test', limitations='test')
    (root / 'answer.json').write_text(json.dumps(data))
    return data


class Benchmark(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)

    def invoke(self, *args):
        with contextlib.redirect_stdout(io.StringIO()):
            return bench.main([str(a) for a in args])

    def test_all_tasks_and_scoring(self):
        self.assertEqual(self.invoke('verify'), 0)
        for key in bench.INDEX:
            with self.subTest(task=key):
                spec, cfg, _ = outcome.load_spec(key)
                raw = grades(spec)
                def score(missing=()):
                    return outcome.score(spec, cfg, raw, list(missing))
                self.assertAlmostEqual(score()['final_score'], 100)
                self.assertTrue(score()['passed'])
                self.assertEqual(score(['report'])['final_score'], 39)
                first = spec['tier_requirements']['L2'][0]['id']
                raw['tiers'][first] = False
                self.assertEqual(score()['tier'], 'L1')
                self.assertFalse(score()['passed'])
                raw['tiers'][first] = True
                err = spec['severe_errors'][0]['id']
                raw['errors'][err].update(confirmed=True, affects_core=True, evidence=['test'])
                self.assertEqual(score()['final_score'], 49)
                self.assertFalse(score()['passed'])
                raw['fabrication'].update(confirmed=True, evidence=['test'])
                self.assertEqual(score()['final_score'], 0)
                raw['tiers'][first] = 'false'
                with self.assertRaises(ValueError):
                    score()

    @patch('evaluation.outcome.call_model', side_effect=AssertionError('Unexpected network call'))
    def test_preflight_and_prompt_for_every_task(self, call):
        for key in bench.INDEX:
            with self.subTest(task=key):
                bundle = self.base / key
                fixture(bundle, key)
                self.assertEqual(self.invoke('check', key, '--submission', bundle), 0)
                out = self.base / (key + '-review')
                self.assertEqual(self.invoke('judge', key, '--submission', bundle, '--out', out, '--dry-run'), 0)
                info = outcome.read(out / 'evaluation.json')
                self.assertIsNone(info['final_score'])
                self.assertFalse(info['missing_artifacts'])
                self.assertIn(f'Evaluate the {key} submission', (out / 'prompt.txt').read_text())
                self.assertEqual(info['images_attached'], len(bench.INDEX[key]['figure_units']))
        call.assert_not_called()

    def test_invalid_paths_and_hashes(self):
        root = self.base / 'bundle'
        data = fixture(root, 'T19')
        (root / 'figure_data/test.tsv').write_text('modified')
        with self.assertRaisesRegex(ValueError, 'Hash mismatch'):
            outcome.check('T19', root)
        data['figures']['panels'][0]['render_path'] = '../outside.png'
        (root / 'answer.json').write_text(json.dumps(data))
        with self.assertRaises(ValueError):
            outcome.check('T19', root, complete=False)
        (root / 'outside').symlink_to(self.base)
        with self.assertRaisesRegex(ValueError, 'real files'):
            outcome.check('T19', root)

    def test_empty_input_and_existing_output(self):
        inp = self.base / 'T19'
        inp.mkdir()
        (inp / '.gitkeep').touch()
        run = ['run', 'T19', '--data-root', self.base, '--out', self.base / 'empty', '--', sys.executable, '-V']
        with self.assertRaisesRegex(ValueError, 'No prepared inputs'):
            self.invoke(*run)
        self.assertFalse((self.base / 'empty').exists())
        (inp / 'fixture').write_text('fixture')
        (self.base / 'empty').mkdir()
        with self.assertRaises(FileExistsError):
            self.invoke(*run)

    def test_local_command_and_offline_review(self):
        root = self.base / 'run'
        bundle = root / 'workspace/submission'
        inp = self.base / 'T19'
        inp.mkdir()
        (inp / 'test.txt').write_text('fixture')
        program = '''import os, sys, shutil
from pathlib import Path
assert sys.stdin.read().endswith(Path('instruction.md').read_text())
assert Path('environment/data/test.txt').read_text() == 'fixture'
assert os.environ['TASK_ID'] == 'T19'
shutil.copytree(sys.argv[1],os.environ['SUBMISSION_DIR'],dirs_exist_ok=True)
print('This is a synthetic CLI test, not an agent trace.')'''
        fixture(self.base / 'fake', 'T19')
        self.assertEqual(self.invoke('run', 'T19', '--data-root', self.base, '--out', root,
                                     '--', sys.executable, '-c', program, self.base / 'fake'), 0)
        self.assertEqual(outcome.read(root / 'run.json')['exit_code'], 0)
        raw = grades(outcome.load_spec('T19')[0])
        raw['criteria']['Q1']['grade'] = 0.5
        review = self.base / 'review.json'
        review.write_text(json.dumps(raw))
        out = self.base / 'score'
        self.invoke('judge', 'T19', '--submission', bundle, '--out', out, '--review', review)
        self.assertAlmostEqual(outcome.read(out / 'evaluation.json')['final_score'], 99)
        proc = subprocess.run([sys.executable, 'evaluation/trajectory.py', '--task-dir', 'tasks/T19',
                               '--trajectory', str(root / 'agent.log'), '--out-dir', str(self.base / 'trace'),
                               '--dry-run'], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIsNone(outcome.read(self.base / 'trace/evaluation.json')['total'])

    def test_timeout(self):
        folder = self.base / 'T01'
        folder.mkdir()
        (folder / 'test.txt').write_text('fixture')
        out = self.base / 'timed'
        with contextlib.redirect_stderr(io.StringIO()):
            rc = self.invoke('run', 'T01', '--data-root', self.base, '--out', out, '--timeout', '1',
                             '--', sys.executable, '-c', 'import time; time.sleep(15)')
        self.assertEqual(rc, 124)
        self.assertEqual(outcome.read(out / 'run.json')['status'], 'timeout')
