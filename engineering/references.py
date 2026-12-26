"""Trace local Markdown links and explicit command examples to shipped Python scripts."""
import json
from pathlib import Path
import re
from audit import SCRIPTS, audit

SKILL = SCRIPTS.parent
PATTERN = re.compile(r"(?<![\w.-])(?:scripts/)?([\w-]+)\.py(?![\w.-])")


def trace(folder=SKILL, without=None):
    metadata = audit(root=folder/"scripts", without=without)
    hits = []
    for page in sorted(folder.rglob("*.md")):
        for number, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
            for m in PATTERN.finditer(line.replace(chr(92),"/")):
                tool = m[1]
                exists = (folder/"scripts"/(tool+".py")).is_file()
                if without and tool not in metadata["impact"]["affected"] and exists:
                    continue
                hits.append(dict(page=page.relative_to(folder).as_posix(),line=number,
                                 script=tool,exists=exists))
    return dict(references=hits, architecture=metadata["status"],
                missing=sorted({h["script"] for h in hits if not h["exists"]}))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--without",help="預演移除 / Preview removal")
    result = trace(without=parser.parse_args().without)
    print(json.dumps(result,indent=2))
    raise SystemExit(int(bool(result["missing"]) or result["architecture"]!="clear"))
