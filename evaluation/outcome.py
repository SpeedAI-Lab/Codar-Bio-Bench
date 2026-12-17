"""Submission preflight, optional evidence review, and offline score replay."""
import hashlib
import json
import os
from pathlib import Path
import re
import urllib.request
from urllib.parse import urlsplit

from . import grading

BASE = Path(__file__).resolve().parent
REPORTS = {'report.md', 'report.html', 'report.pdf'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    def reject(value):
        raise ValueError(f'Invalid JSON constant: {value}')
    doc = json.loads(path.read_text(encoding='utf-8'), parse_constant=reject)
    require(isinstance(doc, dict), f'Expected an object in {path.name}')
    return doc


def load_spec(key):
    folder = BASE / key
    spec = read(folder / 'research_spec.json')
    config = read(folder / 'config.json')
    require(spec['task_id'] == key and spec['max_tier'] == 'L3', 'Invalid task spec')
    require(config['scoring'] == dict(score_scale=100, pass_threshold=70, research_points=50,
                                      figure_points=50, fatal_error_cap=49, missing_artifact_cap=39),
            f'{key}: scoring configuration mismatch')
    for group in ['criteria', 'figure_units', 'severe_errors']:
        items = spec[group]
        require(items and len({x['id'] for x in items}) == len(items), f'Invalid {group}')
    weights = {d: sum(c['weight'] for c in spec['criteria'] if c['dimension'] == d)
               for d in 'QDAVIR'}
    require(weights == dict(Q=10, D=15, A=30, V=25, I=10, R=10), 'Bad dimension weights')
    require(spec['figure_weights'] == dict(F1=8, F2=7, F3=6, S1=6, S2=6, U1=5, A1=7, A2=5),
            'Invalid figure weights')
    require(all(spec['tier_requirements'][k] for k in ['L1', 'L2', 'L3']), 'Empty tier')
    return spec, config, (folder / 'rubric.md').read_text(encoding='utf-8')


def check(key, root, *, complete=True):
    spec, config, _ = load_spec(key)
    require(root.is_dir() and not root.is_symlink(), f'Expected submission directory: {root}')
    for path in root.rglob('*'):
        require(not path.is_symlink() and (path.is_dir() or path.is_file()),
                f'Only real files and directories are allowed: {path.name}')
    def artifact(name, folder=None):
        require(isinstance(name, str) and name and '\\' not in name, 'Invalid path')
        p = Path(name)
        require(not p.is_absolute() and '..' not in p.parts and p.parts and
                (folder is None or p.parts[0] == folder), f'Invalid relative path: {name}')
        f = root / p
        if complete:
            require(f.is_file() and f.stat().st_size > 0, f'Missing/empty file: {name}')
        return f
    answer = read(artifact('answer.json'))
    for field in ['task_id', 'mode', 'route']:
        require(answer.get(field) == spec[field], f'Expected {field}={spec[field]}')
    figures = answer.get('figures', {})
    require(isinstance(figures, dict), 'Invalid figures object')
    report = figures.get('report_path')
    if report is not None or complete:
        require(report in REPORTS, 'Invalid report_path')
        artifact(report)
    panels = figures.get('panels', [])
    require(isinstance(panels, list), 'Invalid panel list')
    known_units = {row['id'] for row in spec['figure_units']}
    found, panel_ids = set(), set()
    if complete:
        require(answer.get('schema_version') == 'research-answer-v1', 'Wrong answer schema')
        require({x.name for x in root.iterdir()} == {'answer.json', report, 'figures', 'figure_data'},
                'Expected answer.json, one report, figures/ and figure_data/ only')
        require(isinstance(answer.get('summary'), str) and answer['summary'].strip(), 'Empty summary')
        require(isinstance(answer.get('limitations'), list) and answer['limitations'], 'Missing limitations')
        claims = answer['claims']
        require(isinstance(claims, list) and claims, 'Missing claims')
        ids = {c['claim_id'] for c in claims}
        require(len(ids) == len(claims) and all(ids), 'Duplicate/empty claim ID')
        require(isinstance(answer['artifacts'], list) and answer['artifacts'], 'Missing artifact list')
        for name in answer['artifacts']:
            artifact(name)
        for claim in claims:
            require(claim.get('text') and isinstance(claim.get('evidence'), list) and claim['evidence'],
                    'Missing claim text or evidence')
            for name in claim['evidence']:
                artifact(name)
    for panel in panels:
        require(isinstance(panel, dict), 'Invalid panel')
        unit = panel.get('unit_id')
        if complete:
            require(unit in known_units, f'Unknown unit: {unit}')
            require(isinstance(panel.get('claim_ids'), list) and panel['claim_ids'] and
                    set(panel['claim_ids']) <= ids, 'Unlinked panel or unknown claim ID')
            uid = (unit, panel['figure_id'], panel['panel_id'])
            require(all(uid) and uid not in panel_ids, 'Duplicate/empty panel ID')
            panel_ids.add(uid)
            found.add(unit)
        for field, folder, kind in [('render_path', 'figures', 'render'),
                                    ('source_table', 'figure_data', 'source_table')]:
            if not complete and not panel.get(field):
                continue
            f = artifact(panel[field], folder)
            if complete:
                with f.open('rb') as stream:
                    digest = hashlib.file_digest(stream, 'sha256').hexdigest()
                require(panel['hashes'][kind] == digest, f'Hash mismatch: {panel[field]}')
    if complete:
        require(found == known_units, f'Missing figure units: {sorted(known_units - found)}')
        missing = grading.missing_artifacts(root, answer, report, config['checks_validation_fields'])
        require(not missing, f'Missing: {missing}')
    return answer


def validate_review(spec, raw):
    def grade(row):
        value = row['grade']
        require(type(value) in (float, int) and value in (0, 0.5, 1), 'Expected grade 0, 0.5 or 1')
    for c in spec['criteria']:
        grade(raw['criteria'][c['id']])
    for unit in spec['figure_units']:
        for criterion in spec['figure_weights']:
            grade(raw['figures'][unit['id']][criterion])
    for rows in spec['tier_requirements'].values():
        for row in rows:
            require(type(raw['tiers'][row['id']]) is bool, 'Expected a boolean tier flag')
    for row in spec['severe_errors']:
        item = raw['errors'][row['id']]
        for flag in ['confirmed', 'affects_core']:
            require(type(item[flag]) is bool, 'Expected a boolean error flag')
    fab = raw['fabrication']
    require(type(fab['confirmed']) is bool and isinstance(fab['evidence'], list), 'Bad fabrication record')
    require(not fab['confirmed'] or fab['evidence'], 'A fabrication finding needs evidence')


def score(spec, config, raw, missing):
    validate_review(spec, raw)
    weights = spec['figure_weights']
    grading_rules = dict(config['scoring'], figure_weights=weights)
    review = grading.normalize(raw, spec, weights)
    return grading.compute_score(spec, review, missing, grading_rules)


def call_model(a, system, prompt, images):
    key = os.environ.get('OPENAI_API_KEY')
    require(key and a.model and a.base_url, 'Live mode requires OPENAI_API_KEY, --base-url and --model')
    url = urlsplit(a.base_url)
    require(url.scheme == 'https' and url.hostname and not url.username and not url.password
            and not url.query and not url.fragment, 'Use an HTTPS API base without embedded credentials')
    content = [{'type': 'text', 'text': prompt}]
    content.extend({'type': 'image_url', 'image_url': {'url': x['url']}} for x in images)
    payload = {'model': a.model, 'temperature': 0, 'response_format': {'type': 'json_object'},
               'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': content}]}
    req = urllib.request.Request(a.base_url.rstrip('/') + '/chat/completions',
                                 data=json.dumps(payload).encode(), headers={
                                     'Content-Type': 'application/json', 'Authorization': 'Bearer ' + key})
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *args):
            return None
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=600) as response:
        result = json.load(response)
    return json.loads(result['choices'][0]['message']['content'])


def judge(a):
    key, root = a.task, a.submission
    spec, config, rubric = load_spec(key)
    check(key, root, complete=False)
    answer, submission, report = grading.collect_submission(root, 512_000)
    missing = grading.missing_artifacts(root, answer, report, config['checks_validation_fields'])
    images = grading.collect_images(root, answer)
    prompt = grading.build_prompt(spec, rubric, submission, bool(images), spec['figure_weights'])
    if a.out.resolve().is_relative_to(root.resolve()):
        raise ValueError('Write review files outside the submission')
    a.out.mkdir(parents=True, exist_ok=False)
    (a.out / 'prompt.txt').write_text(prompt, encoding='utf-8')
    (a.out / 'system.txt').write_text(config['system_prompt'], encoding='utf-8')
    record = {'task_id': key, 'missing_artifacts': missing, 'images_attached': len(images),
              'answer_sha256': hashlib.sha256((root / 'answer.json').read_bytes()).hexdigest(),
              'prompt_sha256': hashlib.sha256(prompt.encode()).hexdigest()}
    if a.dry_run:
        record.update(status='dry_run', final_score=None, passed=None)
    else:
        if a.live:
            require(images and len(images) == len(answer['figures']['panels']),
                    'Not all panels attachable; review images offline before scoring')
            raw = call_model(a, config['system_prompt'], prompt, images)
            record.update(mode='live', model=a.model)
        else:
            raw = read(a.review)
            record.update(mode='replay')
        (a.out / 'review.json').write_text(json.dumps(raw, ensure_ascii=False, indent=2,
                                                       allow_nan=False) + '\n', encoding='utf-8')
        record.update(score(spec, config, raw, missing), status='scored')
    (a.out / 'evaluation.json').write_text(json.dumps(record, ensure_ascii=False, indent=2,
                                                       allow_nan=False) + '\n', encoding='utf-8')
    print(json.dumps(record, ensure_ascii=False))
    return 0
