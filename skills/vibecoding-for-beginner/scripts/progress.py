"""Read-only global navigator. Consumes declared milestones and optional workflow memory."""
import argparse
import json
from pathlib import Path
import sys
import workflow

LANGS = ("zh-Hant","en")
LABELS = {
    "done": ("已驗","Verified"), "active": ("進行中","In progress"),
    "open": ("待做","Open"), "blocked": ("受阻","Blocked"),
    "review": ("待核對","Review"), "decision": ("待決定","Decision needed")
}


def localized(value, lang):
    if isinstance(value, dict):
        value = value[lang]
    if not isinstance(value,str) or not value.strip():
        raise ValueError("Missing text / 缺少文字")
    return value


def report(data, memory=None, lang="zh-Hant"):
    index = LANGS.index(lang)
    def t(value):
        return localized(value,lang)
    def pair(zh,en):
        return (zh,en)[index]
    def need(condition):
        workflow.require(condition,"進度資料不完整或 ID 重複","Incomplete roadmap or duplicate ID")
    stages = {}
    tasks = {}
    flags = {}
    for stage in data["stages"]:
        sid = stage["id"]
        need(workflow.text(sid) and sid not in stages and stage["tasks"])
        stages[sid] = dict(id=sid,title=t(stage["title"]),tasks=[])
        for task in stage["tasks"]:
            key = task["id"]
            status = task["status"]
            need(workflow.text(key) and key not in tasks and status in LABELS)
            if status=="done" and (not task.get("proof") or task.get("verified_for")!=task.get("revision")
                                   or not workflow.text(task.get("revision"))):
                status="review"
            flags[key]=status
            row=dict(id=key,title=t(task["title"]),module=t(task["module"]),stage=sid,
                     proof=t(task["proof"]) if task.get("proof") else None,
                     action=t(task["action"]))
            stages[sid]["tasks"].append(row)
            tasks[key]=row
    current=data["current"]
    need(current in tasks)
    untracked=[]
    if memory is not None:
        next_type, questions=workflow.navigate(memory)
        for key in sorted(set(memory["pending"]) | set(questions)):
            if key not in flags:
                untracked.append(key)
            elif next_type=="decide" and key in questions:
                flags[key]="decision"
            elif flags[key]=="done":
                flags[key]="review"
    for k,row in tasks.items():
        row.update(status=flags[k],label=LABELS[flags[k]][index])
    for stage in stages.values():
        statuses={r["status"] for r in stage["tasks"]}
        status=next(tag for tag in ("blocked","decision","review","active","open","done") if tag in statuses)
        if status=="open" and "done" in statuses:
            status="active"
        stage.update(status=status,label=LABELS[status][index])
    focus=tasks[current]
    stage=stages[focus["stage"]]
    remaining=[k for k,v in flags.items() if v!="done"]
    priority=data["priority"]
    need(isinstance(priority,list) and len(set(priority))==len(priority) and set(priority)<=set(tasks))
    order=list(dict.fromkeys([current]+priority+remaining))
    next_id=next((k for k in order if k in remaining),None)
    if untracked:
        action=pair("先定位未登記的待辦","Map outstanding untracked tasks")+": "+", ".join(untracked)
        next_id=None
    elif next_id:
        action=tasks[next_id]["action"]
        if flags[next_id]=="review":
            action=pair("先重查證據","Recheck evidence")+" · "+tasks[next_id]["title"]
    else:
        action=pair("已登記範圍可收工，發布需另行同意","Recorded scope complete. Publication requires separate consent.")
    metrics=[]
    for metric in data["metrics"]:
        a,b,c=metric["baseline"],metric["previous"],metric["current"]
        need(all(type(v) is int and v>=0 for v in (a,b,c)))
        metrics.append(dict(name=t(metric["name"]),baseline=a,previous=b,current=c,
                            vs_previous=c-b,vs_baseline=c-a))
    return dict(project=t(data["project"]),version=t(data["version"]),position=[stage["id"],stage["title"],focus["module"],focus["title"]],
                task=current,result=t(data["result"]),proof=focus["proof"],impact=t(data["impact"]),
                limits=t(data["limits"]),metrics=metrics,remaining=remaining,unmapped=untracked,
                next_id=next_id,action=action,decision_required=bool(next_id and flags[next_id]=="decision"),
                task_done=focus["status"]=="done",stage_done=stage["status"]=="done" and not untracked,
                project_done=not remaining and not untracked,stages=list(stages.values()))


INPUT_ERRORS = (ValueError, KeyError, IndexError, TypeError, AttributeError, OSError, RecursionError)


def read_source(path, validate):
    try:
        data = workflow.load(path)
        return data, validate(data), None
    except PermissionError:
        reason = "denied"
    except FileNotFoundError:
        reason = "missing"
    except OSError:
        reason = "unreadable"
    except INPUT_ERRORS:
        reason = "invalid"
    return None, None, reason


def inspect_progress(roadmap, snapshot, lang):
    data, summary, map_error = read_source(roadmap, lambda d: report(d, lang=lang))
    memory, pending, memory_error = (None, None, None)
    if snapshot is not None:
        memory, pending, memory_error = read_source(snapshot, workflow.navigate)
    if not map_error and not memory_error:
        return summary if snapshot is None else report(data, memory, lang)

    def say(zh, en):
        return en if lang == "en" else zh

    gaps = {k:v for k,v in (("roadmap",map_error),("snapshot",memory_error)) if v}
    evidence = {}
    if summary:
        evidence = dict(source="roadmap", position=summary["position"], task=summary["task"],
                        candidate=summary["next_id"], recorded_check=summary["action"] if summary["next_id"] else None)
    elif pending:
        kind, keys = pending
        evidence = dict(source="snapshot", pending=keys, decision_pending=kind=="decide")
    if map_error and memory_error:
        action = say("先從對話核對最後同意的驗收條件。只缺該條件時，請提供去識別的一行。",
                     "Check the conversation for the last agreed acceptance criterion. Request only that redacted line if missing.")
    elif map_error:
        action = say("對照交接與待辦，核對目前任務的進度表條目。",
                     "Compare the handoff with pending IDs and check the current roadmap entry.")
    else:
        action = say("核對交接中這項任務的未結事項。只需已遮蔽敏感資料的待辦狀態。",
                     "Check outstanding work in the handoff for this task. Only its redacted pending status is needed.")
    return dict(error=say("進度未核實","Progress unverified"), gap=gaps, evidence=evidence,
                action=action, next_id=None, decision_required=None, task_done=None,
                stage_done=None, project_done=None)


def brief(result, lang="zh-Hant", roadmap_only=False):
    """Return local progress in at most three lines, without replaying the roadmap."""
    def tr(zh, en):
        return en if lang == "en" else zh

    def line(text):
        return " ".join(text.split())

    if "error" in result:
        sources = {"snapshot":tr("記憶快照","memory snapshot"), "roadmap":tr("進度表","roadmap")}
        missing = tr("、",", ").join(sources[k] for k in result["gap"])
        rows = [line(result["error"]+" · "+missing)]
        evidence = result["evidence"]
        if evidence.get("source") == "roadmap":
            rows.append(line(tr("進度表記載","Roadmap entry")+" · "+evidence["position"][-1]))
        elif evidence.get("pending"):
            label = tr("待決","Decisions") if evidence["decision_pending"] else tr("待驗","Pending")
            keys = evidence["pending"]
            extra = " …" if len(keys)>3 else ""
            rows.append(line(label+" · "+", ".join(keys[:3])+extra))
        rows.append(line(result["action"]))
        return "\n".join(rows)

    sid, stage, _, task = result["position"]
    current = next(row for group in result["stages"] for row in group["tasks"]
                   if row["id"] == result["task"])
    prefix = tr("僅依進度表 · ","Roadmap only · ") if roadmap_only else ""
    scope = tr("本階段完成","Stage complete") if result["stage_done"] else tr("階段未完","Stage open")
    location = prefix + " · ".join((sid+" "+stage,scope,task+" "+current["label"]))
    rows = [line(location)]
    if result["task_done"]:
        rows.append(line(result["proof"]))
    elif current["status"] in ("active","blocked") and result["proof"]:
        rows.append(line(tr("紀錄 · ","Record · ")+result["proof"]))
    upcoming = next((row for group in result["stages"] for row in group["tasks"]
                     if row["id"] == result["next_id"]), None)
    if result["project_done"]:
        heading = tr("已登記範圍完成","Recorded work complete")
    elif result["unmapped"]:
        heading = tr("需核對","Check")
    elif result["decision_required"]:
        heading = tr("需要你決定","Your decision")
    elif upcoming and upcoming["status"] == "blocked":
        heading = tr("受阻，先處理","Blocked. Resolve first")
    elif result["stage_done"]:
        heading = tr("全案未完，下一步","Project open. Next")
    else:
        heading = tr("下一步","Next")
    if upcoming and upcoming["stage"] != sid:
        heading += tr(" · 階段 "," · Stage ") + upcoming["stage"]
    rows.append(line(heading+" · "+result["action"]))
    return "\n".join(rows)


def main():
    parser=argparse.ArgumentParser(description="全局進度 / Global progress")
    parser.add_argument("roadmap",type=Path)
    parser.add_argument("--snapshot",type=Path)
    parser.add_argument("--lang",choices=LANGS,default=LANGS[0])
    parser.add_argument("--brief",action="store_true",help="簡短文字回報 / Brief text update")
    args=parser.parse_args()
    result = inspect_progress(args.roadmap, args.snapshot, args.lang)
    if args.brief:
        print(brief(result, args.lang, args.snapshot is None))
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    if "error" in result:
        sys.exit(2)


if __name__=="__main__":
    sys.stdout.reconfigure(encoding="utf8")
    main()
