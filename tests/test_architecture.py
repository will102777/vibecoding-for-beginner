import hashlib
import json
import subprocess
from pathlib import Path
import sys
import tempfile
import unittest

BASE = Path(__file__).resolve().parents[1] / "engineering"
sys.path.insert(0,str(BASE))
from audit import audit, SCRIPTS


def digest(folder):
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.glob("*.py")}


class Architecture(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.rules = {k:dict(allowed=v, goal=k, fallback="manual")
                      for k,v in dict(core=[],tool=["core"],ui=["tool"]).items()}
        for k,text in dict(core="raise RuntimeError()",tool="import core",ui="from tool import f").items():
            (self.root/(k+".py")).write_text(text,encoding="utf8")

    def run_audit(self, **kw):
        return audit(self.root,self.rules,**kw)

    def codes(self):
        return {i["code"] for i in self.run_audit()["issues"]}

    def test_current_architecture(self):
        before = digest(SCRIPTS)
        r = audit()
        self.assertEqual(r["issues"],[])
        self.assertEqual(before,digest(SCRIPTS))

    def test_real_removal_preview(self):
        self.assertIn("init_project",audit(without="git_context")["impact"]["affected"])

    def test_language_never_changes_graph(self):
        rules = json.loads((BASE/"modules.json").read_text(encoding="utf-8"))
        for module in rules:
            zh = audit(without=module)
            en = audit(without=module, lang="en")
            self.assertNotEqual(zh.pop("scope"),en.pop("scope"))
            a = zh["impact"].pop("manual_options")
            b = en["impact"].pop("manual_options")
            self.assertEqual(a.keys(),b.keys())
            for k in a:
                self.assertRegex(a[k],"[一-鿿]")
                self.assertNotRegex(b[k],"[一-鿿]")
            self.assertEqual(zh,en)

    def test_missing_translation(self):
        self.rules["core"]["fallback"] = {"zh-Hant":"備案","en":" "}
        with self.assertRaises(ValueError):
            self.run_audit()

    def test_cli_languages(self):
        for lang, expected in [("zh-Hant","手動核對版本"),("en","Check the revision manually")]:
            raw = subprocess.check_output([sys.executable,"-B",str(BASE/"audit.py"),
                                           "--lang",lang,"--without","git_context"])
            impact = json.loads(raw)["impact"]
            self.assertEqual(impact["affected"],["check_practice","git_context","init_project"])
            self.assertIn(expected,impact["manual_options"]["git_context"])

    def test_unknown_module_in_both_languages(self):
        for lang, message in [("zh-Hant","未知模組"),("en","Unknown module")]:
            with self.assertRaisesRegex(ValueError,message):
                self.run_audit(without="absent",lang=lang)

    def test_no_execution(self):
        self.assertEqual(self.run_audit()["status"],"clear")

    def test_indirect_removal(self):
        before = digest(self.root)
        self.assertEqual(self.run_audit(without="core")["impact"]["affected"],["core","tool","ui"])
        self.assertEqual(before,digest(self.root))

    def test_missing(self):
        (self.root/"tool.py").unlink()
        r = self.run_audit()
        self.assertIn("MISSING",[i["code"] for i in r["issues"]])
        self.assertEqual(r["impact"]["manual_options"],{"ui":"manual","tool":"manual"})

    def test_cycle(self):
        (self.root/"core.py").write_text("import ui")
        self.assertTrue({"CYCLE","FORBIDDEN"} <= self.codes())

    def test_external(self):
        (self.root/"core.py").write_text("import third_party_example")
        self.assertIn("EXTERNAL_REVIEW",self.codes())

    def test_new_module(self):
        (self.root/"extra.py").write_text("pass")
        self.assertIn("UNREGISTERED",self.codes())

    def test_dynamic(self):
        (self.root/"core.py").write_text("__import__('tool')")
        self.assertIn("DYNAMIC_REVIEW",self.codes())

    def test_broken(self):
        (self.root/"core.py").write_text("if (")
        self.assertIn("SYNTAX",self.codes())

    def test_invalid_policy(self):
        self.rules["core"]["fallback"]=""
        with self.assertRaises(ValueError):
            self.run_audit()

    def test_unsupported_scope(self):
        (self.root/"nested").mkdir()
        (self.root/"nested"/"hidden.py").write_text("pass")
        self.assertIn("UNSCANNED",self.codes())
