#!/usr/bin/env python3
"""Portable entry point for the Codar-Bio-Bench v0.6.0 answer-only tasks."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
INDEX = json.loads((ROOT / 'tasks/index.json').read_text(encoding='utf-8'))
LIMIT = 7200


def require(ok, message):
    if not ok:
        raise ValueError(message)


def task_info(key):
    item = INDEX[key]
    path = ROOT / 'tasks' / key
    prompt = (path / 'instruction.md').read_bytes()
    require(hashlib.sha256(prompt).hexdigest() == item['instructions_sha256'],
            f'{key}: instruction checksum mismatch')
    return path, item, prompt


def verify():
    from evaluation.outcome import load_spec
    require(list(INDEX) == [f'T{i:02}' for i in range(1, 21)], 'Expected T01 through T20')
    criteria = units = 0
    for key in INDEX:
        path, item, prompt = task_info(key)
        spec, config, rubric = load_spec(key)
        require(item['version'] == '0.6.0' and item['route'] == spec['route'], key)
        require(item['figure_units'] == [x['id'] for x in spec['figure_units']], key)
        require(item['research_criteria'] == len(spec['criteria']), key)
        require(all(u.encode() in prompt for u in item['figure_units']), key)
        require(spec['route'].encode() in prompt and rubric and config['system_prompt'], key)
        for f in ['Dockerfile', 'requirements.lock.txt']:
            require((path / 'environment' / f).stat().st_size, f'{key}: empty {f}')
        criteria += len(spec['criteria'])
        units += len(spec['figure_units'])
    require((criteria, units) == (347, 62), 'Unexpected totals')
    print(f'{len(INDEX)} prompts verified | {criteria} research criteria | {units} figure units')
    print('Content check only; no input data, agent or model required.')


def run(key, data_root, out, command, timeout):
    task, item, prompt = task_info(key)
    require(1 <= timeout <= LIMIT, f'timeout must be between 1 and {LIMIT} seconds')
    require(command, 'Provide an agent command after --')
    data = data_root.resolve() / key
    require(data.is_dir() and not data.is_symlink(), f'Missing prepared inputs: {data}')
    files = []
    for p in data.rglob('*'):
        require(not p.is_symlink(), f'Input symlink not allowed: {p.name}')
        require(p.name not in ('source.json', 'tests', 'reference', '.git', '.env'),
                f'Not a solver-only export: {p.name}')
        if not p.is_dir() and p.name != '.gitkeep':
            require(p.is_file() and p.stat().st_size, f'Empty or invalid input: {p.name}')
            files.append(str(p.relative_to(data)))
    require(files, f'No prepared inputs in {data}. See docs/data.md; no files downloaded.')
    out = out.resolve()
    require(not out.is_relative_to(data), 'Output must be outside the input directory')
    out.mkdir(parents=True, exist_ok=False)
    ws = out / 'workspace'
    (ws / 'environment').mkdir(parents=True)
    (ws / 'submission').mkdir()
    (ws / 'instruction.md').write_bytes(prompt)
    for target in [ws / 'data', ws / 'environment/data']:
        target.symlink_to(data, target_is_directory=True)
    marker = task / 'environment/marker_knowledge.md'
    if marker.exists():
        shutil.copyfile(marker, ws / marker.name)
        shutil.copyfile(marker, ws / 'environment' / marker.name)
    preamble = ('This run uses a local workspace. Treat /workspace as the current directory. '
                'Read the provided inputs at ./data/ (also ./environment/data/). '
                'Write the four deliverables under ./submission/. Do not modify inputs.\n\n')
    (ws / 'prompt.md').write_text(preamble + prompt.decode('utf-8'), encoding='utf-8')
    env = dict(os.environ, TASK_ID=key, DATA_DIR=str(data), DATA_PATH=str(data),
               SUBMISSION_DIR=str(ws / 'submission'), INSTRUCTION_FILE=str(ws / 'instruction.md'))
    start = time.monotonic()
    record = dict(task_id=key, version=item['version'], instructions_sha256=item['instructions_sha256'],
                  timeout_seconds=timeout, input_files=sorted(files), status='launch_error')
    try:
        with (ws / 'prompt.md').open('rb') as inp, (out / 'agent.log').open('xb') as log:
            proc = subprocess.Popen(command, cwd=ws, stdin=inp, stdout=log, stderr=subprocess.STDOUT,
                                    start_new_session=True, env=env)
            try:
                code = proc.wait(timeout=timeout)
                record['status'] = 'exited'
            except (subprocess.TimeoutExpired, KeyboardInterrupt) as error:
                record['status'] = 'timeout' if isinstance(error, subprocess.TimeoutExpired) else 'interrupted'
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                proc.wait()
                code = 124 if record['status'] == 'timeout' else 130
            record['exit_code'] = proc.returncode
    finally:
        record['elapsed_seconds'] = round(time.monotonic() - start, 3)
        (out / 'run.json').write_text(json.dumps(record, indent=2) + '\n', encoding='utf-8')
    if code:
        print(f"Agent {record['status']}; see {out / 'agent.log'}", file=sys.stderr)
        return code if code > 0 else 1
    from evaluation.outcome import check
    check(key, ws / 'submission')
    print(f'Structural check passed: {ws / "submission"} (not a scientific score)')
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest='action', required=True)
    subs.add_parser('list', help='list tasks and active routes')
    subs.add_parser('verify', help='check prompts and scoring metadata without data')
    for action in ('show', 'run', 'check', 'judge'):
        p = subs.add_parser(action)
        p.add_argument('task', choices=list(INDEX), metavar='TASK')
        if action == 'run':
            p.add_argument('--data-root', type=Path, default=ROOT / 'data')
            p.add_argument('--out', type=Path, required=True, help='new directory for this run')
            p.add_argument('--timeout', type=int, default=LIMIT)
        if action in ('check', 'judge'):
            p.add_argument('--submission', type=Path, required=True)
        if action == 'judge':
            p.add_argument('--out', type=Path, required=True)
            modes = p.add_mutually_exclusive_group(required=True)
            modes.add_argument('--dry-run', action='store_true')
            modes.add_argument('--review', type=Path, help='raw rubric response JSON, not a final score')
            modes.add_argument('--live', action='store_true', help='send artifacts to the selected judge')
            p.add_argument('--model')
            p.add_argument('--base-url')
    args = list(sys.argv[1:] if argv is None else argv)
    cut = args.index('--') if '--' in args else len(args)
    a = parser.parse_args(args[:cut])
    if a.action != 'run' and cut < len(args):
        parser.error('Only run accepts an external command')
    if a.action == 'list':
        for key, t in INDEX.items():
            print(f"{key}  {t['family']:<12} {t['route']:<10} {t['title']}")
    elif a.action == 'show':
        print(task_info(a.task)[2].decode('utf-8'), end='')
    elif a.action == 'verify':
        verify()
    elif a.action == 'run':
        return run(a.task, a.data_root, a.out, args[cut+1:], a.timeout)
    else:
        from evaluation import outcome
        if a.action == 'check':
            outcome.check(a.task, a.submission)
            print('Structural check passed. This is not a score.')
        else:
            return outcome.judge(a)
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError, TypeError, RuntimeError) as exc:
        sys.exit(f'Error: {exc}')
