import contextlib
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import lesson_batch as b


class BatchTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.d = Path(temp.name)
        self.out = self.d / 'illustrated-lesson'
        self.project = Path(__file__).resolve().parents[1] / 'experiments/context-illustration-comparison'
        for f in ('placement.json', 'section.md', 'visual-plan.md'):
            shutil.copy(self.project / f, self.d)
        self.jobs = b.orders(self.d)
        with contextlib.redirect_stdout(io.StringIO()):
            b.dispatch(self.d, 3)

    def approve(self, key):
        work = self.out / 'work' / key
        dest = self.out / self.jobs[key][1]
        shutil.copy(self.project / 'illustrated-lesson' / self.jobs['01'][1], dest)
        for n in ('critique', 'reader'):
            (work / (n + '.md')).write_text('Test review')
        b.accept(self.d, key, b.digest(dest.read_bytes()), 'Alt text', '', 'Test pass')

    def test_resume_and_limit(self):
        self.approve('01')
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            b.dispatch(self.d, 1)
        self.assertIn('01 accepted, skip', output.getvalue())
        self.assertIn('02 illustrate', output.getvalue())
        self.assertNotIn('03 illustrate', output.getvalue())
        with self.assertRaises(FileNotFoundError):
            b.assemble(self.d)

    def test_changed_inputs_block(self):
        self.approve('01')
        p = self.out / self.jobs['01'][1]
        old = p.read_bytes()
        p.write_bytes(old[:20] + b'x' + old[21:])
        with self.assertRaises(ValueError):
            b.verified(self.d, '01')
        p.write_bytes(old)
        (self.out / 'work/01/reader.md').write_text('Altered reading')
        with self.assertRaises(ValueError):
            b.verified(self.d, '01')

    def test_finish_rejects_reapproved_replacement_with_same_markdown(self):
        for key in self.jobs:
            self.approve(key)
        def run(*args):
            output = io.StringIO()
            with patch('sys.argv', ['lesson_batch.py', str(self.d), *args]), contextlib.redirect_stdout(output):
                b.main()
            return output.getvalue()
        original = run('assemble').split()[-1]
        page = (self.out / 'README.md').read_bytes()
        (self.out / 'lesson-reader.md').write_text('I read the original lesson.')
        image = self.out / self.jobs['01'][1]
        shutil.copy(self.project / 'illustrated-lesson' / self.jobs['02'][1], image)
        b.accept(self.d, '01', b.digest(image.read_bytes()), 'Alt text', '', 'Reviewed new image')
        self.assertEqual(page, b.assemble(self.d))
        with self.assertRaisesRegex(ValueError, 'illustrations changed'):
            run('finish', original)
        self.assertFalse((self.out / 'lesson-review.json').exists())
        updated = run('assemble').split()[-1]
        self.assertNotEqual(original, updated)
        (self.out / 'lesson-reader.md').write_text('I read the new lesson.')
        run('finish', updated)
        run('check')
        _, images = b.assemble_with_images(self.d)
        self.assertNotEqual(updated, b.reading_fingerprint(page, images[::-1]))

    def test_stable_and_ordered(self):
        for key in self.jobs:
            self.approve(key)
        result = b.assemble(self.d)
        self.assertEqual(result, b.assemble(self.d))
        self.assertNotIn(b'mermaid', result)
        self.assertEqual(result.count(b'![Alt text]'), 3)
        for _, name, slot in self.jobs.values():
            self.assertIn(('(' + name + ')\n\n## ' + slot['before']).encode(), result)
        path = self.d / 'section.md'
        path.write_text(path.read_text() + '\n## Three questions worth asking\n')
        with self.assertRaises(ValueError):
            b.assemble(self.d)


if __name__ == '__main__':
    unittest.main()
