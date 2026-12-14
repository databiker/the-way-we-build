"""Exercise research packet preparation, collection and admission to review."""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import article_research as research

DAY = '2026-12-14'


def example(folder, method):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'report.md').write_text(f'# {method}\n[Source](https://example.org/{method})')
    log = [f'{key} · finding https://example.org/{method}/{i}'
           for i, key in enumerate(research.EVIDENCE[method])]
    if method == 'last30days':
        log[0] = 'Command · python3 scripts/last30days.py context'
        log[2] = 'Native results · 3 original posts'
    (folder / 'log.md').write_text('\n'.join(log))


def research_fixture(root):
    folder = root / 'research'
    folder.mkdir(exist_ok=True)
    (folder / 'input.md').write_bytes(research.brief(root, DAY))
    for method in research.PINS:
        example(folder / method, method)
        receipt = research.details(root, folder / method, method, DAY, 'complete', '')
        (folder / method / 'run.json').write_text(json.dumps(receipt))


class ResearchTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.root = self.base / 'article'
        self.root.mkdir()
        (self.root / 'questions.md').write_text('# Test\n[Article link](URL)\nPrior evidence old\nScope')
        research_fixture(self.root)
        self.reports = self.root / 'research'

    def test_no_missing_run(self):
        (self.reports / 'gemini/run.json').unlink()
        with self.assertRaisesRegex(ValueError, 'Missing gemini'):
            research.verify(self.root)

    def test_wrong_skill_with_same_directory_name(self):
        path = self.reports / 'gemini/run.json'
        item = json.loads(path.read_text())
        item['skill'] = json.loads((self.reports / 'deerflow/run.json').read_text())['skill']
        path.write_text(json.dumps(item))
        with self.assertRaisesRegex(ValueError, 'Recheck gemini'):
            research.verify(self.root)

    def test_changed_brief(self):
        (self.reports / 'input.md').write_text('Other brief')
        with self.assertRaisesRegex(ValueError, 'Shared research input'):
            research.verify(self.root)

    def test_stale_output(self):
        (self.reports / 'deerflow/report.md').write_text('https://example.org/edited')
        with self.assertRaisesRegex(ValueError, 'Recheck deerflow'):
            research.verify(self.root)

    def test_copied_report_even_with_new_hash(self):
        folder = self.reports / 'deerflow'
        (folder / 'report.md').write_bytes((self.reports / 'gemini/report.md').read_bytes())
        record = research.details(self.root, folder, 'deerflow', DAY, 'complete', '')
        (folder / 'run.json').write_text(json.dumps(record))
        with self.assertRaisesRegex(ValueError, 'Duplicate report'):
            research.verify(self.root)

    def test_missing_method_evidence(self):
        (self.reports / 'research-atlas/log.md').write_text('Seed · https://example.org')
        with self.assertRaisesRegex(ValueError, 'Snowball'):
            research.verify(self.root)

    def test_empty_native_results_must_be_disclosed(self):
        folder = self.reports / 'last30days'
        log = folder / 'log.md'
        log.write_text(log.read_text().replace('3 original posts', '0 eligible results'))
        with self.assertRaisesRegex(ValueError, 'native results'):
            research.verify(self.root)
        with self.assertRaisesRegex(ValueError, 'Explain the limit'):
            research.details(self.root, folder, 'last30days', DAY, 'limited', '')
        receipt = research.details(self.root, folder, 'last30days', DAY, 'limited', 'Only supplements')
        (folder / 'run.json').write_text(json.dumps(receipt))
        self.assertEqual(research.verify(self.root), ['last30days'])

    def test_common_input_and_isolated_packets(self):
        workspace = self.base / 'workers'
        cache = self.base / 'cache'
        pins = {}
        for key in research.PINS:
            folder = cache / key / 'skill'
            folder.mkdir(parents=True)
            (folder / 'SKILL.md').write_text(key)
            pins[key] = ('commit', key, research.digest(key.encode()))
        with patch.dict(research.PINS, pins), redirect_stdout(StringIO()):
            research.prepare(self.root, workspace, DAY, cache)
            for key in research.PINS:
                folder = workspace / key
                self.assertEqual({p.name for p in folder.iterdir()}, {'questions.md', 'skill'})
                self.assertEqual((folder / 'questions.md').read_text(),
                                 '# Test\n\nIndependent research · 14 December 2026\n\nScope\n')
                example(folder, key)
                (folder / 'scratch.md').write_text('do not copy')
                research.collect(self.root, workspace, key, DAY, 'complete', '')
                self.assertFalse((self.reports / key / 'scratch.md').exists())
            self.assertFalse(research.verify(self.root))
            (workspace / 'gemini/skill/SKILL.md').write_text('deerflow')
            with self.assertRaisesRegex(ValueError, 'does not match'):
                research.collect(self.root, workspace, 'gemini', DAY, 'complete', '')
            (workspace / 'deerflow/questions.md').write_text('changed')
            with self.assertRaisesRegex(ValueError, 'different brief'):
                research.collect(self.root, workspace, 'deerflow', DAY, 'complete', '')


if __name__ == '__main__':
    unittest.main()
