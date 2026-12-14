"""Connect the book's engineering outcomes to lesson intake and transfer tests."""
import argparse
import csv
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MAP = ROOT / 'curriculum/map.csv'
FIELDS = 'id chapter requires question decision artifact check misconception research'.split()
CHAPTERS = ['The Operator', 'The Worker', 'The Work', 'The Workshop',
            'The Factory', 'Continuous Improvement']


def read_map(path=None):
    targets = {}
    with (path or MAP).open(encoding='utf-8', newline='') as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != FIELDS:
            raise ValueError('Use the book map columns in ' + str(MAP))
        for row in reader:
            if None in row or any(not (v or '').strip() for k, v in row.items() if k != 'requires'):
                raise ValueError(f'Incomplete target at line {reader.line_num}')
            code = row['id']
            if not re.fullmatch('[A-Z][1-9][0-9]*', code) or code in targets:
                raise ValueError(f'Invalid or repeated target {code}')
            needs = row['requires'].split()
            if len(set(needs)) != len(needs) or not set(needs) <= targets.keys():
                raise ValueError(f'{code} needs distinct, earlier prerequisites: {needs}')
            targets[code] = row
    order = []
    for row in targets.values():
        if not order or row['chapter'] != order[-1]:
            order.append(row['chapter'])
    if order != CHAPTERS:
        raise ValueError('Check chapter order and missing chapters')
    return targets


# A short field note belongs to the existing brief. Keep the map as a check
# on transfer, so it cannot silently choose the story for every lesson.
PROMPTS = (
    'Where did you step in, and what was at stake?',
    'What did you know to look for, and how did it change your decision?',
    'What could the next run do without you, and when should it ask?',
    'What question would the engineer ask?',
    'Why this belongs here',
)


def brief(code, targets=None):
    targets = targets or read_map()
    if code not in targets:
        raise ValueError(f'Unknown book target {code}. Choose an ID in curriculum/map.csv')
    row = targets[code]
    inputs = [f"{item} · {targets[item]['artifact']}" for item in row['requires'].split()]
    lines = [f"# {code} · {row['question']}", row['chapter'],
             "Help a maintainer operate an engineering agent factory from an issue to an independently reviewed change.",
             "Practice project · curriculum/project/ can supply the opening or a transfer check.",
             "Bring · " + (' / '.join(inputs) or 'The starter application and the user report'),
             "Operator decision · " + row['decision'],
             "Produce · " + row['artifact'],
             "Demonstrate · " + row['check'],
             "Challenge · " + row['misconception'],
             "Research question · " + row['research'],
             *("## " + prompt for prompt in PROMPTS)]
    return '\n\n'.join(lines) + '\n\n'


def check_brief(root):
    text = (root / 'brief.md').read_text(encoding='utf-8')
    header = re.match(r'# ([A-Z][0-9]+) · ', text)
    if not header:
        raise ValueError('Use a book brief from factory_curriculum.py --brief ID')
    code = header[1]
    targets = read_map()
    prefix, _ = brief(code, targets).split('## ' + PROMPTS[0], 1)
    if not text.startswith(prefix):
        raise ValueError(f'Stale or changed book target. Reconcile with factory_curriculum.py --brief {code}')
    parts = re.split(r'^## (.+)$', text[len(prefix):], flags=re.M)
    if parts[1:2*len(PROMPTS):2] != list(PROMPTS):
        raise ValueError('Keep the field questions and reviewer rationale from the generated brief')
    answers = [value.strip() for value in parts[2:2*len(PROMPTS)+1:2]]
    if not all(answers):
        raise ValueError('Complete the field note and reviewer rationale in brief.md')
    return {**targets[code], 'reader_question': answers[3]}


def check_transfer(root, target):
    tests = json.loads((root / 'reviews/evals.json').read_text())
    link = tests.get('operator', {})
    if not isinstance(link, dict) or link.get('target') != target['id']:
        raise ValueError('Reserve an operator assessment for ' + target['id'])
    criteria = [t for case in tests['evals'][1:] for t in case['expectations']]
    expectation = link.get('expectation')
    if expectation not in criteria:
        raise ValueError('Link the operator decision to a reserved application or changed-condition expectation')
    why = link.get('why')
    if why not in tests['evals'][0]['expectations']:
        raise ValueError('Reserve an unaided explanation of why the engineer intervened')
    return expectation


def check_audit(targets, root=ROOT):
    """One editorial disposition per catalog page and every assembled lesson."""
    guides = {p for p in (root / 'guides').rglob('README.md')
              if p.parent != root / 'guides' and 'source' not in p.relative_to(root / 'guides').parts}
    lessons = {p for d in ('experiments', 'lessons')
               for p in (root / d).rglob('illustrated-lesson/README.md')}
    pending = {p.relative_to(root).as_posix() for p in guides | lessons}
    marked = set()
    for line in (root / 'curriculum/audit.md').read_text().splitlines():
        if not line.startswith('| ['):
            continue
        parts = [v.strip() for v in line.strip('|').split('|')]
        link = re.fullmatch(r'\[[^]]+\]\(\.\./([^()]+/README.md)\)', parts[0])
        if len(parts) != 4 or not link or not parts[3] or parts[1] not in targets:
            raise ValueError('Check audit row ' + line)
        path = link[1]
        if path not in pending or path in marked or parts[2] not in {'Use', 'Adapt', 'Combine', 'Reference'}:
            raise ValueError('Invalid, stale or duplicated audit row ' + path)
        marked.add(path)
    if pending - marked:
        raise ValueError('Review new material in curriculum/audit.md: ' + ', '.join(sorted(pending - marked)))
    return len(guides), len(lessons)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--brief', metavar='ID', help='print a ready-to-review brief')
    args = cli.parse_args()
    try:
        targets = read_map()
        if args.brief:
            print(brief(args.brief, targets), end='')
        else:
            guides, lessons = check_audit(targets)
            print(f'{len(targets)} ordered targets, {guides} guides and {lessons} illustrated lessons accounted for.')
    except (OSError, ValueError, csv.Error) as error:
        cli.error(str(error))
