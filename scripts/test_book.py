"""Guide folder checks preserve reader captures while separating rebuild inputs."""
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


if __name__ == "__main__":
    unittest.main()
