"""Run the notes helper only in disposable, isolated projects."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SKILL = Path(__file__).resolve().parents[1] / "skills" / "vibecoding-for-beginner"
CLI = SKILL / "scripts" / "init_project.py"
TEMPLATES = SKILL / "assets" / "templates"
NAMES = {"PROJECT.md", "ARCHITECTURE.md", "HANDOFF.md"}


def link_directory(link: Path, destination: Path) -> None:
    if os.name == "nt":
        # CPython can create a local junction without the symlink privilege.
        import _winapi

        _winapi.CreateJunction(str(destination), str(link))
    else:
        link.symlink_to(destination, target_is_directory=True)


class ProjectNotesTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.project = self.root / "練習 project"
        self.project.mkdir()

    def git(self, *args):
        env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        return subprocess.run(
            ["git", "-c", "maintenance.auto=false", "-c", "gc.auto=0", "-c", "user.name=Demo", "-c", "user.email=demo@example.invalid", *args],
            cwd=self.project, env=env, capture_output=True, timeout=15, check=True,
        ).stdout

    def invoke(self, *args, status=0):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(CLI), *args],
            cwd=self.root,
            capture_output=True,
            encoding="utf-8",
            timeout=15,
        )
        self.assertEqual(result.returncode, status, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout + result.stderr

    def test_new_project_preview_then_write(self):
        preview = self.invoke(self.project.name)
        self.assertEqual(list(self.project.iterdir()), [])
        self.invoke(self.project, "--write")
        self.assertEqual({p.name for p in self.project.iterdir()}, NAMES)
        for name in NAMES:
            self.assertIn(name, preview)
            self.assertEqual((self.project / name).read_bytes(), (TEMPLATES / name).read_bytes())

    def test_empty_git_marker_does_not_prevent_plain_folder_preview(self):
        marker = self.root / ".git"
        if not marker.exists():
            marker.mkdir()
        self.assertIn("預覽", self.invoke(self.project))
        self.assertEqual(list(self.project.iterdir()), [])

    def test_invalid_nonempty_git_metadata_is_not_treated_as_plain_folder(self):
        marker = self.project / ".git"
        marker.mkdir()
        (marker / "HEAD").touch()
        self.invoke(self.project, "--write", status=1)
        self.assertEqual({p.name for p in self.project.iterdir()}, {".git"})

    def test_takeover_keeps_existing_files_and_directories(self):
        note = self.project / "PROJECT.md"
        note.write_bytes(b"existing notes\xff")
        (self.project / "ARCHITECTURE.md").mkdir()
        report = self.invoke(self.project, "--write")
        self.assertEqual(report.count("保留"), 2)
        self.assertNotIn("existing notes", report)
        self.assertEqual(note.read_bytes(), b"existing notes\xff")
        self.assertTrue((self.project / "ARCHITECTURE.md").is_dir())
        self.assertTrue((self.project / "HANDOFF.md").is_file())

    @unittest.skipUnless(shutil.which("git"), "requires Git")
    def test_rescue_preserves_staged_unstaged_and_untracked_work(self):
        git = self.git
        git("init", "-q")
        note = self.project / "PROJECT.md"
        note.write_bytes(b"original")
        git("add", "--", note.name)
        git("commit", "-qm", "base")
        note.write_bytes(b"staged")
        git("add", "--", note.name)
        note.write_bytes(b"unstaged")
        scratch = self.project / "HANDOFF.md"
        scratch.write_bytes(b"untracked")
        index = self.project / ".git" / "index"
        before = (index.read_bytes(), git("rev-parse", "HEAD"))
        self.invoke(self.project)
        self.invoke(self.project, "--write")
        self.assertEqual((index.read_bytes(), git("rev-parse", "HEAD")), before)
        self.assertEqual(git("show", ":PROJECT.md"), b"staged")
        self.assertEqual(note.read_bytes(), b"unstaged")
        self.assertEqual(scratch.read_bytes(), b"untracked")
        self.assertTrue((self.project / "ARCHITECTURE.md").is_file())

    def test_deletions_are_preserved_in_a_subdirectory(self):
        git = self.git
        git("init", "-q")
        notes = self.project / "notes"
        notes.mkdir()
        self.invoke(notes, "--write")
        git("add", "--", "notes")
        git("commit", "-qm", "save project notes")
        (notes / "PROJECT.md").unlink()
        (notes / "HANDOFF.md").rename(notes / "NEXT.md")
        git("add", "--", "notes/HANDOFF.md", "notes/NEXT.md")
        before = git("status", "--porcelain")
        for args in ([], ["--write"]):
            self.assertEqual(self.invoke(notes, *args).count("Git 有紀錄"), 2)
            self.assertEqual(git("status", "--porcelain"), before)
            self.assertFalse((notes / "PROJECT.md").exists())
            self.assertFalse((notes / "HANDOFF.md").exists())

    def test_mixed_case_removals_are_kept_even_before_the_first_commit(self):
        git = self.git
        git("init", "-q")
        git("config", "core.ignorecase", "true")
        project = self.project / "Project.md"
        project.write_bytes(b"draft")
        git("add", "--", project.name)
        project.unlink()
        self.assertEqual(self.invoke(self.project).count("Git 有紀錄"), 1)
        git("commit", "-qm", "save note")
        git("add", "-u")
        note = self.project / "handoff.md"
        note.write_bytes(b"test")
        git("add", "--", note.name)
        note.unlink()
        before = git("status", "--porcelain")
        self.assertEqual(self.invoke(self.project, "--write").count("Git 有紀錄"), 2)
        self.assertFalse((self.project / "PROJECT.md").exists())
        self.assertFalse((self.project / "HANDOFF.md").exists())
        self.assertEqual(git("status", "--porcelain", "-uno"), before)

    def test_refuses_redirected_template_directory(self):
        copy = self.root / "copy"
        shutil.copytree(SKILL, copy, ignore=shutil.ignore_patterns("templates"))
        alternate = self.root / "alternate"
        shutil.copytree(TEMPLATES, alternate)
        link_directory(copy / "assets/templates", alternate)
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(copy / "scripts" / CLI.name), self.project, "--write"],
            cwd=self.root, capture_output=True, encoding="utf-8", timeout=15,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("重新解析點", result.stderr)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_case_variant_is_preserved_without_creating_duplicate(self):
        note = self.project / "project.md"
        note.write_text("original", encoding="utf-8")
        result = self.invoke(self.project, "--write")
        self.assertIn("大小寫相近", result)
        self.assertNotIn("PROJECT.md", {p.name for p in self.project.iterdir()})
        self.assertEqual(note.read_text(encoding="utf-8"), "original")

    def test_ignored_handoff_is_labeled_in_preview_and_write(self):
        self.git("init", "-q")
        rules = self.project / ".gitignore"
        rules.write_text("HANDOFF.md\n", encoding="utf-8")
        self.assertIn("Git 已忽略", self.invoke(self.project))
        self.assertFalse((self.project / "HANDOFF.md").exists())
        self.assertIn("Git 已忽略", self.invoke(self.project, "--write"))
        self.assertEqual(rules.read_text(encoding="utf-8"), "HANDOFF.md\n")

    def test_nested_notes_path_reports_repo_root_without_writing_there(self):
        self.git("init", "-q")
        notes = self.project / "docs"
        notes.mkdir()
        report = self.invoke(notes, "--write")
        self.assertIn("指定的是子資料夾", report)
        self.assertIn(str(self.project), report)
        self.assertTrue((notes / "HANDOFF.md").is_file())
        self.assertFalse((self.project / "HANDOFF.md").exists())

    def test_preflight_does_not_write_if_a_later_template_is_missing(self):
        copy = self.root / "copy"
        shutil.copytree(SKILL, copy)
        (copy / "assets/templates/HANDOFF.md").unlink()
        result = subprocess.run(
            [sys.executable, str(copy / "scripts" / CLI.name), str(self.project), "--write"],
            capture_output=True, encoding="utf-8", timeout=15,
        )
        self.assertEqual(result.returncode, 1)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_read_only_clis_do_not_create_skill_bytecode(self):
        copy = self.root / "copy"
        shutil.copytree(SKILL, copy, ignore=shutil.ignore_patterns("__pycache__"))
        calls = ([str(copy / "scripts" / CLI.name), str(self.project)],
                 [str(copy / "scripts/check_practice.py"), str(self.project), "--before-start"])
        for args in calls:
            result = subprocess.run([sys.executable, *args], capture_output=True,
                                    encoding="utf-8", timeout=15)
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(list(copy.rglob("__pycache__")))
        self.assertFalse(list(self.project.iterdir()))

    def test_maintenance_rerun_keeps_edits(self):
        self.invoke(self.project, "--write")
        (self.project / "HANDOFF.md").write_bytes(b"latest known working version")
        before = {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in self.project.iterdir()}
        self.assertEqual(self.invoke(self.project, "--write").count("保留"), 3)
        self.assertEqual(before, {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in self.project.iterdir()})

    def test_requires_an_explicit_directory_and_full_write_flag(self):
        self.invoke("--write", status=2)
        self.invoke("", "--write", status=2)
        self.invoke(self.project, "--w", status=2)
        report = self.invoke("missing", "--write", status=1)
        self.assertIn("沒有新增檔案", report)
        self.assertIn("不加 --write 跑預覽", report)
        self.assertEqual(list(self.root.iterdir()), [self.project])
        self.assertEqual(list(self.project.iterdir()), [])

    def test_refuses_linked_parent_and_keeps_a_link_named_like_a_note(self):
        alias = self.root / "alias"
        link_directory(alias, self.project)
        child = self.project / "child"
        child.mkdir()
        self.invoke(alias, "--write", status=1)
        self.invoke(alias / "child", "--write", status=1)
        self.assertEqual(list(child.iterdir()), [])
        self.assertEqual(list(self.project.iterdir()), [child])
        note = self.project / "PROJECT.md"
        link_directory(note, child)
        report = self.invoke(self.project, "--write")
        self.assertIn("符號連結或重新解析點", report)
        self.assertTrue(note.samefile(child))
        self.assertEqual(list(child.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
