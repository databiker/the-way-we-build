"""Offline integration tests with temporary, synthetic guide fixtures."""
import json
import os
from pathlib import Path
import struct
import subprocess
import tempfile
import unittest
import zlib

from guide_hooks import check, changed, DEFAULTS, SHEET
from illustration_packet import build, IDENTITY, IDENTITY_SHA, blob


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(value, dict):
        value = json.dumps(value)
    path.write_bytes(value if isinstance(value, bytes) else value.encode())


def git(*args):
    subprocess.run(["git", *args], check=True, capture_output=True)


class Hooks(unittest.TestCase):
    def setUp(self):
        identity = Path(IDENTITY).read_bytes()
        self.assertEqual(blob(identity), IDENTITY_SHA)
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(temp.name)
        write(IDENTITY, identity)
        git("init", "-q")
        git("-c", "user.name=Fixture", "-c", "user.email=test@example.org",
            "commit", "--allow-empty", "-m", "Empty base")
        self.folder = Path("guides/case")
        self.src = self.folder / "source"
        self.image = self.folder / "case.png"
        self.asset = "design/backgrounds/sky.png"
        for path in [*DEFAULTS, self.asset, SHEET]:
            write(path, path)
        self.job = {"request": "Teach me", "research_question": "What changes?",
                    "source_check": "Compared the original specification"}
        write(self.src / "request.json", self.job)
        self.notes = "Findings and limits\nhttps://example.org/source"
        write(self.src / "research.md", self.notes)
        self.actual = build("Teach me", self.notes, [self.asset])
        write(self.src / "actual.json", self.actual)
        header = b"IHDR" + struct.pack(">IIBBBBB", 1122, 1402, 8, 2, 0, 0, 0)
        write(self.image, b"\x89PNG\r\n\x1a\n\0\0\0\r" + header + struct.pack(">I", zlib.crc32(header)))
        write(self.folder / "README.md", "![test](case.png) [research](source/research.md)")

    def run_stage(self, stage):
        return check(stage, self.folder)

    def review(self):
        self.reader = dict(export=self.run_stage("reader")["export"], unaided="recalled the mechanism",
                           probe="what changes?", application="chose another action",
                           inferred="assumed a provider", verdict="pass")
        write(self.src / "reader.json", self.reader)
        self.comparison = dict(packet=self.run_stage("compare"), mechanism="visible input",
                               second_look="matched details", readability="legible",
                               accuracy="matches source", verdict="pass",
                               comparisons={ref: dict(gain="clearer return", loss="less detail",
                                                      evidence="matched tags") for ref in DEFAULTS})
        write(self.src / "comparison.json", self.comparison)

    def test_free_choice_and_exact_prompt(self):
        self.run_stage("research")
        self.assertEqual(self.run_stage("illustrate")["prompt"], "Teach me\n\n<research>\n" + self.notes + "\n</research>")
        self.assertEqual(list(build("x", "y", [SHEET])["images"]), [IDENTITY, SHEET])
        for assets in [[], DEFAULTS, [self.asset] * 2, ["../x.png"], [self.asset] * 6]:
            with self.assertRaises(ValueError):
                build("x", "y", assets)
        write(self.src / "actual.json", dict(self.actual, prompt="Force a cutaway"))
        with self.assertRaises(ValueError):
            self.run_stage("illustrate")

    def test_identity_required_first(self):
        for order in [[self.asset], [self.asset, IDENTITY]]:
            wrong = {path: self.actual["images"][path] for path in order}
            write(self.src / "actual.json", dict(self.actual, images=wrong))
            with self.assertRaises(ValueError):
                self.run_stage("illustrate")
        write(IDENTITY, "changed")
        with self.assertRaises(ValueError):
            build("x", "y", [self.asset])

    def test_capacity(self):
        choices = [f"design/objects/item{i}.png" for i in range(5)]
        for path in choices:
            write(path, path)
        self.assertEqual(list(build("x", "y", choices[:4])["images"]), [IDENTITY, *choices[:4]])
        with self.assertRaises(ValueError):
            build("x", "y", choices)
        with self.assertRaises(ValueError):
            build("x", "y", [IDENTITY])

    def test_missing_and_changed(self):
        with self.assertRaises(FileNotFoundError):
            self.run_stage("compare")
        self.review()
        self.run_stage("pr")
        for path in [self.image, Path(DEFAULTS[0]), Path(self.asset), self.src/"research.md"]:
            original = path.read_bytes()
            write(path, original + b"changed")
            with self.assertRaises(ValueError):
                self.run_stage("pr")
            write(path, original)

    def test_hold_and_omission(self):
        self.review()
        for name, evidence in [("reader", self.reader), ("comparison", self.comparison)]:
            write(self.src / (name + ".json"), dict(evidence, verdict="hold"))
            with self.assertRaises(ValueError):
                self.run_stage("pr")
            write(self.src / (name + ".json"), evidence)
        self.comparison["comparisons"].pop(DEFAULTS[0])
        write(self.src / "comparison.json", self.comparison)
        with self.assertRaises(ValueError):
            self.run_stage("pr")

    def test_merge_catches_skipped_review(self):
        self.review()
        git("add", ".")
        changed("HEAD", "--cached")
        (self.src / "reader.json").unlink()
        git("add", "-u")
        with self.assertRaises(FileNotFoundError):
            changed("HEAD", "--cached")

    def test_candidate_cannot_review_itself(self):
        write(DEFAULTS[1], self.image.read_bytes())
        with self.assertRaises(ValueError):
            self.review()


if __name__ == "__main__":
    unittest.main()
