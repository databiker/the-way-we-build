"""Exercise the review packet CLI against a small, isolated Git repository."""

import base64
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


class ReviewPacketTest(unittest.TestCase):
    def test_colliding_basenames_preserve_every_original_and_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = root / "repo"
            repo.mkdir()
            script = repo / "scripts/visual_review.py"
            script.parent.mkdir()
            shutil.copyfile(Path(__file__).with_name("visual_review.py"), script)
            # Distinct binary transport fixtures; the helper does not decode images.
            originals = {
                "topic/parquet-slide.png": b"candidate\x00\xff",
                "design/references/parquet-slide.png": b"oracle\x00\xfe",
                "design/references/reasoning-effort-slide.webp": b"master\x00\xfd",
                "design/references/data-lake-slide.webp": b"scenic\x00\xfc",
            }
            for name, raw in originals.items():
                path = repo / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(raw)
            (repo / "topic/guide.md").write_text("# Guide\n")

            def git(*args):
                return subprocess.check_output(["git", "-C", str(repo), *args])

            git("init", "-q")
            git("add", ".")
            git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                "commit", "-qm", "fixture")
            commit = git("rev-parse", "HEAD").decode().strip()
            board = root / "review.html"
            command = ["python3", str(script), "--candidate", commit,
                       "--oracles", commit, "--asset", "topic/parquet-slide.png",
                       "--out", str(board)]
            # Preserve the original board-only interface.
            subprocess.run(command, check=True, capture_output=True)
            self.assertFalse(board.with_suffix(".md").exists())
            subprocess.run(command + ["--handoff", "--guide", "topic/guide.md",
                           "--work-order", "https://example.invalid/issue/1"],
                           check=True, capture_output=True)
            request = board.with_suffix(".md").read_text()
            links = re.findall(r"\]\((review-images/[^)]+)\)", request)
            self.assertEqual(4, len(links))
            self.assertEqual(4, len(set(links)))
            self.assertEqual(4, len(list((root / "review-images").iterdir())))
            for name, raw in originals.items():
                blob = git("rev-parse", f"{commit}:{name}").decode().strip()
                row = next(line for line in request.splitlines()
                           if f"`{name}`" in line)
                relative = re.search(r"\]\((review-images/[^)]+)\)", row).group(1)
                self.assertIn(f"`{blob}`", row)
                self.assertEqual(raw, (root / relative).read_bytes())
                self.assertIn(base64.b64encode(raw).decode(), board.read_text())


if __name__ == "__main__":
    unittest.main()
