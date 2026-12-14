"""Exercise the production Pages build and its reviewed lesson."""
import json
from html.parser import HTMLParser
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import unquote, urlsplit

from PIL import Image

import storybook
import workshop_site


class Links(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.targets = []
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == 'id':
                self.ids.add(value)
            if key in ('src', 'href'):
                self.targets.append(value)


class StorybookTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.out = Path(temp.name) / 'the-way-we-build'
        workshop_site.build(cls.out)

    def test_cover_and_lesson(self):
        page = (self.out / 'copilot.html').read_text()
        topic = storybook.ROOT / json.loads(storybook.CONFIG.read_text())['opening']['topic']
        source = (topic / 'README.md').read_text()
        self.assertIn('href="contents.html"', page)
        self.assertIn('href="#lesson"', page)
        self.assertIn('href="#chapter"', page)
        self.assertIn(source.splitlines()[0][2:], page)
        self.assertNotIn('{{article}}', page)
        self.assertIn('Part I · What happens when I hit Go?', page)
        self.assertIn('Before I type anything', page)
        self.assertIn('What exactly have I opened?', page)
        self.assertIn('id="before-you-hit-go"', page)
        self.assertIn('id="copilot-controls"', page)
        self.assertIn('<h2 class="opening-subhead" id="has-it-seen-my-files">', page)
        self.assertNotIn('id="width" aria-pressed', page)
        questions = json.loads((topic / 'parts.json').read_text())
        self.assertEqual(len(questions), 6)
        for part in questions:
            title = (topic / part / 'section.md').read_text().splitlines()[0][2:]
            self.assertIn(title, page)
        self.assertIn('Read chapter', page)
        self.assertIn('worker.html#lesson', page)
        self.assertIn('issues/393', page)
        self.assertIn('issues/424', page)
        self.assertIn('id="retry"', page)
        self.assertLess(page.index('<button id="preview"'), page.index('id="what-is-github-copilot"'))
        self.assertEqual(page.count('src="art/places/workshop.webp"'), 1)
        self.assertIn('Start session in', page)
        self.assertLess(page.index('</article>'), page.index('Where do I look in Copilot?'))
        self.assertNotIn('three-guest', page)
        self.assertEqual(page.count('<p class="caption">'), 6)
        plates = [p for p in Links(self.out / 'copilot.html').targets if p.startswith('plates/')]
        self.assertEqual(len(plates), 6)
        self.assertEqual([Path(p).parent.name for p in plates], questions)
        for plate in plates:
            with Image.open(self.out / plate) as art:
                self.assertEqual(art.format, 'WEBP')
                art.load()

    def test_publication_opening(self):
        page = (self.out / 'index.html').read_text()
        self.assertIn('A machine that predicts', page)
        self.assertIn('Engineering dependable systems with probabilistic AI', page)
        self.assertIn('href="copilot.html#lesson"', page)
        self.assertIn('href="worker.html#lesson"', page)
        self.assertIn('href="contents.html"', page)
        self.assertNotIn('Candidate preview', page)
        self.assertIn('<main data-page-turn>', page)
        self.assertEqual(page.count('class="reading-illustration"'), 9)
        self.assertEqual(page.count('class="page-takeaway"'), 9)
        self.assertIn('Takeaway</div>', page)
        self.assertNotIn('<main data-page-turn>', (self.out / 'copilot.html').read_text())
        self.assertEqual([Path(p).stem for p in Links(self.out / 'index.html').targets if p.startswith('plates/')], ['generation', 'system'])
        from preview_publication import verify_publication
        verify_publication()

    def test_original_reading(self):
        page = (self.out / 'worker.html').read_text()
        self.assertIn('href="copilot.html#lesson"', page)
        self.assertIn('id="three-questions-worth-asking"', page)
        self.assertEqual(page.count('<table>'), 2)
        self.assertIn('the three-guest rule reaches the model', page.lower())
        plates = [url for url in Links(self.out / 'worker.html').targets if url.startswith('plates/')]
        self.assertEqual(len(plates), 3)
        for url in plates:
            with Image.open(self.out / url) as image:
                self.assertEqual(image.format, 'WEBP')
                image.load()

    def test_second_lesson(self):
        first = self.out / 'worker.html'
        second = self.out / 'lesson-2.html'
        self.assertIn('lesson-2.html#lesson', Links(first).targets)
        self.assertIn('worker.html#lesson', Links(second).targets)
        self.assertIn('copilot.html#lesson', Links(second).targets)
        self.assertIn('contents.html', Links(second).targets)
        page = second.read_text()
        self.assertIn('What is context engineering, and how do I do it?', page)
        self.assertIn('id="how-do-i-engineer-the-context"', page)
        self.assertEqual(page.count('<table>'), 2)
        self.assertEqual(page.count('<th scope="row">'), 9)
        self.assertEqual(page.count('<p class="caption">'), 1)
        self.assertLess(page.index('<strong>Context engineering</strong>'), page.index('<h2'))
        self.assertLess(page.index('id="how-do-i-know-it-works-reliably"'), page.index('id="one-short-example"'))
        self.assertIn('<strong>Harness engineering</strong>', page)
        self.assertNotIn('last available lesson', page)
        self.assertIn('lesson-3.html#lesson', Links(second).targets)
        self.assertNotIn('{{', page)
        plates = [url for url in Links(second).targets if url.startswith('plates/')]
        self.assertEqual([Path(p).stem for p in plates],
                         ['01-context'])
        self.assertIn('id="how-does-the-context-window-work"', page)
        self.assertIn('id="does-the-order-matter"', page)
        self.assertFalse(set(plates).intersection(Links(first).targets))
        for url in plates:
            with Image.open(self.out / url) as image:
                self.assertEqual(image.format, 'WEBP')
                image.load()

    def test_follow_a_skill_to_a_source(self):
        third = self.out / 'lesson-3.html'
        page = third.read_text()
        self.assertIn('lesson-2.html#lesson', Links(third).targets)
        self.assertIn('last available lesson', page)
        self.assertIn('microsoft-code-reference', page)
        self.assertIn('microsoft_docs_search', page)
        self.assertIn('reference-run-a-notebook', page)
        self.assertLess(page.index('The search is a separate action.'), page.index('<h2'))
        self.assertLess(page.index('What would you change next time?'),
                        page.index('What did Microsoft Learn settle?'))
        self.assertEqual(page.count('<p class="caption">'), 1)
        self.assertEqual(page.count('<th scope="row">'), 4)
        self.assertIn('plates/lesson-3/01-skill.webp', Links(third).targets)

    def test_stale_second_lesson_blocks_chapter(self):
        import subprocess
        stale = self.out.parent / 'second-stale'
        checks = [None] * 7 + [subprocess.CalledProcessError(1, 'check')]
        with patch.object(storybook.subprocess, 'run', side_effect=checks):
            with self.assertRaises(subprocess.CalledProcessError):
                storybook.render(stale)
        self.assertFalse((stale / 'index.html').exists())
        self.assertFalse((stale / 'lesson-2.html').exists())

    def test_local_links_under_pages_prefix(self):
        pages = {p: Links(p) for p in self.out.rglob('*.html')}
        self.assertIn(self.out / 'contents.html', pages)
        for source, links in pages.items():
            for raw in links.targets:
                url = urlsplit(raw)
                if url.scheme or url.netloc:
                    continue
                path = (source.parent / unquote(url.path)).resolve() if url.path else source
                if path.is_dir():
                    path /= 'index.html'
                self.assertTrue(path.is_relative_to(self.out) and path.is_file(), (source, raw))
                if url.fragment:
                    self.assertIn(unquote(url.fragment), pages[path].ids, (source, raw))

    def test_stale_review_cannot_render(self):
        import subprocess
        with patch.object(storybook.subprocess, 'run', side_effect=subprocess.CalledProcessError(1, 'check')):
            with self.assertRaises(subprocess.CalledProcessError):
                storybook.render(self.out.parent / 'stale')
        self.assertFalse((self.out.parent / 'stale/index.html').exists())


if __name__ == '__main__':
    unittest.main()
