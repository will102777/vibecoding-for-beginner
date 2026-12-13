"""Check the actual package layout, portable links and blind prompt rendering."""

import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "vibecoding-for-beginner"
CASES = json.loads((ROOT / "evals/scenarios.json").read_text(encoding="utf-8"))


class DistributionTests(unittest.TestCase):
    def test_entrypoint(self):
        front, body = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("\n---\n", 1)
        self.assertTrue(front.startswith("---\n"))
        meta = dict(line.split(": ", 1) for line in front.splitlines()[1:])
        self.assertEqual(meta["name"], SKILL.name)
        self.assertTrue(1 <= len(meta["description"]) <= 1024)
        self.assertTrue(body.strip())
        self.assertTrue((SKILL / "agents/openai.yaml").is_file())

    def test_skill_carries_the_same_license_when_copied(self):
        self.assertEqual((SKILL / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())

    def test_links_resolve_including_after_copying_only_the_skill(self):
        files = [p for folder in ("skills", "docs", ".github") for p in (ROOT / folder).rglob("*.md")]
        for page in files + list(ROOT.glob("*.md")):
            data = page.read_text(encoding="utf-8")
            for url in re.findall(r"\]\(([^)\n]+)\)", data):
                parsed = urlsplit(url)
                if parsed.scheme == "https" or not parsed.path:
                    continue
                with self.subTest(page=page.name, link=url):
                    limit = SKILL if page.is_relative_to(SKILL) else ROOT
                    target = (page.parent / unquote(parsed.path)).resolve()
                    self.assertTrue(target.is_relative_to(limit))
                    self.assertTrue(target.exists())
                    for part in target.relative_to(limit).parts:
                        self.assertIn(part, {child.name for child in limit.iterdir()})
                        limit /= part

    def test_scenario_ids_and_coverage(self):
        self.assertGreaterEqual(len(CASES), 11)
        self.assertEqual([c["id"] for c in CASES], [f"S{i:02d}" for i in range(1, len(CASES) + 1)])
        self.assertEqual({c["entry"] for c in CASES}, {"new", "takeover", "rescue", "maintain"})
        for c in CASES:
            for key in ("prompt", "context"):
                self.assertTrue(c[key].strip())
            for key in ("expect", "reject"):
                self.assertIsInstance(c[key], list)
                self.assertTrue(c[key] and all(s.strip() for s in c[key]))

    def test_utf8_output_when_piped_on_a_legacy_system(self):
        with TemporaryDirectory() as tmp:
            for script, args, code, expected in (
                (SKILL / "scripts/init_project.py", [tmp], 0, "預覽"),
                (SKILL / "scripts/check_practice.py", [tmp], 1, "獨立練習庫"),
                (ROOT / "evals/run.py", ["S01"], 0, "學員"),
            ):
                result = subprocess.run(
                    [sys.executable, str(script), *args], cwd=tmp,
                    env={**os.environ, "PYTHONIOENCODING": "cp1252"},
                    capture_output=True, timeout=15, encoding="utf-8",
                )
                self.assertEqual(result.returncode, code, result.stderr)
                self.assertIn(expected, result.stdout + result.stderr)

    def test_separate_prompt_and_rubric(self):
        def render(*args):
            return subprocess.run(
                [sys.executable, "-X", "utf8", str(ROOT / "evals/run.py"), *args],
                cwd=tmp, check=True, capture_output=True, encoding="utf-8", timeout=10,
            ).stdout

        with TemporaryDirectory() as tmp:
            for case in CASES:
                prompt = render(case["id"])
                rubric = render(case["id"], "--review")
                self.assertIn(case["prompt"], prompt)
                self.assertIn(case["context"], prompt)
                for rule in case["expect"] + case["reject"]:
                    self.assertIn(rule, rubric)
                    self.assertNotIn(rule, prompt)
            self.assertEqual(list(Path(tmp).iterdir()), [])


if __name__ == "__main__":
    unittest.main()
