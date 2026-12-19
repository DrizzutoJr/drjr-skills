"""Exercise the installed CLI against divergent branches in disposable repositories."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/renumber-decisions.py"
STORE = Path("docs/decisions")


class NumberingTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "-b", "release")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.com")
        self.git("config", "commit.gpgsign", "false")
        self.commit({STORE / "0005-original.md": "Original\n", "README.md": "Project\n"})
        self.git("branch", "feature")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True)

    def commit(self, files):
        for name, content in files.items():
            path = self.root / name
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text(content)
        self.git("add", ".")
        self.git("commit", "-m", "fixture")

    def check(self, *args, expected=0):
        result = subprocess.run([sys.executable, "-I", SCRIPT, "--base", "release", *args],
                                cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def test_check_then_renumber_and_recheck(self):
        self.commit({STORE / "0006-on-base.md": "Published\n"})
        self.git("switch", "feature")
        self.commit({
            STORE / "0006-first.md": "Date: 2025-02-03\n",
            STORE / "0007-second.md": "Supersedes: 0006-first.md\n",
            "README.md": "Project\n[second](docs/decisions/0007-second.md#why)\n",
            "docs/links.md": "[first](decisions/0006-first.md)\n0006, 0006-first.md.bak\n",
        })
        self.assertIn("0008-second.md", self.check(expected=1))
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.check("--fix")
        self.assertEqual(self.git("show", ":docs/decisions/0007-first.md"), "Date: 2025-02-03\n")
        self.assertEqual(self.git("show", ":docs/decisions/0008-second.md"), "Supersedes: 0007-first.md\n")
        self.assertIn("docs/decisions/0008-second.md#why", self.git("show", ":README.md"))
        self.assertEqual(self.git("show", ":docs/links.md"),
                         "[first](decisions/0007-first.md)\n0006, 0006-first.md.bak\n")
        self.git("commit", "-m", "renumber")
        self.check("--fix")
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_already_updated_branch_preserves_base_and_gaps(self):
        self.commit({STORE / "0006-base.md": "Base\n", STORE / "0012-later.md": "Later\n"})
        self.git("switch", "feature")
        self.commit({STORE / "0006-new.md": "New\n", STORE / "0020-final.md": "Final\n"})
        self.git("merge", "--no-edit", "release")
        self.check("--fix")
        self.assertEqual(self.git("show", ":docs/decisions/0013-new.md"), "New\n")
        self.assertEqual(self.git("show", ":docs/decisions/0006-base.md"), "Base\n")
        self.assertEqual(self.git("show", ":docs/decisions/0020-final.md"), "Final\n")

    def test_duplicate_below_highest_published_number_skips_gaps(self):
        self.commit({STORE / "0012-latest.md": "Published"})
        self.git("switch", "feature")
        self.commit({STORE / "0006-a.md": "A", STORE / "0006-b.md": "B", STORE / "0007-c.md": "C"})
        self.assertIn("0006-b.md -> docs/decisions/0013-b.md", self.check(expected=1))
        self.check("--fix")
        self.assertEqual(self.git("show", ":docs/decisions/0006-a.md"), "A")
        self.assertEqual(self.git("show", ":docs/decisions/0013-b.md"), "B")
        self.assertEqual(self.git("show", ":docs/decisions/0014-c.md"), "C")

    def test_custom_path_and_duplicate_within_pr(self):
        self.git("switch", "feature")
        self.commit({"team notes/9999-b.md": "B", "team notes/9999-a.md": "A"})
        self.check("--fix")
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.check("--directory", "team notes", "--fix")
        self.assertEqual(self.git("show", ":team notes/10000-b.md"), "B")

    def test_chained_moves_with_the_same_slug(self):
        self.commit({STORE / "0006-base.md": "Base"})
        self.git("switch", "feature")
        self.commit({STORE / "0006-policy.md": "First", STORE / "0007-policy.md": "Second",
                     "README.md": "See 0006-policy.md and 0007-policy.md."})
        self.check("--fix")
        self.assertEqual(self.git("show", ":docs/decisions/0007-policy.md"), "First")
        self.assertEqual(self.git("show", ":docs/decisions/0008-policy.md"), "Second")
        self.assertEqual(self.git("show", ":README.md"), "See 0007-policy.md and 0008-policy.md.")

    def test_identical_path_requires_manual_resolution(self):
        self.commit({STORE / "0006-same.md": "Base"})
        self.git("switch", "feature")
        self.commit({STORE / "0006-same.md": "Different"})
        self.assertIn("Both branches added", self.check("--fix", expected=1))
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_relative_links_only_follow_the_renamed_record(self):
        siblings = "[sibling](0006-new.md#why)\n[ref]: <0006-new.md>\n[local](./0006-new.md)\n"
        self.commit({"other/0006-new.md": "Unrelated sibling", "other/index.md": siblings})
        self.git("branch", "-f", "feature")
        self.commit({STORE / "0006-on-base.md": "Published"})
        self.git("switch", "feature")
        self.commit({
            STORE / "0006-new.md": "Decision",
            STORE / "index.md": "[decision](0006-new.md#why)",
            "other/index.md": siblings + "[decision](../docs/decisions/0006-new.md#why)\n",
        })
        self.check("--fix")
        self.assertEqual(self.git("show", ":docs/decisions/index.md"), "[decision](0007-new.md#why)")
        self.assertEqual(self.git("show", ":other/index.md"),
                         siblings + "[decision](../docs/decisions/0007-new.md#why)\n")

    def test_ambiguous_reference_blocks_before_edits(self):
        self.commit({STORE / "0006-on-base.md": "Published"})
        self.git("switch", "feature")
        self.commit({STORE / "0006-new.md": "New", "README.md": "[other](other/0006-new.md)"})
        self.assertIn("Ambiguous", self.check("--fix", expected=1))
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_dirty_worktree_and_occupied_destination(self):
        self.commit({STORE / "0006-on-base.md": "Published"})
        self.git("switch", "feature")
        self.commit({STORE / "0006-new.md": "New"})
        (self.root / "README.md").write_text("local changes")
        self.assertIn("stash", self.check("--fix", expected=1))
        self.git("restore", "README.md")
        destination = self.root / STORE / "0007-new.md"
        destination.write_text("untracked")
        self.assertIn("Cannot safely move", self.check("--fix", expected=1))
        self.assertEqual(destination.read_text(), "untracked")

    def test_does_not_rewrite_modified_published_decisions(self):
        self.commit({STORE / "0006-on-base.md": "Published"})
        self.git("switch", "feature")
        self.commit({STORE / "0005-original.md": "Edited", STORE / "0006-new.md": "New"})
        self.assertIn("published decisions", self.check("--fix", expected=1))
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_rejects_external_directory(self):
        self.assertIn("repository-relative", self.check("--directory", "../elsewhere", expected=2))


if __name__ == "__main__":
    unittest.main()
