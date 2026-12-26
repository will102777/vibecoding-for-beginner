import json
import sys
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/"skills/vibecoding-for-beginner"
sys.path.insert(0,str(SKILL/"scripts"))
import progress as p


class Progress(unittest.TestCase):
    def setUp(self):
        self.d=p.workflow.load(SKILL/"assets/roadmap.json")
        self.memory=p.workflow.load(SKILL/"assets/home.json")
        self.rows=self.d["stages"][0]["tasks"]
        self.rows[0].update(status="done",proof="test A",verified_for="v1")
    def test_task_not_stage(self):
        r=p.report(self.d)
        self.assertTrue(r["task_done"])
        self.assertFalse(r["stage_done"])
        self.assertFalse(r["project_done"])
        self.assertEqual(r["next_id"],"color")
    def test_stage_not_project(self):
        self.d["stages"].append(dict(id="02",title="later",tasks=self.rows[1:]))
        del self.rows[1:]
        r=p.report(self.d)
        self.assertTrue(r["stage_done"])
        self.assertFalse(r["project_done"])
    def test_no_open_work(self):
        for row in self.rows: row.update(status="done",proof="test",verified_for="v1")
        self.assertTrue(p.report(self.d)["project_done"])
    def test_stale_verification(self):
        self.rows[0]["revision"]="v2"
        self.assertFalse(p.report(self.d)["task_done"])
    def test_missing_evidence(self):
        del self.rows[0]["proof"]
        self.assertFalse(p.report(self.d)["task_done"])
    def test_reopen(self):
        self.memory["pending"]=["buttons"]
        self.assertFalse(p.report(self.d,self.memory)["task_done"])
    def test_missing_mapping(self):
        self.memory["pending"]=["profile"]
        self.assertEqual(p.report(self.d,self.memory)["unmapped"],["profile"])
    def test_decision(self):
        self.memory["items"]["color"]["status"]="review"
        self.assertTrue(p.report(self.d,self.memory)["decision_required"])
    def test_duplicate(self):
        self.rows.append(self.rows[0])
        with self.assertRaises(ValueError):p.report(self.d)
    def test_language_parity(self):
        self.d["metrics"]=[dict(name="tests",baseline=54,previous=112,current=123)]
        a,b=[p.report(self.d,self.memory,l) for l in p.LANGS]
        self.assertNotEqual(a["action"],b["action"])
        self.assertEqual(a["next_id"],b["next_id"])
        self.assertEqual(b["metrics"][0]["vs_previous"],11)
        self.assertEqual(b["metrics"][0]["vs_baseline"],69)

    def test_brief_does_not_claim_project_done(self):
        text=p.brief(p.report(self.d))
        self.assertIn("test A",text)
        self.assertIn("下一步",text)
        self.assertNotIn("本階段完成",text)
        self.assertLessEqual(len(text.splitlines()),3)

    def test_brief_reopened_hides_old_pass(self):
        self.memory["pending"]=["buttons"]
        text=p.brief(p.report(self.d,self.memory))
        self.assertIn("待核對",text)
        self.assertNotIn("test A",text)

    def test_brief_decision(self):
        self.rows[1]["status"]="decision"
        r=p.report(self.d,lang="en")
        self.assertIn("Your decision", p.brief(r,"en"))

    def test_brief_no_pending(self):
        self.d["stages"][0]["tasks"]=self.rows[:1]
        self.d["stages"]=self.d["stages"][:1]
        self.d["priority"]=["buttons"]
        text=p.brief(p.report(self.d))
        self.assertIn("已登記範圍完成",text)
        self.assertNotIn("下一步",text)

    def test_brief_multiline(self):
        self.rows[0]["proof"]="one\n two"
        self.assertIn("one two",p.brief(p.report(self.d)))

    def test_brief_cli(self):
        import subprocess
        for lang,label in (("en","Roadmap only"),("zh-Hant","僅依進度表")):
            cmd=[sys.executable,"-B",p.__file__,SKILL/"assets/roadmap.json","--lang",lang,"--brief"]
            text=subprocess.check_output(cmd).decode("utf8")
            self.assertIn(label,text)
            self.assertLessEqual(len(text.splitlines()),3)
            result=subprocess.run(cmd+["--snapshot",ROOT/"missing-fixture-71.json"],capture_output=True)
            self.assertEqual(result.returncode,2)
            self.assertNotIn(label,result.stdout.decode("utf8"))
            self.assertIn("未核實" if lang=="zh-Hant" else "unverified",result.stdout.decode("utf8"))

    def test_brief_task_and_stage_are_explicit(self):
        for lang,stage,task in [("zh-Hant","階段未完","已驗"),("en","Stage open","Verified")]:
            text=p.brief(p.report(self.d,lang=lang),lang)
            self.assertIn(stage,text.splitlines()[0])
            self.assertIn(task,text.splitlines()[0])
            self.assertLessEqual(len(text.splitlines()),3)

    def test_stage_done_does_not_finish_project(self):
        first=self.d["stages"][0]
        first["tasks"]=self.rows[:1]
        self.d["stages"].append(dict(id="02",title="Other",tasks=self.rows[1:]))
        for lang,label in [("zh-Hant","全案未完"),("en","Project open")]:
            text=p.brief(p.report(self.d,lang=lang),lang)
            self.assertIn(label,text)
            self.assertIn("02",text.splitlines()[-1])

    def test_brief_next_blocked(self):
        self.rows[1]["status"]="blocked"
        for lang,label in [("zh-Hant","受阻"),("en","Blocked")]:
            self.assertIn(label,p.brief(p.report(self.d,lang=lang),lang).splitlines()[-1])

    def test_brief_gap_keeps_task_without_claiming_success(self):
        for lang in p.LANGS:
            r=p.inspect_progress(SKILL/"assets/roadmap.json",ROOT/"no-such-fixture.json",lang)
            text=p.brief(r,lang)
            self.assertEqual(len(text.splitlines()),3)
            self.assertIn(r["evidence"]["position"][-1],text)
            self.assertNotIn("Verified",text)
            self.assertNotIn("已驗",text)

    def test_brief_gap_preserves_decision_ids(self):
        for lang,label in [("zh-Hant","待決"),("en","Decisions")]:
            r=p.inspect_progress(ROOT/"no-roadmap",SKILL/"assets/home.json",lang)
            r["evidence"].update(pending=["a","b","c","hidden-key"],decision_pending=True)
            text=p.brief(r,lang)
            self.assertIn(label,text)
            self.assertIn("a, b, c",text)
            self.assertNotIn("hidden-key",text)
            self.assertEqual(len(text.splitlines()),3)
