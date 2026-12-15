"""Check the publication inputs, acceptance gate and rendered Pages artifact."""

from html import unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

from PIL import Image

import storybook


class Links(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids = set()
        self.targets = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == "id":
                self.ids.add(value)
            if key in ("src", "href"):
                self.targets.append(value)
            if key == "style":
                self.targets.extend(re.findall(r"url\(([^)]+)\)", value))


class StorybookTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.out = Path(temp.name) / "the-way-we-build"
        storybook.render(cls.out)
        cls.page = (cls.out / "index.html").read_text(encoding="utf-8")
        cls.links = Links(cls.page)

    def test_book_only(self):
        self.assertEqual(
            {p.name for p in self.out.iterdir()},
            {"index.html", "404.html", "art", "plates"},
        )
        self.assertIn('href="/the-way-we-build/"', (self.out / "404.html").read_text())
        self.assertIn("A machine that predicts", self.page)
        self.assertIn("Open the book", self.page)
        self.assertIn("<main data-page-turn>", self.page)
        self.assertIn('href="#chapter"', self.page)
        self.assertIn('href="#lesson"', self.page)
        self.assertIn(
            "blob/main/book/chapters/01-a-machine-that-predicts/record.md", self.page
        )
        self.assertNotIn("{{", self.page)
        self.assertNotIn("Preview", self.page)

    def test_pages_and_figures(self):
        pages = json.loads((storybook.CHAPTER / "page-design.json").read_text())[
            "pages"
        ]
        self.assertEqual(len(pages), 9)
        self.assertTrue(set(pages) <= self.links.ids)
        self.assertEqual(self.page.count('class="reading-illustration"'), len(pages))
        self.assertEqual(self.page.count('class="page-takeaway"'), len(pages))
        self.assertEqual(
            [url for url in self.links.targets if url.startswith("plates/")],
            ["plates/generation.webp", "plates/probability.webp", "plates/system.webp"],
        )

    def test_talking_owl(self):
        pages = json.loads((storybook.CHAPTER / "page-design.json").read_text())["pages"]
        owl = "art/reading/characters/owl-speaking.webp"
        self.assertEqual(self.links.targets.count(owl), len(pages))
        with Image.open(self.out / owl) as image:
            self.assertIn("A", image.getbands())
        lines = re.findall(r'<div class="takeaway-copy"><p>([^<]+)</p>', self.page)
        self.assertEqual(
            [unescape(line) for line in lines],
            [page["takeaway"] for page in pages.values()],
        )

    def test_workshop_diagrams(self):
        chapter = storybook.CHAPTER
        for name in ("generation", "probability", "system"):
            with self.subTest(diagram=name):
                svg = ET.parse(chapter / f"{name}.svg")
                images = svg.findall(".//{http://www.w3.org/2000/svg}image")
                self.assertTrue(images)
                for image in images:
                    href = image.attrib["{http://www.w3.org/1999/xlink}href"]
                    self.assertFalse(Path(href).is_absolute())
                    asset = (chapter / href).resolve()
                    self.assertTrue(asset.is_file(), href)
                    self.assertTrue(
                        asset.is_relative_to(storybook.ROOT / "design")
                        or asset.is_relative_to(chapter / "scenes"),
                        href,
                    )
                _, _, width, height = map(float, svg.getroot().attrib["viewBox"].split())
                with Image.open(self.out / "plates" / f"{name}.webp") as plate:
                    self.assertEqual(plate.width, 2400)
                    self.assertIn("A", plate.getbands())
                    self.assertAlmostEqual(
                        plate.width / plate.height, width / height, delta=0.001
                    )

    def test_chapter_scenes(self):
        chapter = storybook.CHAPTER
        pages = json.loads((chapter / "page-design.json").read_text())["pages"]
        urls = [u for u in self.links.targets if u.startswith("art/reading/scenes/")]
        self.assertEqual(len(set(urls)), len(pages))
        self.assertEqual(
            urls,
            [
                f"art/reading/{Path(p['illustration']).with_suffix('.webp')}"
                for p in pages.values()
            ],
        )
        self.assertEqual(
            {p["illustration"] for p in pages.values()},
            {
                p.relative_to(chapter).as_posix()
                for p in (chapter / "scenes").glob("*.png")
            },
        )
        for page, url in zip(pages.values(), urls):
            with Image.open(chapter / page["illustration"]) as source, Image.open(
                self.out / url
            ) as rendered:
                self.assertAlmostEqual(
                    source.width / source.height,
                    rendered.width / rendered.height,
                    delta=0.005,
                )
            self.assertIn(
                f'src="{url}" alt="{storybook.escape(page["alt"])}"', self.page
            )

    def test_reject_invalid_scene(self):
        chapter = storybook.CHAPTER
        meta = json.loads((chapter / "page-design.json").read_text())
        article = "".join(f'<h2 id="{key}">Page</h2>' for key in meta["pages"])
        first, second, *_ = meta["pages"].values()
        for change, reason in [
            ({"alt": " "}, "alt text"),
            ({"illustration": "../other.png"}, "Invalid page illustration"),
            ({"sha256": "changed"}, "changed page illustration"),
            (second, "Repeated page illustration"),
        ]:
            with self.subTest(reason=reason), patch.dict(first, change), patch.object(
                storybook.json, "loads", return_value=meta
            ), patch.object(storybook, "export", return_value=(1600, 682)):
                with self.assertRaisesRegex(ValueError, reason):
                    storybook.decorate_reading_pages(
                        article, chapter, self.out.parent / "invalid"
                    )

    def test_links_and_artwork_under_pages_prefix(self):
        for raw in set(self.links.targets):
            url = urlsplit(raw)
            if url.scheme or url.netloc:
                continue
            if url.fragment:
                self.assertIn(unquote(url.fragment), self.links.ids)
            if url.path:
                path = (self.out / unquote(url.path)).resolve()
                self.assertTrue(path.is_relative_to(self.out) and path.is_file(), raw)
                with Image.open(path) as image:
                    self.assertEqual(image.format, "WEBP")
                    image.load()

    def test_documentation_links(self):
        root = storybook.ROOT
        for md in root.rglob("*.md"):
            if md.relative_to(root).parts[0] not in {
                ".github",
                "README.md",
                "site",
                "design",
                "book",
            }:
                continue
            for raw in re.findall(
                r'\]\(([^)]+)\)|<img src="([^"]+)"', md.read_text(encoding="utf-8")
            ):
                link = urlsplit(raw[0] or raw[1])
                if link.scheme or link.netloc or not link.path:
                    continue
                target = (md.parent / unquote(link.path)).resolve()
                self.assertTrue(
                    target.is_relative_to(root) and target.exists(), (md, link.path)
                )

    def test_stale_chapter_or_review_blocks_publication(self):
        chapter = storybook.CHAPTER
        original = storybook.digest
        for name in (
            "README.md",
            "generation.png",
            "probability.png",
            "system.png",
            "reviews/round-3/grader.response.txt",
            "reviews/system-diagram.md",
            "reviews/token-diagrams.md",
        ):
            with self.subTest(name=name):

                def changed(path):
                    return "stale" if path == chapter / name else original(path)

                with patch.object(storybook, "digest", changed):
                    with self.assertRaisesRegex(
                        ValueError, "Stale publication acceptance"
                    ):
                        storybook.render(self.out.parent / "stale")
                self.assertFalse((self.out.parent / "stale/index.html").exists())

    def test_incomplete_evidence_blocks_publication(self):
        chapter = storybook.CHAPTER
        receipt = json.loads((chapter / "acceptance.json").read_text())
        receipt["evidence"].popitem()
        with patch.object(storybook.json, "loads", return_value=receipt):
            with self.assertRaisesRegex(ValueError, "evidence missing"):
                storybook.verify_publication(chapter)

    def test_reject_stale_or_incomplete_page_design(self):
        chapter = storybook.CHAPTER
        with patch.object(storybook, "digest", return_value="changed"):
            with self.assertRaisesRegex(ValueError, "takeaways require review"):
                storybook.decorate_reading_pages("", chapter, self.out)
        with self.assertRaisesRegex(ValueError, "design entry"):
            storybook.decorate_reading_pages(
                '<h1 id="replacement">New</h1>', chapter, self.out
            )

    def test_dirty_output_cannot_leak_to_pages(self):
        with self.assertRaisesRegex(ValueError, "empty output"):
            storybook.render(self.out)

    def test_preview_is_marked(self):
        folder = self.out.parent / "preview"
        with patch.object(storybook, "verify_publication") as verify:
            storybook.render(folder, preview=True)
            verify.assert_not_called()
        self.assertIn(
            "Preview · acceptance unchecked", (folder / "index.html").read_text()
        )


if __name__ == "__main__":
    unittest.main()
