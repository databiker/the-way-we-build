"""Track the inputs for one lesson. Editorial decisions stay with the author."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from lesson_review import review_inputs
from reader_review import check_prompt_cues
import lesson_curriculum as curriculum
import factory_curriculum as book

LEGACY = dict(question=['question.md'], research=['research.md'],
               synthesis=['synthesis.md'], documentation=['documentation.md'],
               plan=['lesson-plan.md'], lesson=['section.md'],
               visuals=['visual-plan.md', 'placement.json'])

MAPPED = {**LEGACY, 'curriculum': curriculum.RESERVATION,
           'plan': ['lesson-plan.md', curriculum.DESIGN]}
DEFAULT = {'brief': ['brief.md'], **MAPPED}
# Only these two experiments predate the book brief. They retain their recorded reviews.
EXAMPLES = {book.ROOT / 'experiments/context-engineering',
            book.ROOT / 'experiments/context-engineering/lesson-02'}
STAGES = ('brief', 'question', 'research', 'synthesis', 'documentation', 'curriculum', 'plan', 'lesson', 'visuals')


def write(path, value):
    path.write_text(json.dumps(value, indent=2) + '\n')


def inspect(root, record=None):
    flow = json.loads((root / 'flow.json').read_text())
    lock = root / 'checkpoints.json'
    old = json.loads(lock.read_text()) if lock.exists() else {}
    # Previously approved lessons keep their old evidence. A mapped lesson
    # cannot silently downgrade by dropping a key from its manifest.
    historical = (root.resolve() in EXAMPLES and 'brief' not in old and 'brief' not in flow
                  and not (root / 'brief.md').exists())
    if not historical and flow.get('brief') != DEFAULT['brief']:
        raise ValueError('A new lesson needs a book brief. Use init --target ID')
    legacy = (historical and set(flow) == set(LEGACY) and 'curriculum' not in old
              and not (root / 'curriculum').exists())
    expected = MAPPED if historical else DEFAULT
    if not legacy and (set(flow) != set(expected) or flow['curriculum'] != curriculum.RESERVATION
                       or curriculum.DESIGN not in flow['plan']):
        raise ValueError('Use the curriculum and plan paths from lesson_flow.py init')
    current = {}
    stages = STAGES
    if historical:
        stages = LEGACY if legacy else STAGES[1:]
    if record and record not in stages:
        raise ValueError('This historical example has no such checkpoint. Start a fresh topic.')
    target = None
    for stage in stages:
        paths = flow[stage]
        if not isinstance(paths, list) or not paths or not all(isinstance(p, str) for p in paths):
            raise ValueError('Expected file paths for ' + stage)
        if stage == 'lesson' and not legacy:
            paths = [*paths, curriculum.AUDIT]
        files = {}
        for name in paths:
            p = root / name
            if not p.is_file() or not p.read_bytes().strip():
                if record:
                    raise ValueError(f'Missing {stage} input {p}')
                return stage, paths
            files[name] = hashlib.sha256(p.read_bytes()).hexdigest()
        current[stage] = files
        if not legacy and (stage == record or old.get(stage) == files):
            if stage == 'brief':
                target = book.check_brief(root)
            if stage == 'question' and target:
                if not any(target['research'] in (root / p).read_text() for p in paths):
                    raise ValueError('Anchor the research question in the selected book brief')
                if not any(target['question'] in (root / p).read_text() for p in paths):
                    raise ValueError('Keep the reader question alongside the research question')
            if stage == 'curriculum':
                curriculum.alignment(root, curriculum.inventory(root, flow))
                if target:
                    book.check_transfer(root, target)
                    if stage == record and old.get(stage) != files:
                        check_prompt_cues(json.loads((root / 'reviews/evals.json').read_text()))
            if stage == 'lesson':
                curriculum.audit(root / curriculum.AUDIT, curriculum.inventory(root, flow),
                                 (root / paths[0]).read_text())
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
    parser.add_argument('--target', help='Engineering capability from curriculum/map.csv for init')
    args = parser.parse_args()
    if args.target and args.action != 'init':
        parser.error('--target is only for init')
    root = args.folder
    if args.action == 'init':
        if not args.target:
            parser.error('Select an engineering capability with init --target ID')
        document = book.brief(args.target)
        root.mkdir(parents=True, exist_ok=True)
        if (root / 'brief.md').exists():
            raise ValueError('An existing brief needs review before initialization')
        with (root / 'flow.json').open('x') as f:
            json.dump({k: DEFAULT[k] for k in STAGES}, f, indent=2)
            f.write('\n')
        (root / 'brief.md').write_text(document, encoding='utf-8')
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
        inputs = review_inputs(root, Path(paths[0]), recording=recording and 'brief' in checkpoints)
        if 'brief' in checkpoints and 'diagnosis.json' not in inputs:
            target = book.check_brief(root)
            criterion = book.check_transfer(root, target)
            grades = json.loads((root / 'reviews/grading.json').read_text())
            result = next(g for g in grades['expectations'] if g['text'] == criterion)
            print(target['id'], 'legacy pass' if result['passed'] else 'legacy miss',
                  result['evidence'])
        if recording:
            checkpoints['review'] = inputs
            write(lock, checkpoints)
        elif checkpoints.get('review') != inputs:
            raise ValueError('Review evidence changed or missing. Recheck before recording review.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, csv.Error, ValueError, TypeError, KeyError, subprocess.CalledProcessError) as exc:
        raise SystemExit(str(exc)) from exc
