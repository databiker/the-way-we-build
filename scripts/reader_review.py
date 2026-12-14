"""Bind independent reader judgments to three frozen answers and an illustrated reading."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re

RESULTS = ('demonstrated', 'partial', 'untested', 'misconception')
SOURCES = ('lesson', 'prior', 'mixed', 'unknown')
FIT = ('aligned', 'underasked', 'mismatch')
ROUTES = ('chapter', 'assessment', 'follow-up')
PHASES = ('Unaided', 'Application', 'Changed condition')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def written(value):
    return isinstance(value, str) and bool(value.strip())


def unique_fields(pairs):
    data = dict(pairs)
    require(len(data) == len(pairs), 'Duplicate field in diagnosis')
    return data


def criteria(tests):
    cases = tests['evals']
    require(isinstance(cases, list) and len(cases) == 3,
            'Expected a reading, an application and a changed condition')
    rows = {}
    for phase, case in enumerate(cases, 1):
        items = case['expectations']
        require(written(case['prompt']) and isinstance(items, list) and items,
                f'Missing prompt or expectations in phase {phase}')
        for number, item in enumerate(items, 1):
            require(written(item) and item not in rows.values(), 'Use distinct expectations')
            rows[f'{phase}.{number}'] = item
    return rows


def check_prompt_cues(tests):
    """Require assessors to point to the request behind each transfer check."""
    criteria(tests)
    for phase, case in enumerate(tests['evals'][1:], 2):
        cues = case.get('prompt_cues')
        require(isinstance(cues, list) and len(cues) == len(case['expectations']),
                f'Phase {phase} needs one prompt cue per expectation')
        for cue in cues:
            require(written(cue) and cue in case['prompt'],
                    f'Phase {phase} cue must quote the actual prompt')


class Trial:
    """A lesson uses its assembly folder. A chapter uses relative image paths in the text."""

    def __init__(self, root, folder=None):
        chapter = (root / 'parts.json').is_file() and folder is None
        if chapter:
            test, first, later = ('integration-test.json', 'full-reader.md', 'integration-answers.md')
            self.path = root / 'integration-diagnosis.json'
            book = root / 'README.md'
        else:
            test, first, later = ('reviews/evals.json', 'illustrated-lesson/lesson-reader.md',
                                  'reviews/application.md')
            self.path = root / 'reviews/diagnosis.json'
            if folder is None:
                manifest = json.loads((root / 'flow.json').read_text())
                folder = (root / manifest['lesson'][0]).parent
            book = folder / 'illustrated-lesson/README.md'
        self.tests = json.loads((root / test).read_text())
        self.items = criteria(self.tests)
        reading = book.parent / Path(first).name
        follow = root / later
        match = re.split(r'(?m)^## (Application|Changed condition)[ \t]*$', follow.read_text())
        require(len(match) == 5 and not match[0].strip() and match[1::2] == list(PHASES[1:]),
                'Expected ## Application then ## Changed condition')
        self.answers = [reading.read_text(), match[2], match[4]]
        require(all(map(written, self.answers)), 'Missing a reader answer')
        self.inputs = {name: sha256(path.read_bytes()).hexdigest() for name, path in (
            ('test', root / test), ('reading', book), ('unaided', reading), ('followups', follow))}
        images = re.findall(r'!\[[^\]]*\]\(([\w./-]+\.png)\)', book.read_text())
        for image in images:
            require('..' not in Path(image).parts and not Path(image).is_absolute(), 'Invalid image path')
            self.inputs[image] = sha256((book.parent / image).read_bytes()).hexdigest()

    def prepare(self):
        blank = dict(result='', source='', fit='', quotes=[], reason='')
        form = dict(inputs=self.inputs, checks={key: dict(text=text, **blank)
                                              for key, text in self.items.items()}, observations=None)
        with self.path.open('x', encoding='utf-8') as out:
            json.dump(form, out, indent=2, ensure_ascii=False)
            out.write('\n')

    def check_quote(self, quote, latest, key):
        require(isinstance(quote, dict), f'{key} invalid reader quote')
        phase, text = quote.get('phase'), quote.get('text')
        require(type(phase) is int and 1 <= phase <= latest, f'{key} invalid or later phase')
        require(written(text) and text in self.answers[phase - 1], f'{key} unmatched reader quote')
        return phase

    def check(self):
        form = json.loads(self.path.read_text(), object_pairs_hook=unique_fields)
        require(isinstance(form, dict) and set(form) == {'inputs', 'checks', 'observations'},
                'Expected inputs, checks and observations')
        require(form['inputs'] == self.inputs, 'Reader evidence changed. Revisit the trial.')
        rows = form['checks']
        require(isinstance(rows, dict) and rows.keys() == self.items.keys(),
                'Review every reserved check exactly once')
        for key, text in self.items.items():
            r = rows[key]
            phase = int(key.split('.')[0])
            require(isinstance(r, dict) and r.get('text') == text, f'{key} changed expectation')
            require(set(r) == {'text', 'result', 'source', 'fit', 'quotes', 'reason'},
                    f'{key} incomplete reader judgment')
            require(r['result'] in RESULTS and r['source'] in SOURCES and r['fit'] in FIT
                    and written(r['reason']) and isinstance(r['quotes'], list),
                    f'{key} incomplete reader judgment')
            cited = {self.check_quote(q, phase, key) for q in r['quotes']}
            if r['result'] == 'untested':
                require(r['source'] == 'unknown', f'{key} cannot infer learning without evidence')
            else:
                require(phase in cited, f'{key} needs evidence in the current answer')
        require(isinstance(form['observations'], list), 'Review volunteered feedback explicitly')
        for note in form['observations']:
            self.check_quote(note, 3, 'Observation')
            require(note.get('route') in ROUTES and written(note.get('action')), 'Missing route or action')
        return form

    def report(self, form, detailed=False):
        rows = form['checks']
        print(self.path)
        for phase, name in enumerate(PHASES, 1):
            group = [r for key, r in rows.items() if key.startswith(f'{phase}.')]
            print(name, counts(group, 'result', RESULTS))
        print('Evidence', counts(rows.values(), 'result', RESULTS))
        print('Attribution', counts(rows.values(), 'source', SOURCES))
        print('Prompt fit', counts(rows.values(), 'fit', FIT))
        print('Reader observations', counts(form['observations'], 'route', ROUTES))
        operator = self.tests.get('operator')
        if operator:
            row = next((r for r in rows.values() if r['text'] == operator['expectation']), None)
            require(row is not None, 'Missing reserved operator expectation')
            print(operator['target'], row['result'], row['reason'])
        if detailed:
            print('\n| Check | Evidence | Source | Prompt fit | Reader evidence | Reason |\n| --- | --- | --- | --- | --- | --- |')
            for key, text in self.items.items():
                row = rows[key]
                quotes = ' · '.join(f"{q['phase']} “{q['text']}”" for q in row['quotes'])
                cells = [key + ' ' + text, row['result'], row['source'], row['fit'], quotes, row['reason']]
                print('| ' + ' | '.join(s.replace('|', r'\|').replace('\n', ' ') for s in cells) + ' |')
            for note in form['observations']:
                print(f"\n{note['route']} · “{note['text']}” — {note['action']}")


def counts(rows, field, choices):
    numbers = Counter(r[field] for r in rows)
    return ', '.join(f'{numbers[key]} {key}' for key in choices)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('folder', type=Path)
    cli.add_argument('action', choices=['prepare', 'check', 'report'])
    args = cli.parse_args()
    try:
        trial = Trial(args.folder)
        if args.action == 'prepare':
            trial.prepare()
            print('Give the frozen trial and empty form to an independent grader.', trial.path)
        else:
            trial.report(trial.check(), detailed=args.action == 'report')
    except (KeyError, OSError, TypeError, ValueError) as exc:
        cli.error(str(exc))
