"""VibeCore 2.0 experiment. Local, single writer, immutable input snapshots."""
import argparse
import hashlib
import json
import sys
from copy import deepcopy
from pathlib import Path


def encode(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def ids(values):
    return (isinstance(values, list) and all(isinstance(v, str) for v in values)
            and len(values) == len(set(values)))


def check_row(row):
    if not isinstance(row, dict) or set(row) != {"text", "version", "kind", "status", "depends"}:
        raise ValueError("Invalid item")
    if type(row["version"]) is not int or row["version"] < 1:
        raise ValueError("Version must be a positive integer")
    if not isinstance(row["text"], str) or not row["text"].strip():
        raise ValueError("Invalid item")
    if row["kind"] not in ("requirement", "constraint", "decision"):
        raise ValueError("Unknown kind")
    if row["status"] not in ("active", "review"):
        raise ValueError("Invalid status")
    if not ids(row["depends"]):
        raise ValueError("Invalid dependency list")


def check(state):
    if not isinstance(state, dict) or set(state) != {"items","actual","evidence","pending","history"}:
        raise ValueError("Invalid snapshot")
    items = state["items"]
    if not isinstance(items, dict) or not items:
        raise ValueError("Invalid snapshot")
    for name, row in items.items():
        check_row(row)
        if not name or not set(row["depends"]) <= items.keys():
            raise ValueError("Dangling dependency")
    if not ids(state["pending"]) or not set(state["pending"]) <= items.keys():
        raise ValueError("Invalid pending list")
    for mapping in ("actual", "evidence"):
        data = state[mapping]
        if not isinstance(data,dict) or not data.keys() <= items.keys():
            raise ValueError("Dangling observation")
    if not all(isinstance(v,str) for v in state["actual"].values()):
        raise ValueError("Invalid snapshot")
    for values in state["evidence"].values():
        if not isinstance(values,list) or not all(isinstance(v,str) for v in values):
            raise ValueError("Invalid snapshot")
    if not isinstance(state["history"],list):
        raise ValueError("Invalid snapshot")
    for entry in state["history"]:
        if not isinstance(entry,dict) or not {"previous","proposal","evidence"} <= entry.keys():
            raise ValueError("Invalid snapshot")
        check_row(entry["previous"])


def review(state, key, new):
    check(state)
    item = state["items"][key]
    if item["kind"] != "requirement" or item["status"] != "active":
        raise ValueError("Only replace an active requirement")
    if not new.strip() or new.strip() == item["text"]:
        raise ValueError("No change")
    affected = {key}
    while True:
        more = {k for k, v in state["items"].items() if affected.intersection(v["depends"])}
        if more <= affected:
            break
        affected.update(more)
    candidate = dict(key=key, before=item["text"], after=new.strip(),
                     review=sorted(affected - {key}),
                     protected=sorted(k for k,v in state["items"].items() if v["kind"]=="constraint"),
                     expire=sorted(affected.intersection(state["evidence"])))
    candidate["token"] = hashlib.sha256(encode([state, candidate]).encode()).hexdigest()
    return candidate


def apply(state, key, new, token):
    proposal = review(state, key, new)
    if token != proposal["token"]:
        raise ValueError("Stale proposal or missing confirmation")
    out = deepcopy(state)
    ids = [key] + proposal["review"]
    out["history"].append(dict(proposal=proposal, previous=deepcopy(out["items"][key]),
                               evidence={k:out["evidence"].pop(k) for k in proposal["expire"]}))
    out["items"][key]["text"] = proposal["after"]
    out["items"][key]["version"] += 1
    for k in ids[1:]:
        if out["items"][k]["kind"] != "constraint":
            out["items"][k]["status"] = "review"
    out["pending"] = sorted(set(out["pending"]) | set(ids))
    check(out)
    return out


def resume(state, limit=2000):
    check(state)
    active = {k:v for k,v in state.items() if k != "history"}
    length = len(encode(active))
    return dict(current=active, archived=len(state["history"]), characters=length,
                over_character_budget=length >= limit)


def focus(state, key, limit=2000, *, keep_decisions=False):
    """Read a dependency component and mandatory decisions without loading history into the reply."""
    check(state)
    rows = state["items"]
    if key not in rows:
        raise ValueError("Unknown key")
    related = {key}
    while True:
        before = len(related)
        for name, row in rows.items():
            if name in related or related.intersection(row["depends"]):
                related.update(row["depends"])
                related.add(name)
        if len(related) == before:
            break
    keep = related | set(state["pending"]) | {
        name for name, row in rows.items()
        if row["kind"] == "constraint" or row["status"] == "review"
        or (keep_decisions and row["kind"] == "decision")
    }
    # Never return an item without its prerequisites.
    queue = list(keep)
    while queue:
        for parent in rows[queue.pop()]["depends"]:
            if parent not in keep:
                keep.add(parent)
                queue.append(parent)
    current = {field: {k: v for k,v in state[field].items() if k in keep}
               for field in ("items","actual","evidence")}
    current["pending"] = state["pending"]
    length = len(encode(current))
    return dict(current=current, focus=key, omitted=len(rows)-len(keep),
                archived=len(state["history"]), characters=length,
                over_character_budget=length >= limit)


def compact(state, key, limit=2000):
    """Read-only handoff. Never shorten decisions, constraints or observations."""
    if type(limit) is not int or limit < 1:
        raise ValueError("Expected a positive character limit")
    full = resume(state, limit)
    view = focus(state, key, limit, keep_decisions=True)
    current = view["current"]
    # Omit bulky evidence only when it actually saves space. Never imply a pass.
    indexed = False
    if view["over_character_budget"] and current["evidence"]:
        counts = {k:len(values) for k,values in current["evidence"].items()}
        candidate = dict(current, evidence_counts=counts)
        del candidate["evidence"]
        length = len(encode(candidate))
        if length < view["characters"]:
            indexed = True
            view.update(current=candidate, characters=length, over_character_budget=length >= limit)
    view.update(full_characters=full["characters"], evidence_indexed=indexed,
                review_due=full["over_character_budget"] or view["over_character_budget"],
                review_ids=sorted(k for k,v in current["items"].items() if v["status"]=="review"))
    return view


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("Duplicate JSON key")
        obj[key] = value
    return obj


ZH = {
    "Expected a positive character limit": "字元門檻必須大於零",
    "Review active memory before archiving. No changes made.": "有效記憶已達門檻，請先檢視，尚未更動。",
    "Context still at limit. Keep safeguards and narrow the task.": "精簡後仍達門檻，請保留限制並縮小任務範圍。",
    "Read-only handoff.": "唯讀交接，未更動記憶。",
    "Duplicate JSON key": "JSON 欄位名稱重複，請先核對來源",
    "Expected --key": "請提供 --key",
    "Focused state loaded.": "已載入相關需求、限制與未結事項。",
    "Over budget. Offer a review before archiving.": "超過字元預算，建議先檢視，經同意才封存。",
    "Invalid snapshot": "快照欄位或資料型別錯誤",
    "Invalid item": "需求欄位缺漏或文字為空",
    "Version must be a positive integer": "版本號必須是正整數",
    "Unknown kind": "未知的項目種類",
    "Invalid status": "狀態不正確",
    "Invalid dependency list": "依賴必須是沒有重複值的字串陣列",
    "Dangling dependency": "依賴指向不存在的項目",
    "Dangling observation": "觀察或證據找不到對應項目",
    "Invalid pending list": "待驗清單格式錯誤或引用不存在的項目",
    "Only replace an active requirement": "只能取代目前有效的需求",
    "No change": "沒有新內容",
    "Stale proposal or missing confirmation": "提案已變更或缺少正確確認碼",
    "Unknown key": "找不到指定項目",
    "Expected --key and --new": "請提供 --key 和 --new",
    "Expected --out and --confirm": "請提供 --out 和 --confirm",
    "Invalid JSON or encoding": "JSON 語法或編碼錯誤",
    "File already exists": "目標檔案已存在",
    "Cannot read or write file": "無法讀寫檔案",
    "Preview only. Memory is unchanged.": "僅預覽，記憶未變更。",
    "Saved a new snapshot.": "已另存新的記憶快照。",
    "Current state loaded.": "已讀取目前狀態。"
}


def run(args):
    state = json.loads(args.source.read_text(encoding="utf-8-sig"),object_pairs_hook=unique_object)
    if args.action == "compact":
        if not args.key:
            raise ValueError("Expected --key")
        result = compact(state,args.key,args.limit)
        if result["over_character_budget"]:
            return result, "Context still at limit. Keep safeguards and narrow the task."
        if result["review_due"]:
            return result, "Review active memory before archiving. No changes made."
        return result, "Read-only handoff."
    if args.action in ("resume","focus"):
        if args.action == "focus":
            if not args.key:
                raise ValueError("Expected --key")
            result, note = focus(state,args.key,args.limit), "Focused state loaded."
        else:
            result, note = resume(state,args.limit), "Current state loaded."
        if result["over_character_budget"]:
            note = "Over budget. Offer a review before archiving."
        return result, note
    if not args.key or not args.new:
        raise ValueError("Expected --key and --new")
    if args.action == "review":
        return review(state,args.key,args.new), "Preview only. Memory is unchanged."
    if not args.out or not args.confirm:
        raise ValueError("Expected --out and --confirm")
    out = apply(state,args.key,args.new,args.confirm)
    result = resume(out,args.limit)
    with args.out.open("x", encoding="utf-8") as f:
        f.write(json.dumps(out, ensure_ascii=False, indent=2))
    return result, "Saved a new snapshot."


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="記憶預覽、另存、重讀 / Preview, save or resume memory")
    p.add_argument("action", choices=["review","apply","resume","focus","compact"])
    p.add_argument("source", type=Path, help="快照 / Snapshot JSON")
    p.add_argument("--lang",choices=["zh-Hant","en"],help="顯示提示 / Add a localized message")
    p.add_argument("--key",help="項目 / Item ID")
    p.add_argument("--new",help="新需求 / New requirement")
    p.add_argument("--confirm",help="確認碼 / Confirmation digest")
    p.add_argument("--out",type=Path,help="新檔 / New file")
    p.add_argument("--limit",type=int,default=2000,help="字元門檻 / Character threshold")
    args = p.parse_args()
    def localize(message):
        return ZH[message] if args.lang == "zh-Hant" else message
    try:
        result, message = run(args)
    except (json.JSONDecodeError, UnicodeError):
        error = "Invalid JSON or encoding"
    except KeyError:
        error = "Unknown key"
    except ValueError as exc:
        error = str(exc) if str(exc) in ZH else "Invalid snapshot"
    except FileExistsError:
        error = "File already exists"
    except OSError:
        error = "Cannot read or write file"
    else:
        if args.lang:
            result["message"] = localize(message)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    print(json.dumps({"error":localize(error)},ensure_ascii=False),file=sys.stderr)
    sys.exit(2)


if __name__ == "__main__":
    main()
