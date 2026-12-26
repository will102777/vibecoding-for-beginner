import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT/"skills/vibecoding-for-beginner"
sys.path.insert(0, str(SKILL/"scripts"))
import progress as p


class Fallback(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.bad = Path(folder.name)/"private-name.json"
        self.map = SKILL/"assets/roadmap.json"
        self.mem = SKILL/"assets/home.json"

    def check_gap(self, roadmap, snapshot):
        results = []
        for lang in p.LANGS:
            r = p.inspect_progress(roadmap, snapshot, lang)
            for key in ("task_done","stage_done","project_done","next_id","decision_required"):
                self.assertIsNone(r[key])
            self.assertNotIn("private-name", json.dumps(r))
            results.append(r)
        self.assertEqual(results[0]["gap"], results[1]["gap"])
        self.assertNotEqual(results[0]["action"], results[1]["action"])
        return results[0]

    def test_missing_snapshot(self):
        r = self.check_gap(self.map, self.bad)
        self.assertEqual(r["gap"], {"snapshot":"missing"})
        self.assertEqual(r["evidence"]["task"], "buttons")

    def test_missing_roadmap(self):
        r = self.check_gap(self.bad, self.mem)
        self.assertEqual(r["evidence"]["pending"], p.workflow.load(self.mem)["pending"])

    def test_missing_both(self):
        r = self.check_gap(self.bad, self.bad)
        self.assertEqual(r["evidence"], {})
        self.assertEqual(len(r["gap"]), 2)

    def test_denied(self):
        with patch.object(p.workflow, "load", side_effect=PermissionError("private-name")) as load:
            self.assertEqual(self.check_gap(self.map, None)["gap"], {"roadmap":"denied"})
            self.assertEqual(load.call_count, 2)

    def test_corrupt(self):
        self.bad.write_bytes(b"\xff")
        self.assertEqual(self.check_gap(self.bad, self.mem)["gap"], {"roadmap":"invalid"})

    def test_invalid_memory(self):
        self.bad.write_text("{}")
        self.assertEqual(self.check_gap(self.map, self.bad)["gap"], {"snapshot":"invalid"})

    def test_decision_preserved(self):
        data = p.workflow.load(self.mem)
        data["items"]["color"]["status"] = "review"
        self.bad.write_text(json.dumps(data))
        r = self.check_gap(self.bad.parent/"missing", self.bad)
        self.assertTrue(r["evidence"]["decision_pending"])
        self.assertIn("color", r["evidence"]["pending"])

    def test_clean_inputs_unchanged(self):
        for lang in p.LANGS:
            for snapshot in (None, self.mem):
                expected = p.report(p.workflow.load(self.map), p.workflow.load(snapshot) if snapshot else None, lang)
                self.assertEqual(p.inspect_progress(self.map, snapshot, lang), expected)

    def test_cli_recovers(self):
        for lang in p.LANGS:
            for body, code in [(b"{", 2), (self.mem.read_bytes(), 0)]:
                self.bad.write_bytes(body)
                result = subprocess.run([sys.executable, "-B", p.__file__, self.map, "--snapshot", self.bad,
                                         "--lang", lang], capture_output=True)
                self.assertEqual(result.returncode, code, result.stderr)
                self.assertEqual("gap" in json.loads(result.stdout), code==2)
                self.assertEqual(body, self.bad.read_bytes())
