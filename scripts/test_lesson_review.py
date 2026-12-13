"""Exercise the integration with real upstream formats and the actual CSV validator."""
import contextlib
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import lesson_flow
from lesson_review import review_inputs, verify_grades


class ReviewTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        examples = Path(__file__).resolve().parents[1] / 'experiments'
        self.reviews = self.root / 'reviews'
        shutil.copytree(examples / 'context-engineering/reviews', self.reviews)
        self.folder = self.root / 'illustrated-lesson'
        self.folder.mkdir()
        source = examples / 'context-illustration-comparison/illustrated-lesson/lesson-review.json'
        shutil.copy(source, self.folder / source.name)
        self.tests = json.loads((self.reviews / 'evals.json').read_text())
        self.grades = json.loads((self.reviews / 'grading.json').read_text())

    def test_replaced_expectation(self):
        self.grades['expectations'][0]['text'] = 'Easier criterion'
        with self.assertRaisesRegex(ValueError, 'reserved expectations'):
            verify_grades(self.tests, self.grades)

    def test_no_application(self):
        self.tests['evals'].pop()
        with self.assertRaisesRegex(ValueError, 'changed condition'):
            verify_grades(self.tests, self.grades)

    def test_missing_evidence(self):
        self.grades['expectations'][0]['evidence'] = ' '
        with self.assertRaisesRegex(ValueError, 'Missing evidence'):
            verify_grades(self.tests, self.grades)

    def test_inflated_score(self):
        self.grades['summary']['passed'] += 1
        with self.assertRaisesRegex(ValueError, 'summary'):
            verify_grades(self.tests, self.grades)

    def test_unresolved_claim_is_distinct_from_malformed_matrix(self):
        claims = self.reviews / 'claims.csv'
        original = claims.read_text()
        claims.write_text(original.replace(',supported,none,', ',partly_supported,scope,', 1))
        with self.assertRaisesRegex(ValueError, 'Revisit the evidence'):
            review_inputs(self.root, self.root)
        claims.write_text(original.replace(',supported,none,', ',supported,scope,', 1))
        with self.assertRaisesRegex(ValueError, 'Invalid claim matrix'):
            review_inputs(self.root, self.root)

    def test_unclosed_quote_cannot_swallow_an_unsupported_claim(self):
        claims = self.reviews / 'claims.csv'
        header = claims.read_text().splitlines()[0]
        claims.write_text(header + '\n'
                          'C1,Intro,methods,Selected passages,E1,supported,none,,"unfinished\n'
                          'C2,Table,methods,Missing rule,,unsupported,scope,No evidence,Review\n')
        with self.assertRaisesRegex(ValueError, 'invalid CSV'):
            review_inputs(self.root, self.root)

    def test_checkpoint_and_stale_reading(self):
        # Stub only the pre-existing figure check. Exercise the real review CLI.
        examples = patch.object(lesson_flow, 'EXAMPLES', {self.root.resolve()})
        examples.start()
        self.addCleanup(examples.stop)
        lesson_flow.write(self.root / 'flow.json', lesson_flow.LEGACY)
        for stage, files in lesson_flow.LEGACY.items():
            for name in files:
                (self.root / name).write_text(stage)
            lesson_flow.inspect(self.root, stage)

        def run(*args):
            with patch('sys.argv', ['lesson_flow.py', str(self.root), *args]), \
                    contextlib.redirect_stdout(io.StringIO()):
                lesson_flow.main()

        # Only skip the call to lesson_batch. The validator subprocess still runs.
        import subprocess
        real_run = subprocess.run
        def call(argv, **kwargs):
            if argv[1].endswith('lesson_batch.py'):
                return
            return real_run(argv, **kwargs)

        with patch.object(subprocess, 'run', side_effect=call):
            with self.assertRaisesRegex(ValueError, 'evidence changed'):
                run('check')
            run('record', 'review')
            run('check')
            for path in [self.reviews / 'application.md', self.folder / 'lesson-review.json']:
                original = path.read_bytes()
                path.write_bytes(original + b' ')
                with self.assertRaisesRegex(ValueError, 'evidence changed'):
                    run('check')
                path.write_bytes(original)


if __name__ == '__main__':
    unittest.main()
