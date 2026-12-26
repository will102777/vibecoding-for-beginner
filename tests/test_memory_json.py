import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/vibecoding-for-beginner/scripts/vibecore.py"
sys.path.insert(0,str(SCRIPT.parent))
import vibecore as core


class MemoryJSON(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name)
        self.source = ROOT/"examples/home.json"
        self.data = json.loads(self.source.read_text(encoding="utf8"))

    def cli(self,*args,code=0):
        r = subprocess.run([sys.executable,"-B",str(SCRIPT),*args],capture_output=True)
        self.assertEqual(r.returncode,code,r.stderr)
        return json.loads(r.stderr if code else r.stdout)

    def test_version_type(self):
        for value in [True, False, 0, -1, "1", None, 1.5]:
            self.data["items"]["buttons"]["version"]=value
            with self.assertRaisesRegex(ValueError,"positive integer"):
                core.check(self.data)

    def test_bad_fields(self):
        for name,value in [("pending",["absent"]),("items",{}),("history",[{}]),
                           ("actual",{"buttons":1}),("evidence",{"buttons":"bad"})]:
            with self.assertRaises(ValueError):
                core.check(dict(self.data,**{name:value}))

    def test_same_source_same_digest_and_saved_state(self):
        args=[self.source,"--key","buttons","--new","新增、Search、設定"]
        raw=self.cli("review",*args)
        self.assertNotIn("message",raw)
        for lang in ("zh-Hant","en"):
            plan=self.cli("review",*args,"--lang",lang)
            self.assertTrue(plan.pop("message"))
            self.assertEqual(raw,plan)
            dest=self.path/(lang+".json")
            self.cli("apply",*args,"--lang",lang,"--confirm",plan["token"],"--out",dest)
            self.assertEqual(self.cli("resume",dest,"--lang",lang)["current"]["items"]["buttons"]["text"],args[-1])
        self.assertEqual((self.path/"en.json").read_bytes(),(self.path/"zh-Hant.json").read_bytes())

    def test_sample_parity(self):
        en=json.loads((ROOT/"examples/home.en.json").read_text(encoding="utf8"))
        a=core.review(self.data,"buttons","三顆")
        b=core.review(en,"buttons","Three")
        for k in ("review","protected","expire"):
            self.assertEqual(a[k],b[k])
        self.assertNotEqual(a["token"],b["token"])

    def test_reject_before_write(self):
        self.data["items"]["buttons"]["version"]=True
        src=self.path/"wrong.json"
        src.write_text(json.dumps(self.data),encoding="utf8")
        dest=self.path/"out.json"
        for lang,hint in [("zh-Hant","正整數"),("en","positive integer")]:
            result=self.cli("apply",src,"--key","buttons","--new","three","--confirm","x",
                            "--out",dest,"--lang",lang,code=2)
            self.assertIn(hint,result["error"])
            self.assertFalse(dest.exists())

    def test_malformed(self):
        src=self.path/"bad.json"
        src.write_text('{"version":1,}',encoding="utf8")
        self.assertIn("語法",self.cli("resume",src,"--lang","zh-Hant",code=2)["error"])
