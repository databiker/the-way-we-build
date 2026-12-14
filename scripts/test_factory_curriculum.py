"""Check book structure, intake failures and the local project trial."""
from contextlib import redirect_stdout
import csv
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import factory_curriculum as book
import lesson_flow as flow


class BookTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.targets = book.read_map()

    def start(self, code='W2'):
        with patch('sys.argv', ['lesson_flow.py', str(self.root), 'init', '--target', code]), \
                redirect_stdout(io.StringIO()):
            flow.main()

    def test_invalid_target_writes_nothing(self):
        with self.assertRaisesRegex(ValueError, 'Unknown book target'):
            self.start('ABC')
        self.assertFalse(list(self.root.iterdir()))

    def test_brief_before_research(self):
        self.start()
        path = self.root / 'brief.md'
        self.assertEqual(flow.inspect(self.root)[0], 'brief')
        with self.assertRaisesRegex(ValueError, 'Revisit brief'):
            flow.inspect(self.root, 'research')
        with self.assertRaisesRegex(ValueError, 'rationale'):
            flow.inspect(self.root, 'brief')
        path.write_text((book.ROOT / 'curriculum/examples/W2.md').read_text())
        flow.inspect(self.root, 'brief')
        question = self.root / 'question.md'
        question.write_text('How does a vector search work?')
        with self.assertRaisesRegex(ValueError, 'research question'):
            flow.inspect(self.root, 'question')
        question.write_text(self.targets['W2']['research'])
        with self.assertRaisesRegex(ValueError, 'reader question'):
            flow.inspect(self.root, 'question')
        question.write_text(self.targets['W2']['research'] + '\n' + book.check_brief(self.root)['reader_question'])
        flow.inspect(self.root, 'question')
        self.assertEqual(flow.inspect(self.root)[0], 'research')
        path.write_text(path.read_text() + 'Changed scope')
        self.assertEqual(flow.inspect(self.root)[0], 'brief')
        flow.inspect(self.root, 'brief')
        self.assertEqual(flow.inspect(self.root)[0], 'question')

    def test_stale_prerequisite_but_unrelated_edit_is_ok(self):
        self.start()
        (self.root / 'brief.md').write_text((book.ROOT / 'curriculum/examples/W2.md').read_text())
        flow.inspect(self.root, 'brief')
        with patch.object(book, 'read_map', return_value=self.targets):
            self.targets['I3']['check'] = 'A different outcome'
            self.assertEqual(flow.inspect(self.root)[0], 'question')
            self.targets['W1']['artifact'] = 'A different handoff'
            with self.assertRaisesRegex(ValueError, 'Stale'):
                flow.inspect(self.root)

    def test_cannot_drop_brief_or_copy_legacy_flow(self):
        for manifest in (flow.MAPPED, flow.LEGACY):
            flow.write(self.root / 'flow.json', manifest)
            with self.assertRaisesRegex(ValueError, 'book brief'):
                flow.inspect(self.root)

    def test_operator_criterion_must_measure_application(self):
        path = self.root / 'reviews'
        path.mkdir()
        tests = {'evals': [{'expectations': [text]} for text in ('explain', 'apply', 'change')]}
        for target, claim in [('W1', 'apply'), ('W2', 'explain'), ('W2', 'missing'), ('W2', 'apply')]:
            tests['operator'] = {'target': target, 'expectation': claim, 'why': 'explain'}
            flow.write(path / 'evals.json', tests)
            if target == 'W2' and claim == 'apply':
                self.assertEqual(book.check_transfer(self.root, self.targets['W2']), 'apply')
            else:
                with self.assertRaises(ValueError):
                    book.check_transfer(self.root, self.targets['W2'])

    def test_application_does_not_replace_unaided_purpose(self):
        path = self.root / 'reviews'
        path.mkdir()
        for why in [None, 'apply', 'change']:
            flow.write(path / 'evals.json', {
                'operator': {'target': 'W2', 'expectation': 'apply', 'why': why},
                'evals': [{'expectations': [t]} for t in ['explain', 'apply', 'change']]})
            with self.assertRaisesRegex(ValueError, 'unaided'):
                book.check_transfer(self.root, self.targets['W2'])

    def test_rationale_alone_cannot_replace_field_note(self):
        self.start()
        path = self.root / 'brief.md'
        path.write_text(path.read_text() + 'This topic matters.')
        with self.assertRaisesRegex(ValueError, 'field note'):
            flow.inspect(self.root, 'brief')

    def test_prerequisites_and_ids(self):
        path = self.root / 'map.csv'
        for delta in ({'id': 'O1'}, {'requires': 'Z9'}, {'requires': 'I3'},
                      {'requires': 'W2'}, {'requires': 'W1 W1'}, {'check': ''}):
            with self.subTest(delta=delta), path.open('w', newline='') as stream:
                writer = csv.DictWriter(stream, fieldnames=book.FIELDS)
                writer.writeheader()
                for key, row in self.targets.items():
                    writer.writerow({**row, **delta} if key == 'W2' else row)
            with self.assertRaises(ValueError):
                book.read_map(path)

    def test_every_source_accounted_once(self):
        book.check_audit(self.targets)
        for d in ('curriculum', 'guides/test', 'lessons/demo/illustrated-lesson'):
            (self.root / d).mkdir(parents=True)
        paths = ['guides/test/README.md', 'lessons/demo/illustrated-lesson/README.md']
        for name in paths:
            (self.root / name).touch()
        audit = self.root / 'curriculum/audit.md'
        rows = [f'| [Page](../{name}) | T2 | Adapt | Add a test. |\n' for name in paths]
        for contents in (rows[0], ''.join(rows * 2), ''.join(rows).replace('T2', 'U7')):
            audit.write_text(contents)
            with self.assertRaises(ValueError):
                book.check_audit(self.targets, self.root)
        audit.write_text(''.join(rows))
        self.assertEqual(book.check_audit(self.targets, self.root), (1, 1))

    def test_starter_expected_failure_and_review(self):
        project = book.ROOT / 'curriculum/project'
        for argv, code, expected in [(['lab.py', 'smoke'], 0, '1/1'),
                                     (['lab.py', 'check'], 1, '6/9'),
                                     (['review/replay.py'], 0, 'full 9/9')]:
            result = subprocess.run([sys.executable, '-B', *argv], cwd=project,
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, code, result.stderr)
            self.assertIn(expected, result.stdout)
            if argv[0] == 'review/replay.py':
                self.assertEqual(result.stdout.count('full 8/9'), 2)


if __name__ == '__main__':
    unittest.main()
