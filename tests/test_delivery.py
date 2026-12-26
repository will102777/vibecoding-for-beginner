import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

SKILL = Path(__file__).resolve().parents[1]/"skills/vibecoding-for-beginner"
sys.path.insert(0,str(SKILL/"scripts"))
import workflow as flow
import vibecore as core


class Delivery(unittest.TestCase):
    def setUp(self):
        tmp=TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file=Path(tmp.name)/"page.html"
        self.file.write_text("one")
        self.image=Path(tmp.name)/"preview"
        self.image.write_bytes(b"sample")
        before=flow.load(SKILL/"assets/home.en.json")
        args=(before,"buttons","Add, Search, Settings")
        self.state=core.apply(*args, core.review(*args)["token"])
        self.spec=dict(key="buttons",mode="visible",recovery="baseline",
            decisions={"color":"all blue","contrast":"white text"},
            checks={"color":"blue","contrast":"white","buttons":"click all"},
            regression="Add still works")
        self.ticket=self.plan()
        self.approval=self.authorize()

    def plan(self):
        return flow.plan(self.state,self.spec,[self.file],self.image)

    def authorize(self):
        return flow.authorize(self.state,self.ticket,[self.file],self.image,self.ticket["digest"])

    def implement(self):
        self.file.write_text("three")
        revision, body=flow.build(self.state,self.approval,[self.file],self.image)
        self.evidence=dict(revision=revision,tester="test fixture",
            results={k:dict(passed=True,observed="sample",proof="fixture")
                     for k in body["scope"]+["regression"]})

    def finish(self):
        return flow.finish(self.state,self.approval,[self.file],self.image,self.evidence)

    def test_journey(self):
        self.assertEqual(flow.navigate(self.state)[0],"decide")
        self.implement()
        result=self.finish()
        self.assertEqual(flow.navigate(result),("stop",[]))
        self.assertIn("buttons",self.state["pending"])
        self.assertEqual(result["items"]["color"]["version"],2)
        self.assertEqual(result["items"]["budget"],self.state["items"]["budget"])
        self.assertIn(self.evidence["revision"], result["evidence"]["buttons"][0])

    def test_no_image(self):
        with self.assertRaises(ValueError):
            flow.plan(self.state,self.spec,[self.file])

    def test_untouched_file(self):
        with self.assertRaises(ValueError):
            flow.build(self.state,self.approval,[self.file],self.image)

    def test_continue(self):
        with self.assertRaises(ValueError):
            flow.authorize(self.state,self.ticket,[self.file],self.image,"continue")

    def test_new_preview(self):
        self.image.write_bytes(b"new")
        with self.assertRaises(ValueError):
            self.authorize()

    def test_stale_baseline(self):
        self.file.write_text("edited")
        with self.assertRaises(ValueError):
            self.authorize()

    def test_unrelated(self):
        (self.file.parent/"footer").write_text("unrelated")
        self.assertEqual(self.authorize(),self.approval)

    def test_open_work(self):
        self.state["pending"].append("profile")
        self.ticket=self.plan()
        self.approval=self.authorize()
        self.implement()
        self.assertEqual(flow.navigate(self.finish()),("verify",["profile"]))

    def test_failed_check(self):
        self.implement()
        self.evidence["results"]["color"]["passed"]=False
        with self.assertRaises(ValueError):
            self.finish()

    def test_missing_regression(self):
        self.implement()
        self.evidence["results"].pop("regression")
        with self.assertRaises(ValueError):
            self.finish()

    def test_edited_after_testing(self):
        self.implement()
        self.file.write_text("four")
        with self.assertRaises(ValueError):
            self.finish()

    def test_memory_changed(self):
        self.implement()
        self.state["actual"]["buttons"]="different"
        with self.assertRaises(ValueError):
            self.finish()

    def test_missing_decision(self):
        del self.spec["decisions"]["color"]
        with self.assertRaises(ValueError):
            self.plan()

    def test_modified_ticket(self):
        self.ticket["body"]["scope"]=[]
        with self.assertRaises(ValueError):
            self.authorize()
