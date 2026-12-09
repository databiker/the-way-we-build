"""Publication checks: scope, canonical content, Pages URLs and unchanged image bytes."""
import hashlib
import tempfile
import unittest
from contextlib import contextmanager
from html.parser import HTMLParser
from pathlib import Path
from unittest.mock import patch
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET

import book
from build_site import ROOT, Guide, Site, published_guides


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.refs, self.ids, self.images, self.links = [], [], [], []
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag == "img":
            self.images.append(attrs)
        if tag == "a":
            self.links.append(attrs)
        for key in ("href", "src"):
            if attrs.get(key):
                self.refs.append(attrs[key])


class PublicationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.site = Site(Path(cls.tmp.name) / "site", "/the-way-we-build")
        cls.site.build()

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_only_reviewed_guides_are_published_in_book_order(self):
        expected = [source.resolve() for _, topics in book.inventory()
                    for _, guides in topics for source in guides
                    if book.guide_status(source) == "Reviewed"]
        self.assertEqual([g.source.resolve() for g in self.site.guides], expected)
        pages = list((self.site.out / "guides").glob("*/index.html"))
        self.assertEqual(len(pages), len(expected))
        original = book.guide_status
        removed = expected[0]
        with patch("book.guide_status", side_effect=lambda path: "Illustrated draft" if path.resolve() == removed else original(path)):
            self.assertNotIn(removed, [g.source.resolve() for g in published_guides()])

    def test_all_local_links_images_scripts_and_fragments_resolve_below_pages_base(self):
        self.assert_local_links(self.site)

    def test_cover_and_contents_expose_parts_instead_of_a_flat_guide_catalog(self):
        home = Page(self.site.out / "index.html")
        part_links = [ref for ref in home.refs if ref.startswith(self.site.url("book/"))]
        # The cover begins at the first chapter; the contents then list all four parts.
        self.assertEqual(part_links[1:], [self.site.url(p.route) for p in self.site.parts])
        self.assertFalse(any(ref.startswith(self.site.url("guides/")) for ref in home.refs))

    def test_chapter_contents_follow_the_index_and_keep_drafts_unpublished(self):
        available = [c for c in self.site.chapters if c.guides]
        pages = list((self.site.out / "book").glob("*/*/index.html"))
        self.assertEqual(len(pages), len(available))
        for part in self.site.parts:
            part_text = (self.site.out / part.route / "index.html").read_text()
            for chapter in part.chapters:
                self.assertIn(chapter.title.replace("&", "&amp;"), part_text)
                path = self.site.out / chapter.route / "index.html"
                if not chapter.guides:
                    self.assertFalse(path.exists())
                    continue
                page = Page(path)
                links = [urlsplit(x["href"]).path for x in page.links
                         if urlsplit(x.get("href", "")).path.startswith(self.site.url("guides/"))]
                self.assertEqual(links[1:], [self.site.url(g.route) for g in chapter.guides])

    def test_reading_position_and_navigation_are_scoped_to_the_chapter(self):
        for chapter in self.site.chapters:
            for i, guide in enumerate(chapter.guides):
                path = self.site.out / guide.route / "index.html"
                text, page = path.read_text(), Page(path)
                self.assertIn(f"Chapter {chapter.number} · Guide {chapter.position(guide)} of {len(chapter.sources)}", text)
                self.assertEqual([a["href"] for a in page.links if a.get("aria-current") == "page"],
                                 [self.site.url(guide.route)])
                previous = [a["href"] for a in page.links if a.get("rel") == "prev"]
                self.assertEqual(previous, [self.site.url(chapter.guides[i - 1].route)] if i else [])
                if i + 1 < len(chapter.guides):
                    self.assertEqual([a["href"] for a in page.links if a.get("rel") == "next"],
                                     [self.site.url(chapter.guides[i + 1].route)])

    @contextmanager
    def chapter_fixture(self, published=(0, 1, 2), next_available=True):
        """Explicit publication states, independent of the live collection's gaps."""
        first_part, second_part = self.site.parts[:2]
        first, following = first_part.chapters[:2]
        guides = first.guides[:3]
        next_guide = following.guides[0]
        later = next(g for g in self.site.guides if g.gid == "06.04")
        later_chapter = self.site.chapter_for[later.source.resolve()]
        inventory = [(first_part.source, [(first.source, [g.source for g in guides]),
                                          (following.source, [next_guide.source])]),
                     (second_part.source, [(later_chapter.source, [later.source])])]
        reviewed = [guides[i] for i in published] + ([next_guide] if next_available else []) + [later]
        with tempfile.TemporaryDirectory() as tmp:
            with patch("book.inventory", return_value=inventory), patch("build_site.published_guides", return_value=reviewed):
                site = Site(Path(tmp) / "site", "/the-way-we-build")
            site.chapter_pages()
            site.guide_pages()
            yield site

    def test_completed_chapter_enters_the_next_chapter_through_its_opening(self):
        with self.chapter_fixture() as site:
            first, following = site.chapters[:2]
            source = site.out / first.guides[-1].route / "index.html"
            next_links = [a["href"] for a in Page(source).links if a.get("rel") == "next"]
            self.assertEqual(next_links, [site.url(following.route)])
            self.assertIn("end of Chapter 1", source.read_text())

    def test_unwritten_next_chapter_stops_the_reader_without_skipping_to_another_part(self):
        with self.chapter_fixture(next_available=False) as site:
            chapter, following = site.chapters[:2]
            source = site.out / chapter.guides[-1].route / "index.html"
            page = Page(source)
            self.assertFalse(any(a.get("rel") == "next" for a in page.links))
            self.assertNotIn(site.url("guides/06.04/"), page.refs)
            self.assertIn(f"{following.title}, is being written", source.read_text())
            self.assertIn(site.url(chapter.part_route), page.refs)

    def test_partial_chapter_preserves_canonical_positions_and_does_not_claim_completion(self):
        for published in ((1,), (0, 2)):
            with self.subTest(published=published), self.chapter_fixture(published=published) as site:
                chapter = site.chapters[0]
                opening = (site.out / chapter.route / "index.html").read_text()
                action = "Begin this chapter" if published[0] == 0 else "Read an available guide"
                self.assertIn(action, opening)
                self.assertIn(chapter.availability, opening)
                for index, guide in zip(published, chapter.guides):
                    self.assertEqual(chapter.position(guide), index + 1)
                    self.assertIn(f'li value="{index + 1}"', opening)
                if len(published) > 1:
                    first = (site.out / chapter.guides[0].route / "index.html").read_text()
                    self.assertIn("Next available guide", first)
                last = (site.out / chapter.guides[-1].route / "index.html").read_text()
                self.assertIn("end of the available guides", last)
                self.assertNotIn(f"end of Chapter {chapter.number}", last)

    def assert_local_links(self, site):
        for source in site.out.rglob("*.html"):
            for ref in Page(source).refs:
                url = urlsplit(ref)
                if url.scheme or url.netloc:
                    continue
                with self.subTest(page=source.name, ref=ref):
                    if not url.path:
                        target = source
                    else:
                        self.assertTrue(url.path.startswith("/the-way-we-build/"))
                        target = site.out / unquote(url.path.removeprefix("/the-way-we-build/"))
                    if target.is_dir():
                        target /= "index.html"
                    self.assertTrue(target.is_file(), ref)
                    if url.fragment:
                        self.assertIn(unquote(url.fragment), Page(target).ids)

    def test_curated_examples_cannot_bypass_publication_status(self):
        removed = {g.source.resolve() for g in self.site.guides if g.gid in {"07.03", "06.30"}}
        original = book.guide_status
        with tempfile.TemporaryDirectory() as tmp:
            with patch("book.guide_status", side_effect=lambda path: "Illustrated draft" if path.resolve() in removed else original(path)):
                site = Site(Path(tmp) / "site", "/the-way-we-build")
                site.build()
            home = (site.out / "index.html").read_text()
            self.assertNotIn("A shared definition.", home)
            self.assertNotIn("An illustrated Silver ledger", home)
            self.assert_local_links(site)
            walkthrough = (site.out / "how-we-build/index.html").read_text()
            self.assertIn('href="https://github.com/databiker/the-way-we-build/pull/173"', walkthrough)
            self.assertIn("(review history on GitHub)", walkthrough)

    def test_published_media_matches_canonical_bytes(self):
        images = list((self.site.out / "media").rglob("*"))
        self.assertTrue(any(path.suffix == ".png" for path in images))
        for copied in images:
            if copied.is_file():
                original = ROOT / copied.relative_to(self.site.out / "media")
                self.assertEqual(hashlib.sha256(copied.read_bytes()).digest(),
                                 hashlib.sha256(original.read_bytes()).digest())

    def test_reader_pages_keep_evidence_and_accessible_image_fallback(self):
        for guide in self.site.guides:
            text = (self.site.out / guide.route / "index.html").read_text()
            self.assertIn(guide.title.replace("&", "&amp;"), text)
            self.assertNotIn("**Status:**", text)
            self.assertNotIn("**Guide ID:**", text)
            self.assertNotIn("Editable illustration source", text)
            page = Page(self.site.out / guide.route / "index.html")
            image_urls = [im["src"] for im in page.images if "src" in im]
            self.assertTrue(image_urls)
            for image in page.images:
                if image.get("src"):
                    self.assertTrue(image.get("alt"))
                    self.assertIn(image["src"], page.refs)
                    self.assertIn('href="' + image["src"] + '"', text)
            self.assertIn("Sources and research", text)
            self.assertIn("issues/new?title=Reader%20feedback", text)
        # Check renderer behavior without requiring a live guide to keep a table.
        table_body = ("# Table example\n\n| Input | Room left |\n| --- | --- |\n"
                      "| Relevant section | Up to 700 tokens |\n")
        with patch("book.read", return_value=table_body):
            comparison = self.site.render_guide(self.site.guides[0])
        self.assertIn("<table>", comparison)
        self.assertIn("table-scroll", comparison)
        self.assertIn("Up to 700 tokens", comparison)
        monitor = (self.site.out / "guides/06.30/index.html").read_text()
        self.assertIn("(draft on GitHub)", monitor)

    def test_root_hosting_and_invalid_base_path(self):
        self.assertEqual(Site(Path(self.tmp.name) / "root", "").url("guides/01.12/"), "/guides/01.12/")
        with self.assertRaises(ValueError):
            Site(Path(self.tmp.name) / "bad", "https://example.com")

    def test_bare_practice_details_render_content_and_copy_capture_bytes(self):
        source = ROOT / "book/01-the-worker/04-working-with-an-agent/04-meet-github-copilot/README.md"
        guide = Guide(source, "01.09", "Meet GitHub Copilot", "The Worker", "Working with an agent")
        before = source.read_bytes()
        rendered = self.site.render_guide(guide)
        practice = ET.fromstring("<root>" + rendered + "</root>").find("details")
        self.assertIsNotNone(practice)
        self.assertNotIn("markdown", practice.attrib)
        self.assertEqual(practice.findtext("summary"), "Try a first turn: read the name-display example")
        table = practice.find(".//table")
        self.assertIsNotNone(table)
        self.assertEqual([cell.text for cell in table.findall("thead/tr/th")],
                         ["System", "Check Python", "Run the test"])
        self.assertIn("py -3 -m unittest -v", "".join(table.itertext()))
        self.assertIn("python3 -m unittest -v", "".join(table.itertext()))
        self.assertEqual(len(practice.findall(".//pre/code[@class='language-python']")), 2)
        self.assertTrue(any(a.get("href") == "https://code.visualstudio.com/docs/setup/copilot"
                            for a in practice.iter("a")))
        capture = source.with_name("copilot-session-controls.png")
        image = practice.find(".//img")
        expected_url = self.site.url("media/" + capture.relative_to(ROOT).as_posix())
        self.assertEqual(image.get("src"), expected_url)
        self.assertTrue(any(a.get("href") == expected_url for a in practice.iter("a")))
        published = self.site.out / unquote(urlsplit(expected_url).path.removeprefix(self.site.base + "/"))
        self.assertEqual(published.read_bytes(), capture.read_bytes())
        self.assertNotIn("| System |", rendered)
        self.assertNotIn("![Official VS Code", rendered)
        self.assertEqual(source.read_bytes(), before)

    def test_details_inside_fenced_html_examples_stay_literal(self):
        guide = self.site.guides[0]
        example = '<details>\n<summary>Literal</summary>\n![Example](missing-image.png)\n</details>\n'
        body = ("# Example\n\n```html\n" + example + "```\n\n"
                "<details>\n<summary>Practice</summary>\n\n"
                "[Read the docs](https://example.com/docs)\n\n"
                "~~~~html\n" + example + "~~~~\n\n</details>\n")
        with patch("book.read", return_value=body):
            rendered = self.site.render_guide(guide)
        root = ET.fromstring("<root>" + rendered + "</root>")
        self.assertEqual(len(list(root.iter("details"))), 1)
        self.assertEqual([node.text for node in root.iter("code")], [example, example])
        self.assertFalse(list(root.iter("img")))
        self.assertEqual(root.find("details/p/a").get("href"), "https://example.com/docs")

    def test_missing_artwork_blocks_publication(self):
        with patch("book.has_local_artwork", return_value=False):
            with self.assertRaisesRegex(ValueError, "lacks local artwork"):
                published_guides()


if __name__ == "__main__":
    unittest.main()
