"""Prepare isolated research packets, collect original outputs and verify provenance."""
import argparse
from datetime import date
import hashlib
import io
import json
from pathlib import Path
import re
import shutil
import subprocess
import tarfile


# The two deep-research skills have different origins and incompatible workflows.
# Each pin identifies the directory revision and the SHA-256 of its SKILL.md.
PINS = {
    'research-atlas': ('6f8b76c072944ba93bf4ca9e937b8b3d338ee0af', 'research-atlas-v2-1',
                       'f43418d6bf4cde78a104d25c9fdea9170143040580e137a923c33cd3e8455bcd'),
    'gemini': ('86fd306a84628a9e3766ff938a67ae564dca2d22', 'deep-research',
               '8a6281487e06c65348a51eb0862b1f1782c8355cf1ceece096350f66acd86b8e'),
    'deerflow': ('328079da141c14302770e8994bec1238e510ed3f', 'deep-research',
                 '2f759e749d0c8fcd024bc861bae55a249cd69c33f432c3a6a2fc66f6f158a7e0'),
    'last30days': ('e78df60b0f45c26c240c623f17c0f2cbe70ee215', 'last30days',
                   'bae7f43a43990fbf126e9d5c0c4c52fcf88aa1d88046d12ec4dd020290f1e203'),
}
EVIDENCE = {
    'research-atlas': ('Seed', 'Snowball', 'Coverage'),
    'gemini': ('Track A', 'Track B', 'Verification'),
    'deerflow': ('Survey', 'Trace', 'Cross-check'),
    'last30days': ('Command', 'Window', 'Native results', 'Supplements'),
}
URL = 'https://github.com/databiker/the-way-we-build/tree/'


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def brief(root, day):
    """Leave out coordinator links and prior findings. Preserve the source objectives."""
    day = date.fromisoformat(day)
    text = (root / 'questions.md').read_text(encoding='utf-8')
    text = re.sub(r'^\[Article .*$', '', text, flags=re.M)
    text = re.sub(r'^Prior evidence .*$', '', text, flags=re.M)
    title, _, rest = text.partition('\n')
    months = 'January February March April May June July August September October November December'
    label = f'Independent research · {day.day} {months.split()[day.month - 1]} {day.year}'
    return re.sub(r'\n{3,}', '\n\n', f'{title}\n\n{label}\n\n{rest.strip()}\n').encode()


def verify_packet(folder, method, expected):
    check((folder / 'questions.md').read_bytes() == expected, f'{method} received a different brief')
    skill = folder / 'skill/SKILL.md'
    check(digest(skill.read_bytes()) == PINS[method][2], f'{method} skill does not match its pin')


def prepare(root, workspace, day, cache=None):
    """Export the actual skill trees without sharing any other report or draft."""
    expected = brief(root, day)
    workspace.mkdir(parents=True, exist_ok=False)
    for method, (ref, name, _) in PINS.items():
        folder = workspace / method
        folder.mkdir()
        (folder / 'questions.md').write_bytes(expected)
        if cache:
            shutil.copytree(cache / method / 'skill', folder / 'skill',
                            ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        else:
            tree = f'{ref}:.github/skills/{name}'
            data = subprocess.check_output(['git', 'archive', '--format=tar', tree])
            with tarfile.open(fileobj=io.BytesIO(data)) as archive:
                archive.extractall(folder / 'skill', filter='data')
        verify_packet(folder, method, expected)
        print(method, folder, '· required log entries:', ', '.join(EVIDENCE[method]))


def details(root, folder, method, day, outcome, limit):
    check(outcome in ('complete', 'limited'), f'{method} has no usable result')
    check(isinstance(limit, str) and (outcome == 'complete' or limit.strip()),
          f'Explain the limit for {method}')
    report = (folder / 'report.md').read_bytes()
    log = (folder / 'log.md').read_bytes()
    check(b'https://' in report, f'{method} needs public source links')
    lines = {}
    for field in EVIDENCE[method]:
        matches = re.findall(rf'^{re.escape(field)} · (.+)$', log.decode(), flags=re.M)
        check(len(matches) == 1 and matches[0].strip(), f'{method} needs one log entry for {field}')
        lines[field] = matches[0].strip()
        if field in ('Seed', 'Track A', 'Track B', 'Trace'):
            check('https://' in lines[field], f'Link the original source for {field}')
    if method == 'gemini':
        check(lines['Track A'] != lines['Track B'], 'Record two different search tracks')
    if method == 'last30days':
        check('last30days.py' in lines['Command'], 'Record the Last30Days engine invocation')
        count = re.match(r'([0-9]+)\b', lines['Native results'])
        check(count and (int(count[1]) > 0 or outcome == 'limited'),
              'Separate empty native results from supplements and mark the run limited')
    rev, name, sha = PINS[method]
    return dict(method=method, skill=f'{URL}{rev}/.github/skills/{name}', skill_sha256=sha,
                as_of=day, brief_sha256=digest(brief(root, day)), outcome=outcome, limit=limit,
                report_sha256=digest(report), log_sha256=digest(log))


def collect(root, workspace, method, day, outcome, limit):
    """Import exactly the two public files from a worker. Leave its scratch data behind."""
    lock = root / 'checkpoints.json'
    if lock.exists():
        check(not json.loads(lock.read_text())['stages'], 'Rework research before replacing evidence')
    folder = workspace / method
    verify_packet(folder, method, brief(root, day))
    receipt = details(root, folder, method, day, outcome, limit)
    dest = root / 'research' / method
    dest.mkdir(parents=True, exist_ok=True)
    (dest.parent / 'input.md').write_bytes(brief(root, day))
    for name in ('report.md', 'log.md'):
        check(not (folder / name).is_symlink(), f'Expected a regular file for {name}')
        shutil.copyfile(folder / name, dest / name)
    (dest / 'run.json').write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
    print(method, outcome, limit)


def verify(root):
    reports, logs, days, limited = set(), set(), set(), []
    for method in PINS:
        folder = root / 'research' / method
        path = folder / 'run.json'
        check(path.is_file(), f'Missing {method} research run')
        run = json.loads(path.read_text(encoding='utf-8'))
        check(isinstance(run, dict) and isinstance(run.get('as_of'), str), f'Invalid {method} run')
        actual = details(root, folder, method, run['as_of'], run.get('outcome'), run.get('limit'))
        check(actual == run, f'Recheck {method} output, skill and brief')
        for name, seen in [('report.md', reports), ('log.md', logs)]:
            key = ' '.join((folder / name).read_text(encoding='utf-8').split())
            check(key not in seen, f'Duplicate {name} in {method}')
            seen.add(key)
        days.add(run['as_of'])
        if run['outcome'] == 'limited':
            limited.append(method)
    check(len(days) == 1, 'Use one research cutoff for the four packets')
    check((root / 'research/input.md').read_bytes() == brief(root, days.pop()),
          'Shared research input changed')
    return limited


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('article', type=Path)
    cli.add_argument('workspace', type=Path)
    cli.add_argument('--as-of', required=True, help='YYYY-MM-DD')
    commands = cli.add_subparsers(dest='action', required=True)
    commands.add_parser('prepare').add_argument('--cache', type=Path)
    collect_cli = commands.add_parser('collect')
    collect_cli.add_argument('method', choices=PINS)
    collect_cli.add_argument('--outcome', choices=['complete', 'limited'], required=True)
    collect_cli.add_argument('--limit', default='')
    args = cli.parse_args()
    if args.action == 'prepare':
        prepare(args.article, args.workspace, args.as_of, args.cache)
    else:
        collect(args.article, args.workspace, args.method, args.as_of, args.outcome, args.limit)


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        raise SystemExit(str(exc)) from exc
