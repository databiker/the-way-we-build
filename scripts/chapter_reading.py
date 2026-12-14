"""Join reviewed questions in reading order and bind the reader trial to this edition."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

from lesson_review import verify_grades
from reader_review import Trial, check_prompt_cues


def sha(data):
    return hashlib.sha256(data).hexdigest()


def collect(topic, check=False):
    parts = json.loads((topic / 'parts.json').read_text())
    if (not isinstance(parts, list) or not parts or any(not isinstance(part, str) or not re.fullmatch(r'[0-9]{2}-[a-z0-9-]+', part) for part in parts)
            or len(set(parts)) != len(parts)):
        raise ValueError('Use distinct numbered reading folders')
    blocks, images = [], {}
    for part in parts:
        if check:
            subprocess.run([sys.executable, str(Path(__file__).with_name('lesson_flow.py')),
                            str(topic / part), 'check'], check=True)
        folder = topic / part / 'illustrated-lesson'
        source = (folder / 'README.md').read_text()
        if not source.startswith('# '):
            raise ValueError('Missing question in ' + part)
        # Each entry has its own question and smaller section headings.
        source = re.sub(r'(?m)^## ', '### ', source)
        if blocks:
            source = '#' + source
        hashes = []

        def qualify(match):
            name = match[2]
            rel = f'{part}/illustrated-lesson/{name}'
            hashes.append(sha((topic / rel).read_bytes()))
            images[rel] = hashes[-1]
            return match[1] + rel + ')'

        source = re.sub(r'(!\[[^\]]*\]\()([\w-]+\.png)\)', qualify, source)
        if check and hashes != json.loads((folder / 'lesson-review.json').read_text())['images']:
            raise ValueError('Chapter image differs from review of ' + part)
        blocks.append(source.rstrip())
    return '\n\n'.join(blocks) + '\n', images


def verified(topic):
    source, images = collect(topic, check=True)
    if (topic / 'README.md').read_text() != source:
        raise ValueError('Chapter no longer matches its readings')
    if record(topic, source, images) != json.loads((topic / 'reading.json').read_text()):
        raise ValueError('Revisit the full chapter trial before building')
    return source, images


def record(topic, source, images, *, recording=False):
    review = (topic / 'reading.md').read_bytes()
    if not review.strip():
        raise ValueError('Missing full chapter trial')
    names = ['integration-test.json', 'full-reader.md', 'integration-answers.md']
    if (topic / 'integration-grading.json').is_file():
        tests = json.loads((topic / 'integration-test.json').read_text())
        grades = json.loads((topic / 'integration-grading.json').read_text())
        verify_grades(tests, grades)
        names.append('integration-grading.json')
    if (topic / 'integration-diagnosis.json').is_file():
        try:
            assessment = Trial(topic)
            if recording:
                prior = topic / 'reading.json'
                reserved = json.loads(prior.read_text())['trial'] if prior.is_file() else {}
                if reserved.get('integration-test.json') != assessment.inputs['test']:
                    check_prompt_cues(assessment.tests)
            assessment.report(assessment.check())
        except ValueError as exc:
            raise ValueError(f'Revisit the full chapter trial. {exc}') from exc
        names.append('integration-diagnosis.json')
    elif recording or 'integration-grading.json' not in names:
        raise ValueError('Complete the independent chapter diagnosis before finishing')
    trial = {}
    for name in names:
        data = (topic / name).read_bytes()
        if not data.strip():
            raise ValueError('Incomplete chapter trial in ' + name)
        trial[name] = sha(data)
    return dict(text=sha(source.encode()), figures=images, reading=sha(review), trial=trial)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('topic', type=Path)
    cli.add_argument('action', choices=['assemble', 'finish', 'check'])
    cli.add_argument('fingerprint', nargs='?')
    args = cli.parse_args()
    if args.action == 'check':
        verified(args.topic)
    else:
        body, art = collect(args.topic, check=args.action == 'finish')
        key = sha(json.dumps([body, art]).encode())
        chapter = args.topic / 'README.md'
        if args.action == 'assemble':
            chapter.write_text(body, encoding='utf-8')
            print('Give this file and its figures to a fresh reader.', key)
        else:
            if args.fingerprint != key or chapter.read_text() != body:
                cli.error('The chapter changed since assembly. Repeat the reading.')
            proof = record(args.topic, body, art, recording=True)
            (args.topic / 'reading.json').write_text(json.dumps(proof, indent=2) + '\n')
