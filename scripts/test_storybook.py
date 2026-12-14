"""Exercise the production Pages build and its reviewed lesson."""
import json
import re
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
        page = (self.out / 'index.html').read_text()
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
        self.assertIn('<h2 id="has-it-seen-my-files">', page)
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
        self.assertEqual(page.count('<p class="caption">'), 8)
        plates = [p for p in Links(self.out / 'index.html').targets if p.startswith('plates/')]
        self.assertEqual(len(plates), 8)
        self.assertEqual([Path(p).parent.name for p in plates], [questions[0]] * 3 + questions[1:])
        for plate in plates:
            with Image.open(self.out / plate) as art:
                self.assertEqual(art.format, 'WEBP')
                art.load()

    def test_question_pages_have_one_plate_and_link_to_their_neighbors(self):
        page = (self.out / 'index.html').read_text()
        parts = re.findall(r'<section class="question" aria-labelledby="([^"]+)">(.*?)</section>',
                           page, re.S)
        ids = [anchor for anchor, _ in parts]
        self.assertEqual(len(set(ids)), 8)
        self.assertEqual(len(parts), 8)
        self.assertEqual(ids[:4], ['what-is-a-model', 'why-are-there-so-many-models',
                                   'which-model-should-i-choose', 'what-exactly-have-i-opened'])
        self.assertIn('id="whose-name-is-under-the-box"', parts[1][1])
        self.assertIn('class="page-note"', parts[2][1])
        self.assertIn('Deep reasoning and debugging', parts[2][1])
        self.assertIn('class="page-note"', parts[3][1])
        for i, (anchor, body) in enumerate(parts):
            with self.subTest(question=anchor):
                self.assertIn(f'<h1 id="{anchor}">', body)
                self.assertEqual(body.count('<h1 '), 1)
                self.assertEqual(body.count('<figure>'), 1)
                self.assertEqual(body.count('src="plates/'), 1)
                self.assertEqual(body.count('class="caption"'), 1)
                self.assertNotIn('<h3', body)
                expected = {}
                if i:
                    expected[ids[i - 1]] = 'prev'
                if i + 1 < len(ids):
                    expected[ids[i + 1]] = 'next'
                self.assertEqual(dict(re.findall(r'href="#([^"]+)" rel="(prev|next)"', body)),
                                 expected)
        for name in ['worker.html', 'lesson-2.html', 'lesson-3.html']:
            self.assertNotIn('class="question"', (self.out / name).read_text())

    def test_question_pages_reject_missing_figures(self):
        with self.assertRaisesRegex(ValueError, 'captioned illustration'):
            storybook.question_pages('<h1 id="example">A question</h1><p>Plain text</p>')

    def test_additional_breaks_keep_text_and_illustrations_together(self):
        plate = '<p><img src="plate.png"></p><p class="caption">Caption</p>'
        source = ('<h1 id="first">First</h1>' + plate + '<h3 id="next">Next</h3>'
                  '<p>Look again.</p>' + plate + '<h3 id="detail">Detail</h3>')
        pages = storybook.question_pages(source, ['next'])
        self.assertEqual(pages.count('<section '), 2)
        self.assertIn('<h1 id="next">Next</h1>', pages)
        self.assertIn('<h2 id="detail">Detail</h2>', pages)
        with self.assertRaisesRegex(ValueError, 'page break'):
            storybook.question_pages(source, ['unknown'])
        with self.assertRaisesRegex(ValueError, 'reading aid'):
            storybook.question_pages(source, ['next'], {'missing': 'Read this'})

    def test_original_reading(self):
        page = (self.out / 'worker.html').read_text()
        self.assertIn('href="index.html#lesson"', page)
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
        self.assertIn('index.html#lesson', Links(second).targets)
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
