import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class Handoff(unittest.TestCase):
    def test_contract(self):
        with tempfile.TemporaryDirectory() as tmp:
            notes = Path(tmp) / "research.md"
            notes.write_text("Full evidence\nincluding limits.\n", encoding="utf-8")
            cmd = [sys.executable, "scripts/illustration_packet.py", "Original request",
                   str(notes), "design/characters/robot.png"]
            packet = json.loads(subprocess.check_output(cmd))
            self.assertEqual(packet["prompt"], "Original request\n\n<research>\nFull evidence\nincluding limits.\n\n</research>")
            self.assertEqual(list(packet["images"]), ["design/references/anatomy-of-an-agent.webp",
                             "design/references/anatomy-of-an-agent-harness.png", cmd[-1]])
            capture = Path(tmp) / "actual.json"
            def check(value):
                capture.write_text(json.dumps(value), encoding="utf-8")
                return subprocess.run(cmd + ["--check", str(capture)], capture_output=True).returncode
            self.assertEqual(check(packet), 0)
            for prompt in (packet["prompt"] + " Draw three boxes.", "Original request"):
                self.assertNotEqual(check(dict(packet, prompt=prompt)), 0)
            self.assertNotEqual(check(dict(packet, images=dict(list(packet["images"].items())[1:]))), 0)
            for extra in ([cmd[-1]], ["--limit", "2"], ["design/references/sheet.png"]):
                self.assertNotEqual(subprocess.run(cmd + extra, capture_output=True).returncode, 0)


if __name__ == "__main__":
    unittest.main()
