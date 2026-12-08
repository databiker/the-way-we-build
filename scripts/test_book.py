"""Guide folder checks and canonical parent-work-order scope selection."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import book


class GuideArtworkTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name) / "guide"
        self.folder.mkdir()
        self.guide = self.folder / "README.md"
        self.guide.write_text("# Example")
        (self.folder / "research.md").write_text("Evidence")
        self.patch = patch.object(book, "ROOT", Path(self.tmp.name))
        self.patch.start()
        self.addCleanup(self.patch.stop)

    def image(self, name):
        path = self.folder / name
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(b"original image bytes")
        return path

    def test_embedded_publication_and_linked_supporting_captures_are_allowed(self):
        for name in ["finished.png", "06.30-fabric-copy-details.png", "06.30-fabric-run-history.png"]:
            self.image(name)
        body = ("![Explanation](finished.png)\n"
                "[Copy details](06.30-fabric-copy-details.png)\n"
                "[Run history](06.30-fabric-run-history.png)")
        self.assertEqual([], book.guide_artwork_errors(self.guide, body, "Reviewed"))
        self.assertTrue(book.has_local_artwork(self.guide, body))

    def test_linked_supporting_capture_accepts_optional_markdown_titles(self):
        self.image("finished.png")
        self.image("capture.png")
        for title in ['"Run details"', "'Run details'", '(Run details)']:
            with self.subTest(title=title):
                link = f"[Capture](capture.png {title})"
                body = "![Explanation](finished.png)\n" + link
                self.assertEqual([], book.guide_artwork_errors(self.guide, body, "Reviewed"))
                self.assertEqual("capture.png", book.LINK.search(link)[1])

    def test_linked_capture_does_not_replace_inline_finished_artwork(self):
        self.image("capture.png")
        errors = book.guide_artwork_errors(self.guide, "[Capture](capture.png)", "Illustrated draft")
        self.assertEqual(1, len(errors))
        self.assertIn("must embed its finished image", errors[0])

    def test_build_sources_cannot_be_the_embedded_publication(self):
        self.image("source/component.png")
        errors = book.guide_artwork_errors(self.guide, "![Component](source/component.png)", "Reviewed")
        self.assertTrue(any("beside README.md" in error for error in errors))
        self.assertTrue(any("must embed its finished image" in error for error in errors))

    def test_unused_build_files_must_move_into_source(self):
        self.image("finished.svg")
        for name in ["composition.json", "diagram.svg", "component.png"]:
            (self.folder / name).write_text("build input")
        body = "![Standalone publication](finished.svg)"
        errors = book.guide_artwork_errors(self.guide, body, "Illustrated draft")
        self.assertEqual(3, len(errors))
        for name in ["composition.json", "diagram.svg", "component.png"]:
            (self.folder / "source").mkdir(exist_ok=True)
            (self.folder / name).rename(self.folder / "source" / name)
        self.assertEqual([], book.guide_artwork_errors(self.guide, body, "Illustrated draft"))

    def test_outline_needs_no_source_or_artwork(self):
        self.assertEqual([], book.guide_artwork_errors(self.guide, "# Planned guide", "Draft outline"))


class ScopeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        root_patch = patch.object(book, "ROOT", self.root)
        root_patch.start()
        self.addCleanup(root_patch.stop)
        self.part = self.root / "book/01-worker/README.md"
        self.first = self.part.parent / "01-models/README.md"
        self.second = self.part.parent / "02-context/README.md"
        self.other = self.root / "book/02-work/README.md"
        self.other_topic = self.other.parent / "01-storage/README.md"
        self.a = self.make_guide(self.first, "01-first", "01.19", "Reviewed")
        self.b = self.make_guide(self.second, "01-context", "01.20", "Draft manuscript")
        self.c = self.make_guide(self.second, "02-more", "01.04", "Draft outline")
        self.d = self.make_guide(self.other_topic, "01-storage", "02.01", "Reviewed")
        self.parts = [
            (self.part, [(self.first, [self.a]), (self.second, [self.b, self.c])]),
            (self.other, [(self.other_topic, [self.d])]),
        ]

    def make_guide(self, topic, folder, gid, status):
        path = topic.parent / folder / "README.md"
        path.parent.mkdir(parents=True)
        path.write_text(f"# {folder}\n\n**Guide ID:** {gid}\n\n**Status:** {status}\n",
                        encoding="utf-8")
        return path

    def scope(self, index):
        return book.scope_rows(self.parts, index.relative_to(self.root).as_posix())

    def test_topic_preserves_index_order_and_status(self):
        rows = self.scope(self.second)
        self.assertEqual(["01.20", "01.04"], [row["guide_id"] for row in rows])
        self.assertEqual(["Draft manuscript", "Draft outline"], [row["status"] for row in rows])
        self.assertEqual(self.b.relative_to(self.root).as_posix(), rows[0]["path"])

    def test_part_flattens_topics_in_order_including_reviewed(self):
        rows = self.scope(self.part)
        self.assertEqual(["01.19", "01.20", "01.04"], [row["guide_id"] for row in rows])
        self.assertEqual("Reviewed", rows[0]["status"])

    def test_unknown_guide_or_noncanonical_scope_is_rejected(self):
        for scope in ("", "README.md", "../README.md",
                      self.second.parent.relative_to(self.root).as_posix(),
                      self.b.relative_to(self.root).as_posix(), str(self.second)):
            with self.subTest(scope=scope), self.assertRaises(ValueError):
                book.scope_rows(self.parts, scope)

    def test_invalid_status_fails_closed(self):
        self.b.write_text(self.b.read_text().replace("Draft manuscript", "Ready"))
        with self.assertRaises(ValueError):
            self.scope(self.second)

    def test_duplicate_ids_fail_closed(self):
        self.c.write_text(self.c.read_text().replace("01.04", "01.20"))
        with self.assertRaises(ValueError):
            self.scope(self.second)


if __name__ == "__main__":
    unittest.main()
