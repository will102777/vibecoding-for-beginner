import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/vibecoding-for-beginner"
sys.path.insert(0, str(SKILL/"scripts"))
import impact as tool


class Impact(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        files = {"db.py":"raise RuntimeError()", "ui.py":"import db as data", "guide.md":"Run ui.py",
                 "test_ui.py":"from ui import show", "page.html":"", "other.py":""}
        for name, text in files.items():
            (self.root/name).write_text(text, encoding="utf8")
        self.spec = dict(files=list(files), protected=["page.html"], flows=[["ui.py","page.html","label"]])

    def result_map(self):
        return tool.preview(self.root, self.spec, "db.py")

    def test_paths(self):
        r = self.result_map()
        self.assertEqual(r["routes"]["test_ui.py"], ["db.py","ui.py","test_ui.py"])
        self.assertIn("guide.md", r["candidates"])
        self.assertNotIn("other.py", r["candidates"])
        self.assertEqual({e["kind"] for e in r["evidence"]}, {"mention","import","declared"})
        self.assertEqual(r["protected_hits"], ["page.html"])
        self.assertTrue(all(e.get("line")==1 for e in r["evidence"] if e["kind"]!="declared"))

    def test_cycle(self):
        self.spec["flows"].append(["page.html","db.py","feedback"])
        self.assertEqual(len(self.result_map()["candidates"]), 4)

    def test_gaps(self):
        (self.root/"other.py").write_text("from . import db\n__import__('db')")
        (self.root/"test_ui.py").write_text("not valid !!!")
        self.spec["files"].append("absent.py")
        self.assertEqual({x["reason"] for x in self.result_map()["gaps"]},
                         {"dynamic","relative","unreadable","missing"})

    def test_ambiguous(self):
        self.spec["files"].append("nested/db.py")
        self.assertNotIn("ui.py", self.result_map()["candidates"])
        self.assertIn("ambiguous", [g["reason"] for g in self.result_map()["gaps"]])

    def test_outside(self):
        for path in ("../outside.py","/file.py","C:/other.py","sub/../file.py"):
            with self.assertRaises(ValueError):
                tool.preview(self.root, dict(files=[path], flows=[], protected=[]), path)

    def test_cli_incomplete(self):
        f = self.root/"map.json"
        self.spec["files"].append("absent.py")
        f.write_text(json.dumps(self.spec))
        cmd = [sys.executable, "-B", tool.__file__, f, "--start","db.py"]
        result = subprocess.run(cmd,capture_output=True)
        self.assertEqual(result.returncode,1)
        self.assertEqual(json.loads(result.stdout)["gaps"][0]["reason"],"missing")
        f.write_text('{"files":[],"files":[]}')
        result = subprocess.run(cmd,capture_output=True)
        self.assertEqual(result.returncode,2)
        self.assertIn("error",json.loads(result.stdout))

    def test_bad_flow(self):
        self.spec["flows"].append(["db.py","unknown","price"])
        with self.assertRaises(ValueError):
            self.result_map()

    def test_snapshot(self):
        m = tool.load(SKILL/"assets/home.json")
        c = tool.core
        m = c.apply(m,"buttons","Two",c.review(m,"buttons","Two")["token"])
        before = c.encode(m)
        r = tool.preview(self.root,self.spec,"db.py",m,"buttons","Three")["memory"]
        self.assertEqual(r["archived_versions"],1)
        self.assertEqual(r["review"],["color","contrast"])
        self.assertEqual(r["protected"],["budget"])
        self.assertNotIn("token", r)
        self.assertEqual(before,c.encode(m))

    def test_bilingual_package(self):
        a = SKILL/"assets"
        for lang, suffix in [("zh-Hant",""),("en",".en")]:
            name = "home"+suffix+".json"
            result = subprocess.check_output([sys.executable,"-B",tool.__file__,a/"impact.json",
                "--start",name,"--snapshot",a/name,"--key","buttons","--new","Three","--lang",lang])
            r = json.loads(result)
            self.assertEqual(r["memory"]["expire"],["buttons","contrast"])
            self.assertEqual(r["candidates"],["change"+suffix+".json"])
            self.assertEqual(r["protected_hits"],[name])

    def test_self(self):
        spec = tool.load(ROOT/"impact.json")
        key = (SKILL/"scripts/vibecore.py").relative_to(ROOT).as_posix()
        result = tool.preview(ROOT,spec,key)
        self.assertIn("tests/test_delivery.py",result["candidates"])
        self.assertIn("STATUS.html",result["candidates"])
        self.assertEqual(result["routes"]["STATUS.html"][-2],"engineering/render_status.py")
        self.assertNotIn("STATUS-memory.json",result["candidates"])
