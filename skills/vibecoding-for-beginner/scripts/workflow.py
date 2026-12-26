"""Read-only routing and immutable records for a single tracked change."""
import argparse
import hashlib
import json
from pathlib import Path
from copy import deepcopy
import sys

import vibecore as core


def require(ok, zh, en):
    if not ok:
        raise ValueError(zh + " / " + en)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def digest(obj):
    return hashlib.sha256(core.encode(obj).encode()).hexdigest()


def packet(body):
    return {"body": body, "digest": digest(body)}


def unpack(record):
    require(record["digest"] == digest(record["body"]), "紀錄內容已改變", "Record changed")
    return record["body"]


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=core.unique_object)


def fingerprints(paths):
    result = {}
    for p in paths:
        require(p.is_file() and not p.is_symlink(), "需指定一般檔案", "Use a regular file")
        result[str(p.resolve())] = hashlib.sha256(p.read_bytes()).hexdigest()
    require(result, "請指定底稿檔案", "Supply target files")
    return result


def plan(state, spec, paths, preview=None):
    core.check(state)
    key = spec["key"]
    items = state["items"]
    require(key in state["pending"] and items[key]["kind"] == "requirement",
            "請選尚未驗收的需求", "Select a pending requirement")
    linked = {key}
    while True:
        more = {k for k,v in items.items() if linked.intersection(v["depends"])}
        if more <= linked:
            break
        linked.update(more)
    scope = sorted(linked.intersection(state["pending"]))
    require("regression" not in scope and isinstance(spec["decisions"],dict)
            and isinstance(spec["checks"],dict),"請檢查欄位和保留字","Check fields and reserved IDs")
    parents = {p for k in scope for p in items[k]["depends"]}
    require(not ((parents - linked) & set(state["pending"])),
            "先處理尚未驗證的前置需求","Resolve pending prerequisites first")
    decisions = {k for k in scope if items[k]["status"] == "review"}
    require(set(spec["decisions"]) == decisions and all(text(v) for v in spec["decisions"].values()),
            "需列出每項待確認決定", "List each decision for review")
    require(set(spec["checks"]) == set(scope) and all(text(v) for v in spec["checks"].values())
            and text(spec["regression"]), "需逐項驗收及一項回歸測試", "Define each check and a regression")
    require(spec["mode"] in ("visible","internal") and text(spec["recovery"]),
            "需說明變更類型與復原點", "Specify mode and recovery point")
    if spec["mode"] == "visible":
        require(preview is not None, "可見改動須提供預覽", "A visible change requires a preview")
    return packet(dict(state=digest(state), spec=spec, scope=scope, baseline=fingerprints(paths),
                       preview=fingerprints([preview]) if preview else {}))


def authorize(state, ticket, paths, preview, confirmation):
    body = unpack(ticket)
    fresh = plan(state,body["spec"],paths,preview)
    require(ticket == fresh and ticket["digest"] == confirmation,
            "核可缺漏或底稿已改，重新預覽", "Missing approval or stale inputs. Preview again.")
    return packet({"approved":ticket})


def build(state, approval, paths, preview):
    ticket = unpack(approval)["approved"]
    body = unpack(ticket)
    core.check(state)
    require(body["state"] == digest(state), "記憶已改，請重新確認", "Memory changed. Review again.")
    require(body["preview"] == (fingerprints([preview]) if preview else {}),
            "預覽不符", "Preview changed")
    outputs = fingerprints(paths)
    require(outputs.keys() == body["baseline"].keys() and outputs != body["baseline"],
            "實作範圍不符或沒有修改", "Target mismatch or no implementation change")
    return digest({"approval":approval["digest"],"outputs":outputs}), body


def finish(state, approval, paths, preview, evidence):
    revision, body = build(state,approval,paths,preview)
    require(evidence["revision"] == revision and text(evidence["tester"]),
            "驗證版本或測試者不符", "Check revision and tester")
    names = set(body["scope"])
    results = evidence["results"]
    require("regression" not in names and set(results) == names | {"regression"},
            "缺少驗收紀錄", "Check coverage is incomplete")
    for name, entry in results.items():
        require(entry["passed"] is True and text(entry["observed"]) and text(entry["proof"]),
                "有失敗或未驗事項", "Failed or missing evidence")
    out = deepcopy(state)
    for k in names:
        row = out["items"][k]
        if row["status"] == "review":
            decision = body["spec"]["decisions"][k]
            if decision != row["text"]:
                row["text"] = decision
                row["version"] += 1
            row["status"] = "active"
        out["actual"][k] = results[k]["observed"]
        out["evidence"][k] = [core.encode(dict(revision=revision, tester=evidence["tester"],
            check=body["spec"]["checks"][k], proof=results[k]["proof"],
            regression=results["regression"], regression_check=body["spec"]["regression"],
            approval=approval["digest"]))]
    out["pending"] = [k for k in out["pending"] if k not in names]
    core.check(out)
    return out


def navigate(state):
    core.check(state)
    questions = sorted(k for k,v in state["items"].items() if v["status"]=="review")
    if questions:
        return "decide",questions
    if state["pending"]:
        return "verify",state["pending"]
    return "stop",[]


def main():
    p = argparse.ArgumentParser(description="變更管理 / Tracked delivery")
    p.add_argument("action",choices=["next","plan","authorize","build","finish"])
    p.add_argument("snapshot",type=Path)
    for name in ("spec","preview","ticket","approval","evidence","out"):
        p.add_argument("--"+name,type=Path)
    p.add_argument("--target",type=Path,action="append",default=[])
    p.add_argument("--confirm")
    p.add_argument("--lang",choices=["zh-Hant","en"],default="zh-Hant")
    a = p.parse_args()
    state = load(a.snapshot)
    if a.action == "next":
        status, ids = navigate(state)
        msg = {"decide":("整理待決事項，只詢問必要取捨","Review outstanding decisions"),
               "verify":("核對實作、核可與未驗事項","Check implementation, approval and open tests"),
               "stop":("沒有已登記的待辦，不代表產品已驗收","No recorded tasks. This alone does not prove acceptance.")}
        print(core.encode(dict(next=status,items=ids,message=msg[status][a.lang=="en"])))
        return
    if a.action == "plan":
        result = plan(state,load(a.spec),a.target,a.preview)
    elif a.action == "authorize":
        result = authorize(state,load(a.ticket),a.target,a.preview,a.confirm)
    elif a.action == "build":
        revision, body = build(state,load(a.approval),a.target,a.preview)
        print(core.encode(dict(revision=revision,checks=body["spec"]["checks"],
                               regression=body["spec"]["regression"])))
        return
    else:
        result = finish(state,load(a.approval),a.target,a.preview,load(a.evidence))
    require(a.out is not None,"請提供新檔 --out","Specify a new --out file")
    with a.out.open("x",encoding="utf-8") as f:
        f.write(json.dumps(result,ensure_ascii=False,indent=2))
    print(core.encode({"saved":str(a.out),"digest":result.get("digest",digest(result))}))


if __name__=="__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        main()
    except (OSError,ValueError,TypeError,AttributeError,KeyError) as exc:
        print(core.encode({"error":"未完成，核對輸入 / Check inputs","detail":str(exc)}),file=sys.stderr)
        sys.exit(2)
