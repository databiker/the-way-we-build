"""Track the inputs for one lesson. Editorial decisions stay with the author."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from lesson_review import review_inputs

DEFAULT = dict(question=['question.md'], research=['research.md'],
               synthesis=['synthesis.md'], documentation=['documentation.md'],
               plan=['lesson-plan.md'], lesson=['section.md'],
               visuals=['visual-plan.md', 'placement.json'])


def write(path, value):
    path.write_text(json.dumps(value, indent=2) + '\n')


def inspect(root, record=None):
    flow = json.loads((root / 'flow.json').read_text())
    if set(flow) != set(DEFAULT):
        raise ValueError('Expected stages ' + ', '.join(DEFAULT))
    lock = root / 'checkpoints.json'
    old = json.loads(lock.read_text()) if lock.exists() else {}
    current = {}
    for stage in DEFAULT:
        paths = flow[stage]
        if not isinstance(paths, list) or not paths or not all(isinstance(p, str) for p in paths):
            raise ValueError('Expected file paths for ' + stage)
        files = {}
        for name in paths:
            p = root / name
            if not p.is_file() or not p.read_bytes().strip():
                if record:
                    raise ValueError(f'Missing {stage} input {p}')
                return stage, paths
            files[name] = hashlib.sha256(p.read_bytes()).hexdigest()
        current[stage] = files
        if stage == record:
            # Explicitly recording an earlier stage invalidates downstream decisions
            # only when the inputs have changed.
            if old.get(stage) != files:
                write(lock, current)
            return stage, paths
        if old.get(stage) != files:
            if record:
                raise ValueError('Revisit ' + stage + ' first')
            return stage, paths
    folder = (root / flow['lesson'][0]).parent
    if flow['lesson'] != [str(Path(flow['lesson'][0]).parent / 'section.md')] or (
            sorted((root / p).resolve() for p in flow['visuals']) !=
            sorted((folder / p).resolve() for p in DEFAULT['visuals'])):
        raise ValueError('Keep section.md, visual-plan.md and placement.json together')
    return 'review', [str(folder)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('action', choices=['init', 'status', 'record', 'check'])
    parser.add_argument('stage', nargs='?', choices=[*DEFAULT, 'review'])
    args = parser.parse_args()
    root = args.folder
    if args.action == 'init':
        root.mkdir(parents=True, exist_ok=True)
        with (root / 'flow.json').open('x') as f:
            json.dump(DEFAULT, f, indent=2)
            f.write('\n')
    if args.action == 'record':
        if not args.stage:
            parser.error('record requires a stage')
        if args.stage != 'review':
            inspect(root, args.stage)
    stage, paths = inspect(root)
    print(stage, *paths, flush=True)
    recording = args.action == 'record' and args.stage == 'review'
    if args.action == 'check' or recording:
        if stage != 'review':
            raise ValueError('Revisit ' + stage + ' before illustration review')
        subprocess.run([sys.executable, str(Path(__file__).with_name('lesson_batch.py')),
                        paths[0], 'check'], check=True)
        lock = root / 'checkpoints.json'
        checkpoints = json.loads(lock.read_text())
        inputs = review_inputs(root, Path(paths[0]))
        if recording:
            checkpoints['review'] = inputs
            write(lock, checkpoints)
        elif checkpoints.get('review') != inputs:
            raise ValueError('Review evidence changed or missing. Recheck before recording review.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, subprocess.CalledProcessError) as exc:
        raise SystemExit(str(exc)) from exc
