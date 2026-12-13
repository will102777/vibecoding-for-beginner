"""Exercise the downloadable learner routes in both languages."""
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "vibecoding-for-beginner"
ENV = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
ENV.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", PYTHONUTF8="1")


class BilingualTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name).resolve() / "我的 practice"
        self.folder.mkdir()

    def cli(self, tool, *args, expected=0, skill=SKILL):
        result = subprocess.run(
            [sys.executable, "-B", str(skill / "scripts" / f"{tool}.py"), *args, str(self.folder)],
            env=ENV, cwd=self.folder, capture_output=True, encoding="utf-8", timeout=20,
        )
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def git(self, *args):
        subprocess.run(
            ["git", "-c", "maintenance.auto=false", "-c", "gc.auto=0", *args], cwd=self.folder, env=ENV, check=True,
            capture_output=True, timeout=20,
        )

    def commit(self, data):
        (self.folder / "practice.txt").write_bytes(data)
        self.git("add", "--", "practice.txt")
        self.git("commit", "-m", "exercise")

    def history(self, first, second):
        self.git("init", "--template=")
        self.git("config", "--local", "user.name", "Practice")
        self.git("config", "--local", "user.email", "practice@example.invalid")
        self.git("config", "--local", "core.autocrlf", "false")
        self.commit(first)
        self.commit(second)
        self.git("revert", "--no-edit", "HEAD")

    def test_english_lab_actual_revert(self):
        msg = self.cli("check_practice", "--lang", "en", "--before-start")
        self.assertIn("no Git worktree detected", msg)
        self.assertFalse(list(self.folder.iterdir()))
        self.history(b"\xef\xbb\xbfHelp request sent\r\n", b"Help request failed\n")
        self.assertIn("Practice history matches", self.cli("check_practice", "--lang", "en"))
        self.assertIn("沒有改檔", self.cli("check_practice", expected=1))

    def test_mixed_history_rejected_in_both_languages(self):
        self.history(b"Help request sent", "求助無法送出".encode())
        for language in ("zh-Hant", "en"):
            self.assertIn("git show", self.cli("check_practice", "--lang", language, expected=1))

    def test_wrong_encoding_points_to_format_not_missing_git(self):
        self.history("Help request sent".encode("utf-16"), b"Help request failed")
        self.assertIn("UTF-8", self.cli("check_practice", "--lang", "en", expected=1))

    def test_no_commit_or_accidental_extra_extension(self):
        self.git("init", "--template=")
        file = self.folder / "practice.txt.txt"
        file.touch()
        self.assertIn("practice.txt.txt", self.cli("check_practice", "--lang", "en", expected=1))
        file.rename(self.folder / "practice.txt")
        self.assertIn("git status", self.cli("check_practice", "--lang", "en", expected=1))

    def test_denied_parent_stops_before_preview_or_write(self):
        # Simulate an inaccessible ancestor even on Windows or privileged CI.
        probe = """
import sys
from unittest.mock import patch
sys.path.insert(0, sys.argv.pop(1))
import init_project
with patch.object(init_project.Path, "exists", side_effect=PermissionError), \
     patch.object(init_project, "initialize", side_effect=AssertionError):
    sys.exit(init_project.main())
"""
        for lang, hint in (("zh-Hant", "上層資料夾"), ("en", "parent folders")):
            for flags in ([], ["--write"]):
                with self.subTest(lang=lang, flags=flags):
                    result = subprocess.run(
                        [sys.executable, "-B", "-c", probe, str(SKILL / "scripts"),
                         "--lang", lang, *flags, str(self.folder)],
                        env=ENV, cwd=self.folder, capture_output=True, encoding="utf-8", timeout=20,
                    )
                    self.assertEqual(result.returncode, 1)
                    self.assertIn(hint, result.stderr)
                    self.assertNotIn("Traceback", result.stderr)
                    self.assertFalse(list(self.folder.iterdir()))

    def test_language_switch_never_overwrites_notes(self):
        self.cli("init_project", "--lang", "en")
        self.assertFalse(list(self.folder.iterdir()))
        self.cli("init_project", "--lang", "en", "--write")
        for name in ("HANDOFF.md", "PROJECT.md", "ARCHITECTURE.md"):
            expected = SKILL / "assets" / "templates" / "en" / name
            self.assertEqual((self.folder / name).read_bytes(), expected.read_bytes())
        note = self.folder / "HANDOFF.md"
        note.write_bytes(b"my edits")
        self.cli("init_project", "--write")
        self.assertEqual(note.read_bytes(), b"my edits")

    def test_partial_install_stops_before_first_write(self):
        copy = shutil.copytree(SKILL, self.folder.parent / "copy")
        (copy / "assets/templates/en/HANDOFF.md").unlink()
        msg = self.cli("init_project", "--write", "--lang", "en", expected=1, skill=copy)
        self.assertIn("assets/templates", msg)
        self.assertFalse(list(self.folder.iterdir()))

    def test_language_pairs_and_versioned_download(self):
        for folder in ("references", "assets/templates"):
            source = SKILL / folder
            self.assertEqual({p.name for p in source.glob("*.md")},
                             {p.name for p in (source / "en").glob("*.md")})
        for name in ("README.md", "docs/english.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn("Download ZIP", text)
            self.assertNotIn("main.zip", text)
            self.assertIn("<details>", text)

    def test_desktop_guides_teach_identical_commands(self):
        page = (ROOT / "practice.html").read_text(encoding="utf-8")
        scripts = []
        for language in ("zh", "en"):
            section = page.split(f'<article id="desktop-{language}"', 1)[1].split("</article>")[0]
            commands = re.findall(r'<code class="cmd">([^<]+)</code>', section)
            scripts.append([html.unescape(value) for value in commands])
        self.assertEqual(*scripts)
        commands = scripts[0]
        self.assertLess(commands.index("git rev-parse --show-toplevel"), commands.index("git init"))
        self.assertLess(commands.index("git revert --no-edit HEAD"),
                        commands.index("git --no-pager diff HEAD~2 HEAD -- practice.txt"))

    def test_bilingual_rubrics_never_leak_into_blind_prompts(self):
        def render(tool, args):
            return subprocess.run(
                [sys.executable, "-B", str(ROOT / "evals" / tool), "--lang", "en", *args],
                cwd=self.folder, env=ENV, capture_output=True, encoding="utf-8",
                check=True, timeout=10,
            ).stdout

        for dataset, tool in (("journeys", "journey.py"), ("scenarios", "run.py")):
            def read(suffix):
                path = ROOT / "evals" / f"{dataset}{suffix}.json"
                return json.loads(path.read_text(encoding="utf-8"))

            zh, en = read(""), read("_en")
            self.assertEqual([c["id"] for c in zh], [c["id"] for c in en])
            for original, case in zip(zh, en):
                self.assertEqual(original.get("entry"), case.get("entry"))
                source = original.get("turns", [original])
                turns = case.get("turns", [case])
                self.assertEqual(len(source), len(turns))
                for i, turn in enumerate(turns):
                    args = [case["id"]]
                    if "turns" in case:
                        args.append(str(i + 1))
                    with self.subTest(args=args):
                        prompt = render(tool, args)
                        review = render(tool, [*args, "--review"])
                        learner = turn.get("learner") or turn["prompt"]
                        self.assertIn(learner, prompt)
                        self.assertEqual(case["context"] in prompt, i == 0)
                        for category in ("expect", "reject"):
                            self.assertEqual(len(turn[category]), len(source[i][category]))
                            for rule in turn[category]:
                                self.assertIn(rule, review)
                                self.assertNotIn(rule, prompt)
                        for later in turns[i + 1:]:
                            self.assertNotIn(later["learner"], prompt)

    def test_english_bad_turn_stops_and_keeps_utf8(self):
        for args in ([], ["0"], ["not-a-number"]):
            result = subprocess.run(
                [sys.executable, "-B", str(ROOT / "evals/journey.py"), "J01", *args, "--lang", "en"],
                cwd=self.folder, env={**ENV, "PYTHONIOENCODING": "cp1252"},
                capture_output=True, encoding="utf-8", timeout=10,
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("error:", result.stderr)
            self.assertFalse(result.stdout)
