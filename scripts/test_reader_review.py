"""Evidence must survive replay without rewriting questions or reader answers."""
from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from lesson_review import review_inputs
from reader_review import Trial


class EvidenceTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.review = self.root / 'reviews'
        self.art = self.root / 'illustrated-lesson'
        self.review.mkdir()
        self.art.mkdir()
        (self.root / 'flow.json').write_text('{"lesson":["section.md"]}')
        (self.art / 'README.md').write_text('Question\n![illustration](one.png)')
        (self.art / 'one.png').write_bytes(b'original image')
        (self.art / 'lesson-reader.md').write_text('A menu is a choice. I already knew that.')
        (self.review / 'application.md').write_text(
            '## Application\nI would look for the file. Which copy?\n'
            '## Changed condition\nI would stop.')
        self.test = self.review / 'evals.json'
        self.test.write_text(json.dumps(dict(
            operator=dict(target='B', expectation='Stop'),
            evals=[dict(prompt='Retell', expectations=['Describe the menu', 'Explain access']),
                   dict(prompt='Apply', expectations=['Find the right copy']),
                   dict(prompt='Change', expectations=['Stop'])])))
        self.trial = Trial(self.root)
        self.trial.prepare()
        self.form = json.loads(self.trial.path.read_text())
        for key, result, source, fit, text in [
                ('1.1', 'demonstrated', 'prior', 'aligned', 'A menu is a choice. I already knew that.'),
                ('1.2', 'untested', 'unknown', 'underasked', ''),
                ('2.1', 'partial', 'unknown', 'underasked', 'I would look for the file.'),
                ('3.1', 'demonstrated', 'mixed', 'aligned', 'I would stop.')]:
            quotes = [dict(phase=int(key[0]), text=text)] if text else []
            self.form['checks'][key].update(result=result, source=source, fit=fit, quotes=quotes,
                                            reason='Independent judgment for this fixture')
        self.form['observations'] = [dict(phase=2, text='Which copy?', route='chapter',
                                          action='Clarify which copy was selected.')]

    def check(self, form):
        self.trial.path.write_text(json.dumps(form))
        return Trial(self.root).check()

    def test_diagnosis_without_binary_grades(self):
        self.check(self.form)
        (self.review / 'README.md').write_text('Review')
        (self.art / 'lesson-review.json').write_text('{}')
        sample = Path(__file__).resolve().parents[1] / 'experiments/context-engineering/reviews'
        shutil.copy(sample / 'claims.csv', self.review)
        with redirect_stdout(StringIO()):
            saved = review_inputs(self.root, self.root, recording=True)
        self.assertIn('diagnosis.json', saved)
        self.assertNotIn('grading.json', saved)
        self.trial.path.unlink()
        with self.assertRaisesRegex(ValueError, 'independent reader diagnosis'):
            review_inputs(self.root, self.root, recording=True)

    def test_prepare_cannot_overwrite(self):
        self.check(self.form)
        with self.assertRaises(FileExistsError):
            self.trial.prepare()
        self.assertEqual(self.trial.check(), self.form)

    def test_row_and_key_integrity(self):
        for change in ('missing', 'extra', 'rewritten', 'extra count'):
            form = deepcopy(self.form)
            rows = form['checks']
            if change == 'missing':
                del rows['1.2']
            elif change == 'extra':
                rows['9.1'] = rows['1.1']
            elif change == 'rewritten':
                rows['2.1']['text'] = 'Easier check'
            else:
                form['passed'] = 4
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.check(form)
        self.trial.path.write_text('{"checks":{}, "checks":{}}')
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            self.trial.check()

    def test_incomplete_or_unsubstantiated_judgments(self):
        for key, field, value in [('1.1', 'source', None), ('1.1', 'fit', 'failed'),
                                  ('2.1', 'reason', ' '), ('2.1', 'result', True),
                                  ('2.1', 'quotes', []), ('1.2', 'source', 'prior'),
                                  ('1.2', 'result', 'misconception')]:
            form = deepcopy(self.form)
            form['checks'][key][field] = value
            with self.subTest(key=key, field=field), self.assertRaises(ValueError):
                self.check(form)

    def test_current_answer_must_support_a_decision(self):
        rows = self.form['checks']
        earlier = rows['1.1']['quotes'][0]
        rows['2.1']['quotes'].append(earlier)
        self.check(self.form)
        for quote in [earlier, dict(phase=3, text='I would stop.'),
                      dict(phase=2, text='I would stop.'), dict(phase=2, text='Another reader'),
                      dict(phase=True, text='A menu is a choice.')]:
            rows['2.1']['quotes'] = [quote]
            with self.subTest(quote=quote), self.assertRaises(ValueError):
                self.check(self.form)

    def test_observations_must_be_considered_and_sourced(self):
        for notes in [None, [dict(phase=2, text='Which copy?', route='chapter')],
                      [dict(phase=2, text='Invented', route='chapter', action='Edit')]]:
            self.form['observations'] = notes
            with self.assertRaises(ValueError):
                self.check(self.form)
        self.form['observations'] = []
        self.check(self.form)

    def test_all_inputs_bound_even_when_an_excerpt_still_matches(self):
        self.check(self.form)
        for path in (self.test, self.art / 'README.md', self.art / 'one.png',
                     self.art / 'lesson-reader.md', self.review / 'application.md'):
            original = path.read_bytes()
            path.write_bytes(original + b' ')
            with self.subTest(file=path), self.assertRaisesRegex(ValueError, 'evidence changed'):
                Trial(self.root).check()
            path.write_bytes(original)

    def test_report_preserves_distinctions(self):
        output = StringIO()
        with redirect_stdout(output):
            self.trial.report(self.check(self.form), detailed=True)
        for expected in ('2 demonstrated, 1 partial, 1 untested, 0 misconception',
                         '1 prior', '2 underasked', 'Which copy?', 'B demonstrated', 'I would stop.'):
            self.assertIn(expected, output.getvalue())
        self.assertNotIn('pass rate', output.getvalue())
