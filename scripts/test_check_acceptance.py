"""Acceptance must follow current content and the latest review, not a status label."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location("acceptance", Path(__file__).with_name("check_acceptance.py"))
acceptance = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(acceptance)


class AcceptanceTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.guide = "book/01-worker/01-models/01-example/README.md"
        self.folder = str(Path(self.guide).parent)
        self.art = self.folder + "/guide.png"
        self.patch = patch.object(acceptance, "ROOT", self.root)
        self.patch.start()
        self.addCleanup(self.patch.stop)
        self.git("init", "-q")
        self.write(self.guide, "# Example\n\n**Guide ID:** 01.01\n\n**Status:** Draft outline\n\n![Guide](guide.png)\n")
        self.write(self.art, b"original image\0")
        self.write(self.folder + "/research.md", "Evidence A\n")
        self.write(self.folder + "/source/brief.md", "Brief A\n")
        for name in acceptance.ORACLES:
            self.write(name, b"oracle\0")
        self.base = self.commit("outline")
        self.set_status("Illustrated draft")
        self.candidate = self.commit("illustrated candidate")
        self.set_status("Reviewed")
        self.head = self.commit("status only")
        self.receipt = {
            "schema": 1, "guide": self.guide, "candidate": self.candidate,
            "oracles": self.base, "artwork": self.art,
            "artwork_blob": self.git("rev-parse", f"{self.head}:{self.art}").strip(),
            "producer": "/controller/producer", "reviewer": "/controller/reviewer",
            "disposition": "ACCEPT", "unresolved_findings": [],
            "first_look": "The picture contrasts a claim with its source record.",
            "evidence": "Actual image, originals and sources opened; no material findings."
        }

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args], stderr=subprocess.DEVNULL).decode()

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text if isinstance(text, bytes) else text.encode())

    def commit(self, message):
        self.git("add", ".")
        self.git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", message)
        return self.git("rev-parse", "HEAD").strip()

    def set_status(self, value):
        path = self.root / self.guide
        body = acceptance.STATUS.sub(("**Status:** " + value).encode(), path.read_bytes())
        path.write_bytes(body)

    def errors(self, records=None, head=None, base=None):
        return acceptance.verify(base or self.base, head or self.head,
                                 [self.receipt] if records is None else records)[1]

    def test_status_only_promotion_accepts_exact_content(self):
        self.assertEqual([], self.errors())

    def test_changed_reviewed_crlf_guide_cannot_skip_receipt(self):
        path = self.root / self.guide
        path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
        current = self.commit("Reviewed guide with CRLF")
        self.assertEqual([self.guide], acceptance.required_guides(self.base, current))
        self.assertIn("missing acceptance", self.errors([], head=current)[0])
        self.assertIn("stale", self.errors(head=current)[0])

    def test_status_only_promotion_preserves_crlf_acceptance(self):
        path = self.root / self.guide
        body = path.read_bytes().replace(b"\n", b"\r\n")
        path.write_bytes(body.replace(b"**Status:** Reviewed", b"**Status:** Illustrated draft"))
        candidate = self.commit("CRLF illustrated candidate")
        path.write_bytes(path.read_bytes().replace(b"**Status:** Illustrated draft", b"**Status:** Reviewed"))
        current = self.commit("CRLF status only")
        self.assertEqual([], self.errors([dict(self.receipt, candidate=candidate)], head=current))

    def test_moving_source_to_draft_guide_requires_original_acceptance(self):
        other = "book/01-worker/01-models/02-draft"
        self.write(other + "/README.md", "# Draft\n\n**Status:** Draft outline\n")
        self.git("mv", self.folder + "/source/brief.md", other + "/brief.md")
        current = self.commit("move source from Reviewed guide")
        self.assertEqual([self.guide], acceptance.required_guides(self.head, current))
        self.assertIn("missing acceptance", self.errors([], head=current, base=self.head)[0])
        self.assertIn("stale", self.errors(head=current, base=self.head)[0])

    def test_missing_receipt_cannot_promote_reviewed(self):
        self.assertIn("missing acceptance", self.errors([])[0])

    def test_stale_copy_research_artwork_and_sources_fail(self):
        for name in (self.guide, self.folder + "/research.md", self.art, self.folder + "/source/brief.md"):
            with self.subTest(name=name):
                self.git("reset", "--hard", self.head)
                path = self.root / name
                path.write_bytes(path.read_bytes() + b"changed\n")
                changed = self.commit("material change")
                self.assertIn("stale", self.errors(head=changed)[0])

    def test_new_and_deleted_files_invalidate_acceptance(self):
        self.write(self.folder + "/source/new.md", "new")
        changed = self.commit("new input")
        self.assertIn("stale", self.errors(head=changed)[0])
        self.git("reset", "--hard", self.head)
        (self.root / self.folder / "source/brief.md").unlink()
        changed = self.commit("deleted input")
        self.assertIn("stale", self.errors(head=changed)[0])

    def test_latest_revise_or_blocked_supersedes_accept(self):
        for disposition in ("REVISE", "BLOCKED"):
            later = dict(self.receipt, disposition=disposition)
            self.assertIn("latest review", self.errors([self.receipt, later])[0])
            self.assertEqual([], self.errors([later, self.receipt]))

    def test_same_author_missing_first_look_open_findings_and_bad_schema_fail(self):
        cases = ({"reviewer": self.receipt["producer"]}, {"first_look": " "},
                 {"evidence": ""}, {"unresolved_findings": ["Fix labels"]},
                 {"candidate": self.candidate[:8]},
                 {"artwork_blob": "0" * 40}, {"artwork": "../outside.png"})
        for change in cases:
            with self.subTest(change=change):
                self.assertTrue(self.errors([dict(self.receipt, **change)]))

    def test_other_guide_cannot_supply_acceptance(self):
        self.assertIn("missing acceptance", self.errors([dict(self.receipt, guide="book/elsewhere/README.md")])[0])

    def test_malformed_later_receipt_cannot_leave_acceptance_green(self):
        for guide in (None, "", "../README.md", "/book/README.md", "book//README.md", [], "book/guide.md"):
            with self.subTest(guide=guide):
                later = dict(self.receipt, guide=guide, disposition="REVISE")
                if guide is None:
                    del later["guide"]
                with self.assertRaises(ValueError):
                    self.errors([self.receipt, later])
        for schema in (None, 2, True):
            with self.subTest(schema=schema):
                with self.assertRaisesRegex(ValueError, "schema"):
                    self.errors([self.receipt, dict(self.receipt, schema=schema, guide="book/elsewhere/README.md")])

    def test_advancing_main_does_not_make_docs_only_pr_require_acceptance(self):
        self.write("docs/only.md", "Documentation branch\n")
        docs_head = self.commit("docs-only PR")
        self.git("reset", "--hard", self.head)
        path = self.root / self.guide
        path.write_bytes(path.read_bytes() + b"Updated on main only\n")
        main = self.commit("main updates Reviewed guide")
        self.assertEqual(([], []), acceptance.verify(main, docs_head, []))
        self.assertEqual([], acceptance.verify(main, self.head, [self.receipt])[1])

    def test_unlinked_artwork_fails_even_when_current_snapshot_accepted(self):
        path = self.root / self.guide
        path.write_text(path.read_text().replace("![Guide](guide.png)", "Artwork guide.png"))
        current = self.commit("remove embed")
        record = dict(self.receipt, candidate=current)
        self.assertIn("not embedded", self.errors([record], head=current)[0])

    def test_nonrendered_artwork_reference_cannot_supply_inline_embed(self):
        image = "![Guide](guide.png)"
        for hidden in (f"```markdown\n{image}\n```", f"<!-- {image} -->", f"`{image}`", "\\" + image):
            with self.subTest(hidden=hidden):
                self.git("reset", "--hard", self.head)
                path = self.root / self.guide
                path.write_text(path.read_text().replace(image, hidden))
                current = self.commit("non-rendered image reference")
                self.assertIn("not embedded", self.errors([dict(self.receipt, candidate=current)], head=current)[0])

    def test_tooling_can_check_separate_older_checkout(self):
        receipts = self.root / "receipts.json"
        receipts.write_text(json.dumps([self.receipt]))
        result = subprocess.run([sys.executable, str(Path(SPEC.origin).resolve()), "--repo", str(self.root),
                                 "--base", self.base, "--head", self.head, "--receipts", str(receipts)],
                                capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn("1 changed Reviewed guide", result.stdout)
        path = self.root / self.guide
        path.write_bytes(path.read_bytes() + b"Unreviewed edit\n")
        changed = self.commit("stale content in separate checkout")
        result = subprocess.run([sys.executable, str(Path(SPEC.origin).resolve()), "--repo", str(self.root),
                                 "--base", self.base, "--head", changed, "--receipts", str(receipts)],
                                capture_output=True, text=True)
        self.assertEqual(1, result.returncode)
        self.assertIn("acceptance is stale", result.stderr)

    def test_docs_only_and_draft_changes_need_no_receipt(self):
        self.write("docs/editorial.md", "Changed standard")
        doc_head = self.commit("docs only")
        self.assertEqual([], acceptance.required_guides(self.head, doc_head))
        self.set_status("Illustrated draft")
        draft_head = self.commit("return to draft")
        self.assertEqual([], acceptance.required_guides(self.base, draft_head))

    def test_same_content_nonancestor_candidate_is_supported(self):
        # Publication APIs may create another commit for the same reviewed tree.
        tree = self.git("rev-parse", f"{self.candidate}^{{tree}}").strip()
        alternate = self.git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                             "commit-tree", tree, "-p", self.base, "-m", "alternate metadata").strip()
        self.assertEqual([], self.errors([dict(self.receipt, candidate=alternate)]))

    def test_untrusted_comment_cannot_accept(self):
        block = "```guide-acceptance\n" + json.dumps(self.receipt) + "\n```"
        pr = {"head": {"sha": self.head}, "body": block}
        comment = {"id": 1, "updated_at": "2026-12-08T03:00:00Z", "body": block, "author_association": "NONE"}
        with patch.object(acceptance, "api_json", side_effect=[pr, [comment]]):
            self.assertIn("missing acceptance", self.errors(acceptance.github_receipts(176, self.head))[0])

    def test_outline_candidate_and_duplicate_status_fail(self):
        self.assertIn("candidate must be", self.errors([dict(self.receipt, candidate=self.base)])[0])
        path = self.root / self.guide
        path.write_bytes(path.read_bytes() + b"\n**Status:** Illustrated draft\n")
        duplicate = self.commit("duplicate status")
        with self.assertRaisesRegex(ValueError, "exactly one"):
            acceptance.snapshot(duplicate, self.guide)

    def test_missing_oracles_fail(self):
        self.write("design/references/workshop-and-factory.webp", b"different")
        changed = self.commit("new reference")
        self.git("rm", "design/references/workshop-and-factory.webp")
        missing = self.commit("missing reference")
        self.assertTrue(self.errors([dict(self.receipt, oracles=missing)], head=self.head))

    def test_extract_json_and_fail_closed_for_malformed_block(self):
        block = "```guide-acceptance\n" + json.dumps(self.receipt) + "\n```\n"
        self.assertEqual([self.receipt], acceptance.extract_receipts(["ordinary prose", block]))
        with self.assertRaises(ValueError):
            acceptance.extract_receipts(["```guide-acceptance\nnot JSON\n```"])

    def test_unterminated_later_rejection_cannot_leave_acceptance_green(self):
        accept = "```guide-acceptance\n" + json.dumps(self.receipt) + "\n```"
        rejection = "```guide-acceptance\n" + json.dumps(dict(self.receipt, disposition="REVISE"))
        for comments in ([accept, rejection], [accept + "\n" + rejection]):
            with self.subTest(comments=comments):
                with self.assertRaisesRegex(ValueError, "unterminated"):
                    acceptance.extract_receipts(comments)

    def test_later_rejection_with_crlf_or_cr_newlines_supersedes_acceptance(self):
        accept = "```guide-acceptance\n" + json.dumps(self.receipt) + "\n```"
        for ending in ("\r\n", "\r"):
            for disposition in ("REVISE", "BLOCKED"):
                with self.subTest(ending=ending, disposition=disposition):
                    rejection = ending.join(("```guide-acceptance",
                                             json.dumps(dict(self.receipt, disposition=disposition)), "```"))
                    records = acceptance.extract_receipts([accept, rejection])
                    self.assertEqual(2, len(records))
                    self.assertIn("latest review", self.errors(records)[0])

    def test_later_rejection_with_markdown_fence_variants_supersedes_acceptance(self):
        accept = "```guide-acceptance\n" + json.dumps(self.receipt) + "\n```"
        for indent, fence in (("   ", "```"), ("", "````"), (" ", "~~~~")):
            with self.subTest(indent=indent, fence=fence):
                rejection = indent + fence + " guide-acceptance\n" + json.dumps(dict(self.receipt, disposition="REVISE")) + "\n" + indent + fence
                records = acceptance.extract_receipts([accept, rejection])
                self.assertEqual(2, len(records))
                self.assertIn("latest review", self.errors(records)[0])
        ordinary_code = "````markdown\n```guide-acceptance\nnot JSON\n```\n````"
        self.assertEqual([], acceptance.extract_receipts(["ordinary prose", ordinary_code]))

    def test_api_pagination_and_later_edited_rejection(self):
        accept = "```guide-acceptance\n" + json.dumps(self.receipt) + "\n```"
        revise = "```guide-acceptance\n" + json.dumps(dict(self.receipt, disposition="REVISE")) + "\n```"
        first = {"id": 2, "updated_at": "2026-12-08T02:00:00Z", "body": accept, "author_association": "OWNER"}
        edited = {"id": 1, "updated_at": "2026-12-08T03:00:00Z", "body": revise, "author_association": "OWNER"}
        pr = {"head": {"sha": self.head}, "updated_at": "2026-12-08T01:00:00Z", "body": ""}
        with patch.object(acceptance, "api_json", side_effect=[pr, [first] * 99 + [edited], []]) as api:
            records = acceptance.github_receipts(176, self.head)
            self.assertEqual(3, api.call_count)
            self.assertIn("latest review", self.errors(records)[0])
        with patch.object(acceptance, "api_json", return_value=dict(pr, head={"sha": self.base})):
            with self.assertRaisesRegex(ValueError, "head moved"):
                acceptance.github_receipts(176, self.head)


if __name__ == "__main__":
    unittest.main()
