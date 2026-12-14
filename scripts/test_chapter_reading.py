"""The combined reading must stay matched to its inputs and the reader's evidence."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import chapter_reading as reading


class ChapterReadingTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.chapter = Path(temporary.name) / 'chapter'
        source = Path(__file__).resolve().parents[1] / 'lessons/chapter-01'
        shutil.copytree(source, self.chapter)
        self.parts = json.loads((self.chapter / 'parts.json').read_text())
        # Site integration tests run the six lesson validators for real.
        check = patch.object(reading.subprocess, 'run')
        self.calls = check.start()
        self.addCleanup(check.stop)

    def test_assembly_qualifies_images_and_checks_every_part(self):
        text, figures = reading.verified(self.chapter)
        self.assertEqual(self.calls.call_count, len(self.parts))
        expected = []
        for part in self.parts:
            path = self.chapter / part / 'illustrated-lesson' / 'lesson-review.json'
            hashes = json.loads(path.read_text())['images']
            self.assertTrue(hashes)
            expected.extend((part, digest) for digest in hashes)
        self.assertEqual([(path.split('/')[0], digest) for path, digest in figures.items()], expected)
        self.assertEqual(sum(line.startswith('# ') for line in text.splitlines()), 1)
        self.assertEqual(sum(line.startswith('## ') for line in text.splitlines()), len(self.parts) - 1)

    def test_changed_answer_requires_review(self):
        (self.chapter / 'integration-answers.md').write_text('New answer')
        with self.assertRaisesRegex(ValueError, 'full chapter trial'):
            reading.verified(self.chapter)

    def test_incorrect_grade_count_cannot_be_recaptured(self):
        path = self.chapter / 'integration-grading.json'
        result = json.loads(path.read_text())
        result['summary']['passed'] += 1
        path.write_text(json.dumps(result))
        with self.assertRaisesRegex(ValueError, 'Grading summary'):
            reading.record(self.chapter, *reading.collect(self.chapter))

    def test_reordered_reading_invalidates_chapter(self):
        (self.chapter / 'parts.json').write_text(json.dumps(self.parts[::-1]))
        with self.assertRaisesRegex(ValueError, 'no longer matches'):
            reading.verified(self.chapter)

    def test_replaced_figure_cannot_borrow_approval(self):
        figure = next((self.chapter / self.parts[2] / 'illustrated-lesson').glob('*.png'))
        figure.write_bytes(b'other edition')
        with self.assertRaisesRegex(ValueError, 'image differs'):
            reading.verified(self.chapter)

    def test_invalid_paths_and_duplicates_are_rejected(self):
        for parts in [[], ['../other'], [self.parts[0]] * 2, [None]]:
            with self.subTest(parts=parts):
                (self.chapter / 'parts.json').write_text(json.dumps(parts))
                with self.assertRaisesRegex(ValueError, 'distinct numbered'):
                    reading.collect(self.chapter)

    def test_fresh_chapter_needs_diagnosis_even_with_old_grades(self):
        (self.chapter / 'integration-diagnosis.json').unlink()
        with self.assertRaisesRegex(ValueError, 'independent chapter diagnosis'):
            reading.record(self.chapter, *reading.collect(self.chapter), recording=True)

    def test_replay_preserves_test_and_new_reservation_requires_cues(self):
        (self.chapter / 'integration-grading.json').unlink()
        proof = reading.record(self.chapter, *reading.collect(self.chapter), recording=True)
        self.assertIn('integration-diagnosis.json', proof['trial'])
        self.assertNotIn('integration-grading.json', proof['trial'])
        (self.chapter / 'reading.json').unlink()
        with self.assertRaisesRegex(ValueError, 'prompt cue'):
            reading.record(self.chapter, *reading.collect(self.chapter), recording=True)
