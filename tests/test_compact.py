import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"evals"))
from long_context import SKILL, core, replay


class Compact(unittest.TestCase):
    def setUp(self):
        self.s = json.loads((SKILL/"assets/home.json").read_text(encoding="utf8"))

    def view(self, limit=2000):
        return core.compact(self.s, "buttons", limit)

    def test_replay(self):
        for lang in ("zh-Hant", "en"):
            with self.subTest(lang=lang):
                self.assertEqual(replay(lang)["archived"], 201)

    def test_exact_threshold(self):
        n = core.resume(self.s)["characters"]
        self.assertTrue(self.view(n)["review_due"])
        self.assertFalse(self.view(n+1)["review_due"])
        self.assertFalse(self.view(n)["over_character_budget"])

    def test_unrelated_decision_chain(self):
        self.s["items"]["policy"] = dict(self.s["items"]["color"], depends=["profile"])
        self.assertIn("policy", self.view()["current"]["items"])
        self.assertIn("profile", self.view()["current"]["items"])

    def test_large_evidence(self):
        self.s["evidence"]["buttons"] = ["proof"*2000]
        before = core.encode(self.s)
        v = self.view()
        self.assertTrue(v["evidence_indexed"])
        self.assertEqual(v["current"]["evidence_counts"]["buttons"], 1)
        self.assertNotIn("evidence", v["current"])
        self.assertEqual(before, core.encode(self.s))
        self.assertEqual(core.focus(self.s,"buttons")["current"]["evidence"]["buttons"], ["proof"*2000])

    def test_no_truncation(self):
        self.s["items"]["budget"]["text"] *= 200
        v = self.view(1)
        self.assertTrue(v["over_character_budget"])
        self.assertEqual(v["current"]["items"]["budget"], self.s["items"]["budget"])
        self.assertEqual(v["characters"], len(core.encode(v["current"])))

    def test_limit(self):
        for n in [0,-1,True]:
            with self.assertRaises(ValueError):
                self.view(n)

    def test_stale_after_restart(self):
        args = (self.s,"buttons","three")
        token = core.review(*args)["token"]
        self.s["items"]["budget"]["text"] += "!"
        with self.assertRaises(ValueError):
            core.apply(*args, token)

    def test_cli_read_only(self):
        with tempfile.TemporaryDirectory() as folder:
            f = Path(folder)/"a.json"
            data = core.encode(self.s).encode()
            f.write_bytes(data)
            for lang in ("zh-Hant","en"):
                result = subprocess.check_output([sys.executable,"-B",core.__file__,"compact",f,
                    "--key","buttons","--lang",lang,"--limit","1","--out",str(f)+".new"])
                self.assertTrue(json.loads(result)["review_due"])
                self.assertEqual(f.read_bytes(), data)
                self.assertEqual(list(f.parent.iterdir()), [f])
