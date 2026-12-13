import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from lesson_flow import LEGACY, inspect, write


class FlowTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        examples = patch('lesson_flow.EXAMPLES', {self.root.resolve()})
        examples.start()
        self.addCleanup(examples.stop)
        write(self.root / 'flow.json', LEGACY)
        for stage, names in LEGACY.items():
            for name in names:
                (self.root / name).write_text(stage)
            self.assertEqual(inspect(self.root)[0], stage)
            inspect(self.root, stage)

    def test_research_change(self):
        (self.root / 'research.md').write_text('new report')
        with self.assertRaisesRegex(ValueError, 'research'):
            inspect(self.root, 'plan')
        inspect(self.root, 'research')
        self.assertEqual(inspect(self.root)[0], 'synthesis')

    def test_late_change(self):
        (self.root / 'section.md').write_text('revision')
        self.assertEqual(inspect(self.root)[0], 'lesson')
        inspect(self.root, 'lesson')
        self.assertEqual(inspect(self.root)[0], 'visuals')

    def test_resume(self):
        inspect(self.root, 'question')
        self.assertEqual(inspect(self.root)[0], 'review')

    def test_blank_plan(self):
        (self.root / 'lesson-plan.md').write_text('  ')
        with self.assertRaisesRegex(ValueError, 'plan'):
            inspect(self.root, 'plan')
