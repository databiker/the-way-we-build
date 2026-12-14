"""Track one illustrated article. Submit one stage, then wait for a review decision."""
import argparse
import hashlib
import json
from pathlib import Path
import re

import article_research


STAGES = ('research', 'synthesis', 'writing', 'technical-review',
          'illustration', 'reader-evaluation', 'publication')
REPO = 'https://github.com/databiker/the-way-we-build/issues/'
LOCK = 'checkpoints.json'


def require(test, message):
    if not test:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding='utf-8')


def source_ids(root):
    original = read(root / 'questions.md')
    ids = re.findall(r'^## \[#([1-9]\d*)\]', original, re.M)
    require(ids and len(set(ids)) == len(ids), 'Keep a unique heading for every original issue')
    for key in ids:
        require(f'## [#{key}]({REPO}{key}) ' in original, f'Check original issue link #{key}')
    return set(ids)


def plain(text):
    """Remove marked examples for the independent read. Reject ambiguous boundaries."""
    result = []
    inside = False
    for line in text.splitlines():
        if line.strip() in ('<!-- example -->', '<!-- /example -->'):
            require(inside == ('/example' in line), 'Unbalanced example markers')
            inside = not inside
        elif not inside:
            result.append(line)
    require(not inside, 'Unclosed example')
    return '\n'.join(result)


def check_coverage(root, required):
    article = plain(read(root / 'writing/README.md'))
    rows = json.loads(read(root / 'technical-review/coverage.json'))
    require(isinstance(rows, list) and all(isinstance(row, dict) for row in rows),
            'Expected a list of issue reviews')
    require(len(rows) == len(required) and {str(row.get('issue')) for row in rows} == required,
            'Review every original issue exactly once')
    for row in rows:
        label = f"#{row['issue']}"
        reason = row.get('reason')
        require(isinstance(reason, str) and reason.strip(), f'Explain the finding for {label}')
        if row.get('status') == 'deferred':
            require(re.fullmatch(r'#[1-9]\d*', str(row.get('destination'))) and
                    row['destination'] != label, f'Name the follow-up issue for {label}')
        else:
            quote = row.get('quote')
            require(row.get('status') == 'answered' and isinstance(quote, str) and
                    quote.strip() and quote in article,
                    f'{label} needs a passage outside the examples or an explicit deferral')


def check_reader(folder):
    transcript = read(folder / 'answers.md')
    findings = json.loads(read(folder / 'findings.json'))
    for key in ('explanation', 'decision', 'changed_fact'):
        row = findings.get(key) if isinstance(findings, dict) else None
        require(isinstance(row, dict) and row.get('result') in
                ('demonstrated', 'partial', 'untested', 'misconception'),
                f'Assess {key} separately')
        require(isinstance(row.get('reason'), str) and row['reason'].strip(),
                f'Explain the evidence and limits for {key}')
        if row['result'] != 'untested':
            quote = row.get('quote')
            require(isinstance(quote, str) and quote.strip() and quote in transcript,
                    f'Quote the reader for {key}')


def revision(root, stage):
    folder = root / stage
    page = read(folder / 'README.md')
    require(page.strip(), f'Empty {stage} output')
    ids = source_ids(root)
    if stage in ('research', 'synthesis'):
        references = re.findall(r'^Questions · (.+)$', page, re.M)
        found = set(re.findall(r'#(\d+)\b', ' '.join(references)))
        require(found == ids, f'Check original questions in {stage}: {sorted(found ^ ids)}')
    if stage == 'research':
        article_research.verify(root)
    if stage == 'writing':
        require(plain(page).strip(), 'The explanation cannot consist entirely of examples')
    if stage == 'technical-review':
        check_coverage(root, ids)
    if stage == 'illustration':
        require(any(p.is_file() and p.suffix.lower() in ('.png', '.svg', '.webp')
                    for p in folder.rglob('*')), 'Include the reviewed illustration')
    if stage == 'reader-evaluation':
        check_reader(folder)
    files = [p for p in folder.rglob('*') if '__pycache__' not in p.parts]
    if stage == 'research':
        files.append(root / 'questions.md')
    digest = hashlib.sha256()
    for path in sorted(files):
        require(not path.is_symlink(), f'Use a regular file: {path}')
        if path.is_file():
            data = path.read_bytes()
            require(data.strip(), f'Empty file: {path}')
            digest.update(path.relative_to(root).as_posix().encode() + b'\0')
            digest.update(hashlib.sha256(data).digest())
    return digest.hexdigest()


def records(root):
    path = root / LOCK
    if not path.exists():
        return []
    saved = json.loads(read(path))
    require(isinstance(saved, dict) and saved.get('questions') ==
            hashlib.sha256((root / 'questions.md').read_bytes()).hexdigest(),
            'Original questions changed. Preserve this commission and review a new scope separately')
    rows = saved.get('stages')
    require(isinstance(rows, list) and len(rows) <= len(STAGES), 'Invalid article history')
    for i, row in enumerate(rows):
        require(isinstance(row, dict) and row.get('stage') == STAGES[i] and
                type(row.get('issue')) is int and row['issue'] > 0 and
                re.fullmatch('[0-9a-f]{64}', str(row.get('revision'))) and
                type(row.get('accepted')) is bool and (row['accepted'] or i == len(rows)-1),
                'Expected ordered stages with at most one pending review')
    return rows


def inspect(root, rows):
    for row in rows:
        stage = row['stage']
        try:
            current = revision(root, stage)
        except (ValueError, OSError) as error:
            raise ValueError(f'Rework {stage} first. {error}') from error
        require(current == row['revision'], f'Rework {stage} first. Inputs changed')
        if not row['accepted']:
            return stage, f"Awaiting review on #{row['issue']} at {current}"
    if len(rows) == len(STAGES):
        return None, 'All stages accepted. No deployment performed.'
    return STAGES[len(rows)], 'Ready to prepare'


def change(root, action, stage, *, issue=None, reviewed=None):
    rows = records(root)
    if action == 'rework':
        require(stage in [r['stage'] for r in rows], 'Stage has no submission to revisit')
        prefix = rows[:STAGES.index(stage)]
        inspect(root, prefix)
        rows = prefix
    else:
        current, _ = inspect(root, rows)
        require(stage == current and current is not None, f'Current stage is {current}')
        if action == 'submit':
            require(len(rows) == STAGES.index(stage), 'Resolve the pending review first')
            require(type(issue) is int and issue > 0, 'Supply the stage issue number')
            require(issue not in [r['issue'] for r in rows], 'Use a distinct stage issue')
            rows.append(dict(stage=stage, issue=issue, revision=revision(root, stage), accepted=False))
        elif action == 'accept':
            require(rows and not rows[-1]['accepted'] and reviewed == rows[-1]['revision'],
                    'Accept only the submitted revision that was reviewed')
            rows[-1]['accepted'] = True
        else:
            raise ValueError('Unknown action')
    lock = root / LOCK
    temp = lock.with_suffix('.tmp')
    payload = dict(questions=hashlib.sha256((root / 'questions.md').read_bytes()).hexdigest(),
                   stages=rows)
    temp.write_text(json.dumps(payload, indent=2) + '\n', encoding='utf-8')
    temp.replace(lock)


def check_articles(root):
    for folder in sorted(root.glob('*/')):
        if (folder / 'questions.md').exists() or (folder / LOCK).exists():
            require((folder / LOCK).exists(), f'Missing {folder / LOCK}')
            source_ids(folder)
            inspect(folder, records(folder))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    commands = parser.add_subparsers(dest='action', required=True)
    commands.add_parser('status')
    commands.add_parser('plain')
    for name in ('submit', 'accept', 'rework'):
        op = commands.add_parser(name)
        op.add_argument('stage', choices=STAGES)
        if name == 'submit':
            op.add_argument('--issue', type=int, required=True)
        if name == 'accept':
            op.add_argument('--revision', dest='reviewed', required=True)
    args = vars(parser.parse_args())
    root = args.pop('folder')
    if args['action'] == 'plain':
        print(plain(read(root / 'writing/README.md')))
        return
    if args['action'] != 'status':
        change(root, **args)
    rows = records(root)
    stage, state = inspect(root, rows)
    print(f'{len(source_ids(root))} source questions')
    for row in rows:
        print(row['stage'], REPO + str(row['issue']), 'accepted' if row['accepted'] else 'pending')
    if rows:
        for method in article_research.verify(root):
            receipt = json.loads(read(root / 'research' / method / 'run.json'))
            print(method, 'limited', receipt['limit'])
    print(stage or 'complete', state)
    if stage:
        print(root / stage / 'README.md')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error
