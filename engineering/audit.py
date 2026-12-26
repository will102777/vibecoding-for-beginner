"""Read-only development check for VibeGuard's flat Python helpers. No target imports."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent / "skills" / "vibecoding-for-beginner" / "scripts"


def downstream(edges, start):
    seen = {start}
    while True:
        more = {a for a,b in edges if b in seen}
        if more <= seen:
            return sorted(seen - {start})
        seen.update(more)


LANGUAGES = ("zh-Hant", "en")


def translate(messages, lang):
    """Select a translation, accepting plain text from legacy policies."""
    if isinstance(messages, str) and messages.strip():
        return messages
    if not isinstance(messages, dict) or not all(
        isinstance(messages.get(k), str) and messages[k].strip() for k in LANGUAGES
    ):
        raise ValueError("翻譯缺漏 / Missing translation")
    return messages[lang]


def audit(root=SCRIPTS, policy=None, without=None, lang="zh-Hant"):
    if lang not in LANGUAGES:
        raise ValueError("語言不支援 / Unsupported language")
    if policy is None:
        policy = json.loads((HERE/"modules.json").read_text(encoding="utf-8"))
    if without is not None and without not in policy:
        raise ValueError({"zh-Hant":"未知模組", "en":"Unknown module"}[lang])
    if not policy or not root.is_dir() or root.is_symlink():
        raise ValueError("缺少規則或路徑不支援 / Missing rules or unsupported script root")
    issues, edges, fingerprints = [], {}, {}
    def flag(code, module, line=0, target=""):
        issues.append(dict(code=code, module=module, line=line, target=target))

    for name, rule in policy.items():
        for field in ("goal", "fallback"):
            translate(rule[field], lang)
        if not isinstance(rule["allowed"],list):
            raise ValueError("模組規則不完整 / Incomplete policy for " + name)
        for dest in rule["allowed"]:
            if dest not in policy:
                flag("UNKNOWN_RULE", name, target=dest)
    files = {}
    for path in sorted(root.rglob("*.py")):
        if path.parent != root or path.is_symlink():
            flag("UNSCANNED",path.relative_to(root).as_posix())
        else:
            files[path.stem] = path
    names = set(policy) | set(files)
    for name in sorted(set(policy)-set(files)):
        flag("MISSING",name)
    for name, path in files.items():
        if name not in policy:
            flag("UNREGISTERED",name)
        raw = path.read_bytes()
        fingerprints[name] = hashlib.sha256(raw).hexdigest()
        try:
            tree = ast.parse(raw,filename=path.name)
        except SyntaxError as exc:
            flag("SYNTAX",name,exc.lineno)
            continue
        for node in ast.walk(tree):
            if isinstance(node,ast.Import):
                targets = [a.name for a in node.names]
            elif isinstance(node,ast.ImportFrom):
                targets = [node.module] if node.module else [a.name for a in node.names]
                if node.level:
                    flag("RELATIVE_REVIEW",name,node.lineno)
            elif isinstance(node,ast.Call) and (getattr(node.func,"id","")=="__import__" or
                                                getattr(node.func,"attr","")=="import_module"):
                flag("DYNAMIC_REVIEW",name,node.lineno)
                continue
            else:
                continue
            for target in targets:
                dest = target.split(".")[0]
                if dest not in names:
                    if dest not in sys.stdlib_module_names:
                        flag("EXTERNAL_REVIEW",name,node.lineno,target)
                    continue
                edges.setdefault((name,dest),node.lineno)
                if dest not in policy.get(name,{}).get("allowed",[]):
                    flag("FORBIDDEN",name,node.lineno,dest)
    for a,b in sorted(edges):
        if a==b or b in downstream(edges,a):
            flag("CYCLE",a,edges[a,b],b)
    scope = {"zh-Hant":"僅檢查同層 Python 工具的匯入關係", "en":"flat Python helper imports only"}
    result = dict(status="review" if issues else "clear", scope=scope[lang],
                  modules=fingerprints, policy_sha256=hashlib.sha256(json.dumps(policy,sort_keys=True).encode()).hexdigest(),
                  edges=[dict(source=a,target=b,line=edges[a,b]) for a,b in sorted(edges)], issues=issues)
    missing = sorted(set(policy)-set(files))
    if without or missing:
        seeds = set(missing)
        if without:
            seeds.add(without)
        impacted = set(seeds)
        for m in seeds:
            impacted.update(downstream(edges,m))
        result["impact"] = dict(simulated=without, missing=missing,
            affected=sorted(impacted), unaffected_by_known_imports=sorted(set(files)-impacted),
            manual_options={k:translate(policy[k]["fallback"],lang) for k in sorted(impacted) if k in policy})
    return result


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--lang", choices=LANGUAGES, default="zh-Hant",
                        help="備案語言 / Advice language (default zh-Hant)")
    parser.add_argument("--without", help="預演移除，不改檔 / Simulate removal without changing files")
    opts = parser.parse_args()
    try:
        report = audit(without=opts.without, lang=opts.lang)
    except (ValueError, TypeError, KeyError, AttributeError, OSError) as exc:
        print(json.dumps(dict(status="unavailable",reason=str(exc)),ensure_ascii=False))
        sys.exit(2)
    print(json.dumps(report,ensure_ascii=False,indent=2))
    sys.exit(int(report["status"]!="clear"))
