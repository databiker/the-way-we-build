"""Check the link between the explanation, the reserved test and the taught lesson."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path

REQUIREMENTS = 'id,source,objective,disposition,reason'
COVERAGE = 'requirement_id,requirement_text,covered_by,bands,evidence_strength,notes'
STRENGTHS = ('direct', 'partial', 'indirect', 'none')
RESERVATION = ['curriculum/requirements.csv', 'reviews/evals.json', 'reviews/controls.md']
DESIGN = 'curriculum/design.md'
AUDIT = 'curriculum/coverage.csv'


def read_rows(path, header):
    with path.open(encoding='utf-8', newline='') as stream:
        reader = csv.DictReader(stream, strict=True)
        columns = header.split(',')
        if reader.fieldnames != columns:
            raise ValueError(f'{path} needs columns {header}')
        rows = {}
        for row in reader:
            key = row[columns[0]]
            if (None in row or any(v is None or not v.strip() for k, v in row.items()
                                    if k != 'covered_by') or key in rows):
                raise ValueError(f'{path} row {reader.line_num} is incomplete or duplicated')
            rows[key] = row
    if not rows:
        raise ValueError(f'{path} is empty')
    return rows


def inventory(root, flow):
    sources = [(root / p).read_text(encoding='utf-8') for p in flow['documentation']]
    goals = read_rows(root / RESERVATION[0], REQUIREMENTS)
    for key, g in goals.items():
        if g['disposition'] not in ('here', 'prior', 'later', 'omit'):
            raise ValueError(f'{key} needs an explicit disposition')
        if not any(g['source'] in document for document in sources):
            raise ValueError(f'{key} excerpt is missing from the explanation')
    if not any(g['disposition'] == 'here' for g in goals.values()):
        raise ValueError('Choose a learning outcome for this lesson')
    return goals


def alignment(root, goals):
    cases = json.loads((root / RESERVATION[1]).read_text(encoding='utf-8'))['evals']
    required = {key for key, g in goals.items() if g['disposition'] == 'here'}
    links = {}
    if not isinstance(cases, list) or len(cases) != 3:
        raise ValueError('Reserve three reader prompts')
    for case in cases:
        ids, checks = case.get('objective_ids', []), case['expectations']
        if (not isinstance(ids, list) or not isinstance(checks, list) or not checks
                or not case['prompt'].strip() or len(ids) != len(checks)):
            raise ValueError('Map every reserved expectation to its outcomes')
        for text, group in zip(checks, ids):
            if (not isinstance(group, list) or not group or not set(group) <= required
                    or len(set(group)) != len(group)
                    or not text.strip() or text in links):
                raise ValueError('Invalid assessment link or duplicate expectation')
            links[text] = group
    missing = required - {key for group in links.values() for key in group}
    if missing:
        raise ValueError('Missing assessment for ' + ', '.join(sorted(missing)))
    return links


def audit(path, goals, lesson, *, enforce=True):
    rows = read_rows(path, COVERAGE)
    if goals.keys() != rows.keys():
        raise ValueError('Audit must retain every source requirement. Check ' +
                         ', '.join(sorted(goals.keys() ^ rows.keys())))
    gaps = []
    for key, row in rows.items():
        strength = row['evidence_strength']
        quote = row['covered_by']
        if row['requirement_text'] != goals[key]['objective'] or strength not in STRENGTHS:
            raise ValueError(f'{key} has changed wording or an unknown evidence strength')
        if (strength != 'none' and not quote.strip()) or quote not in lesson:
            raise ValueError(f'{key} needs an exact lesson excerpt')
        if goals[key]['disposition'] == 'here' and strength != 'direct':
            gaps.append(key)
    if gaps and enforce:
        raise ValueError('Revisit teaching evidence for ' + ', '.join(gaps))
    return rows


def report(root, baseline):
    flow = json.loads((root / 'flow.json').read_text())
    goals = inventory(root, flow)
    if baseline:
        rows = read_rows(root / 'curriculum/baseline.csv', COVERAGE)
    else:
        lesson = (root / flow['lesson'][0]).read_text()
        rows = audit(root / AUDIT, goals, lesson, enforce=False)
    if goals.keys() != rows.keys():
        raise ValueError('Comparison requires the same inventory')
    print('| ' + COVERAGE.replace(',', ' | ') + ' |')
    print('| --- ' * 6 + '|')
    for key, goal in goals.items():
        row = rows[key]
        if goal['objective'] != row['requirement_text']:
            raise ValueError(f'{key} changed in the comparison')
        print('| ' + ' | '.join(v.replace('|', r'\|').replace('\n', ' ') for v in row.values()) + ' |')
    totals = Counter(rows[k]['evidence_strength'] for k in goals if goals[k]['disposition'] == 'here')
    label = 'Earlier draft' if baseline else 'Current lesson'
    print(f'\n{label} · ' + ' · '.join(f'{s} {totals[s]}' for s in STRENGTHS))


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('topic', type=Path)
    cli.add_argument('--baseline', action='store_true')
    args = cli.parse_args()
    report(args.topic, args.baseline)
