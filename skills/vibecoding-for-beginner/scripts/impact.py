"""Read-only impact preview for an explicit inventory. Never execute inspected code."""
import argparse
import ast
from collections import defaultdict, deque
import json
from pathlib import Path
import re
import sys
import vibecore as core


def require(ok):
    if not ok:
        raise ValueError("Invalid impact map")


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=core.unique_object)


def checked_path(root, name):
    require(isinstance(name, str) and name and ":" not in name and chr(92) not in name)
    path = root
    for part in name.split("/"):
        require(part not in ("", ".", "..") and part == part.rstrip(" ."))
        path = path / part
        require(not path.is_symlink() and not getattr(path, "is_junction", lambda: False)())
    require(path.resolve().is_relative_to(root))
    return path


def preview(root, spec, start, state=None, key=None, new=None, lang="zh-Hant"):
    root = Path(root).resolve(strict=True)
    require(root.is_dir() and set(spec) == {"files", "flows", "protected"})
    files = spec["files"]
    require(core.ids(files) and start in files and core.ids(spec["protected"]))
    require(set(spec["protected"]) <= set(files) and isinstance(spec["flows"], list))
    paths = {name:checked_path(root, name) for name in files}
    edges = defaultdict(list)
    gaps = []
    modules = defaultdict(list)
    for name, path in paths.items():
        if path.suffix == ".py":
            modules[path.stem].append(name)
    for flow in spec["flows"]:
        require(isinstance(flow, list) and len(flow)==3 and all(isinstance(x,str) and x.strip() for x in flow))
        source, consumer, field = flow
        require(source in paths and consumer in paths)
        edges[source].append(dict(target=consumer, kind="declared", field=field))

    def link(target, name, line, kind):
        matches = modules.get(target, [])
        if len(matches)>1:
            gaps.append(dict(file=name, line=line, reason="ambiguous"))
        elif matches and matches[0]!=name:
            edges[matches[0]].append(dict(target=name, kind=kind, line=line))

    for name, path in paths.items():
        if not path.is_file():
            gaps.append(dict(file=name, reason="missing"))
            continue
        if path.suffix not in (".md", ".py"):
            continue
        try:
            text = path.read_text(encoding="utf-8-sig")
            if path.suffix == ".md":
                for i, line in enumerate(text.splitlines(), 1):
                    for ref in re.finditer(r"(?<![\w.-])([\w-]+)\.py(?![\w.-])", line):
                        link(ref[1], name, i, "mention")
                continue
            tree = ast.parse(text)
        except (OSError, SyntaxError, UnicodeError, RecursionError):
            gaps.append(dict(file=name, reason="unreadable"))
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports = [item.name for item in node.names]
            elif isinstance(node, ast.ImportFrom):
                if node.level:
                    gaps.append(dict(file=name, line=node.lineno, reason="relative"))
                    continue
                imports = [node.module]
            elif isinstance(node, ast.Call) and (getattr(node.func,"id","") in ("__import__", "import_module")
                                                or getattr(node.func,"attr","")=="import_module"):
                gaps.append(dict(file=name, line=node.lineno, reason="dynamic"))
                continue
            else:
                continue
            for module in imports:
                if "." in module:
                    if module.split(".")[0] in sys.stdlib_module_names and module.split(".")[0] not in modules:
                        continue
                    gaps.append(dict(file=name, line=node.lineno, reason="qualified"))
                else:
                    link(module, name, node.lineno, "import")

    routes = {start:[start]}
    queue = deque([start])
    evidence = []
    while queue:
        source = queue.popleft()
        for edge in edges[source]:
            target = edge["target"]
            evidence.append(dict(source=source, **edge))
            if target not in routes:
                routes[target] = routes[source] + [target]
                queue.append(target)
    memory = None
    if state is not None:
        require(key and new)
        proposal = core.review(state, key, new)
        memory = {k:v for k,v in proposal.items() if k!="token"}
        memory["actual"] = state["actual"].get(key)
        memory["archived_versions"] = sum(1 for h in state["history"]
            if isinstance(h["proposal"],dict) and h["proposal"].get("key")==key)
    else:
        require(key is None and new is None)
    note = ("只列指定範圍的候選影響。引用和手填資料流須驗證，未列出仍可能受影響。不得據此修改。"
            if lang=="zh-Hant" else
            "Candidates within the inventory only. Verify references and declared flows. Unlisted effects remain possible. No edit approval.")
    return dict(start=start, candidates=list(routes)[1:], routes=routes, evidence=evidence,
                protected=spec["protected"], protected_hits=sorted(set(routes)&set(spec["protected"])),
                gaps=gaps, memory=memory, note=note)


def main():
    parser = argparse.ArgumentParser(description="唯讀影響預演 / Read-only impact preview")
    parser.add_argument("map", type=Path)
    parser.add_argument("--start", required=True)
    parser.add_argument("--snapshot", type=Path)
    parser.add_argument("--key")
    parser.add_argument("--new")
    parser.add_argument("--lang", choices=("zh-Hant","en"), default="zh-Hant")
    a = parser.parse_args()
    try:
        result = preview(a.map.parent, load(a.map), a.start, load(a.snapshot) if a.snapshot else None,
                         a.key, a.new, a.lang)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 1 if result["gaps"] else 0
    except (ValueError, KeyError, TypeError, OSError, RuntimeError, AttributeError):
        msg = ("請核對清單、相對路徑、快照與取代參數。未修改檔案。" if a.lang=="zh-Hant"
               else "Check inventory, local paths, snapshot and replacement arguments. No files changed.")
        print(json.dumps({"error":msg}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    sys.exit(main())
