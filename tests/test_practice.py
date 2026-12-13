"""Exercise the public CLI against disposable local repositories."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


CHECK = Path(__file__).resolve().parents[1] / "skills/vibecoding-for-beginner/scripts/check_practice.py"
ENV = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
ENV.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", PYTHONUTF8="1")


def git(root, *args):
    return subprocess.run(
        ["git", "-c", "maintenance.auto=false", "-c", "gc.auto=0", "-C", str(root), *args], env=ENV, capture_output=True, check=True
    ).stdout


def snapshot(root):
    return {
        p.relative_to(root): (p.read_bytes(), p.stat().st_mtime_ns)
        for p in root.rglob("*") if p.is_file()
    }


class PracticeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.template = Path(temp.name) / "template"
        cls.template.mkdir()
        git(cls.template, "init", "--template=")
        git(cls.template, "config", "user.name", "Practice")
        git(cls.template, "config", "user.email", "practice@example.invalid")
        git(cls.template, "config", "core.autocrlf", "false")
        for text in ["求助可以送出", "求助無法送出"]:
            (cls.template / "practice.txt").write_text(text + "\n", encoding="utf-8")
            git(cls.template, "add", "--", "practice.txt")
            git(cls.template, "commit", "-m", text)
        git(cls.template, "revert", "--no-edit", "HEAD")

    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = shutil.copytree(self.template, Path(temp.name) / "我的 練習")
        self.file = self.root / "practice.txt"

    def verify(self, expected=1, directory=None):
        before = snapshot(self.root)
        result = subprocess.run(
            [sys.executable, str(CHECK), str(directory or self.root)],
            env={**ENV, "GIT_DIR": str(self.template / ".git")},
            capture_output=True, encoding="utf-8",
        )
        self.assertEqual(result.returncode, expected, result.stderr)
        self.assertNotIn("PRIVATE", result.stdout + result.stderr)
        self.assertNotIn(str(self.root), result.stdout + result.stderr)
        self.assertEqual(before, snapshot(self.root))

    def test_exact_history_and_clean_files(self):
        self.verify(expected=0)

    def test_dirty_working_file_even_if_hidden_from_status(self):
        git(self.root, "update-index", "--assume-unchanged", "practice.txt")
        self.file.write_text("PRIVATE", encoding="utf-8")
        self.verify()

    def test_staged_change_even_when_working_copy_matches_head(self):
        original = self.file.read_bytes()
        self.file.write_text("PRIVATE", encoding="utf-8")
        git(self.root, "add", "--", "practice.txt")
        self.file.write_bytes(original)
        self.verify()

    def test_untracked_files(self):
        (self.root / "PRIVATE.txt").touch()
        self.verify()

    def test_wrong_root(self):
        self.verify(directory=self.root.parent)

    def test_practice_nested_in_another_project(self):
        git(self.root.parent, "init", "--template=")
        self.verify()

    def test_empty_git_marker_does_not_make_practice_nested(self):
        marker = self.root.parent / ".git"
        marker.mkdir()
        self.verify(expected=0)

    def test_extra_commit(self):
        git(self.root, "commit", "--allow-empty", "-m", "extra")
        self.verify()

    def test_failed_restore(self):
        self.file.write_text("PRIVATE", encoding="utf-8")
        git(self.root, "add", "--", "practice.txt")
        git(self.root, "commit", "--amend", "--no-edit")
        self.verify()

    def test_start_check_allows_empty_folder_without_writing(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp) / "empty"
            root.mkdir()
            result = subprocess.run([sys.executable, str(CHECK), str(root), "--before-start"],
                                    env=ENV, capture_output=True, encoding="utf-8", timeout=10)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("沒有改檔", result.stdout)
            self.assertEqual(list(root.iterdir()), [])

    def test_start_check_uses_standalone_git_version(self):
        # Emulate a Git executable that accepts the standalone version query
        # but rejects version checks mixed with worktree options. Exercise the
        # real CLI entry point and assert the exact Git invocation.
        probe = """
from pathlib import Path
import runpy
import subprocess
import sys
from unittest.mock import patch

script, folder = sys.argv[1:]
sys.path.insert(0, str(Path(script).parent))
sys.argv = [script, folder, '--before-start', '--lang', 'en']
calls = []

def checked_run(argv, **kwargs):
    calls.append(argv)
    if argv != ['git', '--version']:
        raise subprocess.CalledProcessError(129, argv)
    return subprocess.CompletedProcess(argv, 0, b'git version 2.43.0', b'')

with patch('subprocess.run', side_effect=checked_run):
    try:
        runpy.run_path(script, run_name='__main__')
    except SystemExit:
        assert calls == [['git', '--version']], calls
        raise
"""
        with TemporaryDirectory() as tmp:
            folder = Path(tmp) / "空 練習"
            folder.mkdir()
            result = subprocess.run([sys.executable, "-B", "-c", probe, str(CHECK), str(folder)],
                                    env=ENV, capture_output=True, encoding="utf-8", timeout=10)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Git is available", result.stdout)
            self.assertEqual(list(folder.iterdir()), [])

    def test_start_check_rejects_empty_subfolder_of_real_project(self):
        target = self.root / "empty"
        target.mkdir()
        result = subprocess.run([sys.executable, str(CHECK), target.name, "--before-start"],
                                cwd=self.root, env=ENV, capture_output=True, encoding="utf-8", timeout=10)
        self.assertEqual(result.returncode, 1)
        self.assertIn("還在真專案裡", result.stderr)
        self.assertEqual(list(target.iterdir()), [])

    @unittest.skipIf(os.name == "nt", "local symbolic links may require Windows privileges")
    def test_start_check_uses_the_real_location_after_an_alias(self):
        target = self.root / "empty"
        target.mkdir()
        with TemporaryDirectory() as tmp:
            alias = Path(tmp) / "other-name"
            alias.symlink_to(target, target_is_directory=True)
            result = subprocess.run([sys.executable, str(CHECK), str(alias), "--before-start"],
                                    env=ENV, capture_output=True, encoding="utf-8", timeout=10)
            self.assertEqual(result.returncode, 1)
            self.assertIn("還在真專案裡", result.stderr)
            self.assertEqual(list(target.iterdir()), [])

    def test_start_check_preserves_existing_notes(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            file = root / "notes.txt"
            file.write_text("keep this", encoding="utf-8")
            result = subprocess.run([sys.executable, str(CHECK), str(root), "--before-start"],
                                    env=ENV, capture_output=True, encoding="utf-8", timeout=10)
            self.assertEqual(result.returncode, 1)
            self.assertIn("什麼都不要刪", result.stderr)
            self.assertEqual(file.read_text(encoding="utf-8"), "keep this")

    def test_directory_is_required(self):
        for args in ([], [""], ["   "]):
            with self.subTest(args=args):
                result = subprocess.run(
                    [sys.executable, str(CHECK), *args], env=ENV, cwd=self.root, capture_output=True
                )
                self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
