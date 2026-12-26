import json
import sys
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT/"skills/vibecoding-for-beginner"
sys.path[:0] = [str(ROOT/"engineering"),str(SKILL/"scripts")]
import vibecore as core
from references import trace


class Portable(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.copy = Path(tmp.name)/"獨立 skill"/SKILL.name
        shutil.copytree(SKILL,self.copy)
        self.state = json.loads((self.copy/"assets/home.json").read_text(encoding="utf-8"))

    def test_focus(self):
        r = core.focus(self.state,"buttons",1)
        self.assertEqual(set(r["current"]["items"]),{"buttons","color","contrast","budget"})
        self.assertEqual(r["omitted"],1)
        self.assertTrue(r["over_character_budget"])

    def test_open_tasks_and_dependencies(self):
        self.state["pending"]=["profile"]
        self.state["items"]["profile"]["depends"]=["budget"]
        r=core.focus(self.state,"buttons")
        self.assertIn("profile",r["current"]["items"])
        self.assertEqual(r["current"]["pending"],["profile"])

    def test_omit_history(self):
        args=self.state,"buttons","Three"
        new=core.apply(*args,core.review(*args)["token"])
        r=core.focus(new,"buttons")
        self.assertEqual(r["archived"],1)
        self.assertNotIn("示例圖 A",core.encode(r))
        self.assertEqual(r["current"]["actual"],self.state["actual"])

    def test_unknown(self):
        with self.assertRaises(ValueError):
            core.focus(self.state,"missing")

    def test_duplicate_fields(self):
        with self.assertRaises(ValueError):
            json.loads('{"a":1,"a":2}',object_pairs_hook=core.unique_object)

    def test_portable_cli(self):
        for lang,source in [("en","home.en.json"),("zh-Hant","home.json")]:
            args=[sys.executable,"-B","scripts/vibecore.py","focus","assets/"+source,
                  "--key","buttons","--lang",lang]
            data=json.loads(subprocess.check_output(args,cwd=self.copy))
            self.assertEqual(data["omitted"],1)
            self.assertIn("budget",data["current"]["items"])

    def test_document_impact(self):
        result=trace(self.copy,"vibecore")
        self.assertFalse(result["missing"])
        self.assertTrue({"references/memory.md","references/en/memory.md"} <=
                        {r["page"] for r in result["references"]})

    def test_broken_script_ref(self):
        (self.copy/"scripts/vibecore.py").unlink()
        result=trace(self.copy)
        self.assertIn("vibecore",result["missing"])
        self.assertEqual(result["architecture"],"review")
