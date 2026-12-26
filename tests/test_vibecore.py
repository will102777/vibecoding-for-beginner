import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/vibecoding-for-beginner/scripts"))
import vibecore as core


class Memory(unittest.TestCase):
    def setUp(self):
        self.s = json.loads((ROOT/"examples/home.json").read_text(encoding="utf-8"))
        self.args = (self.s, "buttons", "新增、搜尋、設定")
        self.token = core.review(*self.args)["token"]

    def test_preview_is_pure(self):
        self.assertEqual(self.s["history"], [])
        self.assertEqual(self.s["items"]["buttons"]["version"], 1)

    def test_continue(self):
        with self.assertRaises(ValueError):
            core.apply(*self.args,"繼續")

    def test_changed_state(self):
        self.s["actual"]["buttons"]="edited"
        with self.assertRaises(ValueError):
            core.apply(*self.args,self.token)

    def test_changed_proposal(self):
        with self.assertRaises(ValueError):
            core.apply(self.s,"buttons","four",self.token)

    def test_cascade(self):
        new = core.apply(*self.args,self.token)
        self.assertEqual(new["pending"],["buttons","color","contrast"])
        self.assertEqual(new["items"]["contrast"]["status"],"review")
        self.assertEqual(new["actual"],self.s["actual"])
        self.assertEqual(new["items"]["budget"],self.s["items"]["budget"])
        self.assertEqual(new["evidence"],{})
        self.assertEqual(new["history"][0]["evidence"],self.s["evidence"])

    def test_resume(self):
        new = core.apply(*self.args,self.token)
        summary = core.resume(json.loads(core.encode(new)),1)
        self.assertTrue(summary["over_character_budget"])
        self.assertNotIn("示例圖 A",core.encode(summary))
        self.assertEqual(summary["current"]["items"]["buttons"]["version"],2)

    def test_constraint(self):
        with self.assertRaises(ValueError):
            core.review(self.s,"budget","paid")

    def test_reference(self):
        self.s["items"]["buttons"]["depends"]=["missing"]
        with self.assertRaises(ValueError):
            core.check(self.s)

    def test_cycle(self):
        self.s["items"]["buttons"]["depends"]=["contrast"]
        self.assertEqual(core.review(*self.args)["review"],["color","contrast"])

    def test_long_history(self):
        state = self.s
        for i in range(100):
            args = (state,"buttons",f"新版 {i}")
            state = core.apply(*args,core.review(*args)["token"])
        self.assertEqual(core.resume(state)["archived"],100)
        self.assertEqual(state["items"]["buttons"]["version"],101)
        self.assertEqual(state["actual"],self.s["actual"])
        self.assertEqual(state["pending"],["buttons","color","contrast"])
        self.assertLess(core.resume(state)["characters"],1000)
