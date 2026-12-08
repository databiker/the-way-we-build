"""Publication checks: scope, canonical content, Pages URLs and unchanged image bytes."""
import hashlib
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from unittest.mock import patch
from urllib.parse import unquote, urlsplit

import book
from build_site import ROOT, Guide, Site, published_guides


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.refs, self.ids, self.images = [], [], []
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag == "img":
            self.images.append(attrs)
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
        # Exercise table rendering even while this source awaits renewed acceptance.
        token_source = ROOT / "book/01-the-worker/01-models-and-reasoning/04-what-is-a-token/README.md"
        token = self.site.render_guide(Guide(token_source, "01.14", "What is a token?", "The Worker", "Models and reasoning"))
        self.assertIn("<table>", token)
        self.assertIn("table-scroll", token)
        self.assertIn("Up to 700 tokens", token)
        monitor = (self.site.out / "guides/06.30/index.html").read_text()
        self.assertIn("(draft on GitHub)", monitor)

    def test_root_hosting_and_invalid_base_path(self):
        self.assertEqual(Site(Path(self.tmp.name) / "root", "").url("guides/01.12/"), "/guides/01.12/")
        with self.assertRaises(ValueError):
            Site(Path(self.tmp.name) / "bad", "https://example.com")

    def test_missing_artwork_blocks_publication(self):
        with patch("book.has_local_artwork", return_value=False):
            with self.assertRaisesRegex(ValueError, "lacks local artwork"):
                published_guides()


if __name__ == "__main__":
    unittest.main()
