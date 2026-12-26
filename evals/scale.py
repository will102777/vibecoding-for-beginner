"""Exercise an isolated package copy and a labeled 1,000-file dependency fixture."""
from pathlib import Path
from hashlib import sha256
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter
import json
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/"skills/vibecoding-for-beginner"


def digest(folder):
    return {p.relative_to(folder).as_posix():sha256(p.read_bytes()).hexdigest()
            for p in folder.rglob("*") if p.is_file()}


def run(folder):
    copy = folder/"skill"
    shutil.copytree(SOURCE,copy,ignore=shutil.ignore_patterns("__pycache__"))
    sys.path.insert(0,str(copy/"scripts"))
    import impact
    import dashboard
    import vibecore
    from progress import workflow

    for filename in ("STATUS.json","STATUS-memory.json"):
        shutil.copyfile(ROOT/filename,folder/filename)
    spec = dict(files=[],flows=[],protected=["view0.html"])
    for i in range(200):
        files={f"model{i}.py":f"value = {i}", f"ui{i}.py":f"import model{i}",
               f"test{i}.py":f"from ui{i} import show", f"help{i}.md":f"Run ui{i}.py",
               f"view{i}.html":"<main></main>"}
        for file,content in files.items():
            (folder/file).write_text(content,encoding="utf8")
        spec["files"].extend(files)
        spec["flows"].append([f"ui{i}.py",f"view{i}.html","value"])
    before=digest(folder)
    results = []
    for name,flows in (("static",[]),("declared",spec["flows"])):
        times=[]
        missed=extra=0
        for i in (0,19,96,174,199):
            start=perf_counter()
            r=impact.preview(folder,dict(spec,flows=flows),f"model{i}.py")
            times.append((perf_counter()-start)*1000)
            expected={f"ui{i}.py",f"test{i}.py",f"help{i}.md",f"view{i}.html"}
            missed+=len(expected-set(r["candidates"]))
            extra+=len(set(r["candidates"])-expected)
            assert not r["gaps"]
            assert bool(r["protected_hits"]) == bool(flows and i==0)
        results.append(dict(mode=name,median_ms=round(median(times),1),missed=missed,extra=extra))
    assert [x["missed"] for x in results]==[5,0] and not any(x["extra"] for x in results)
    for lang,suffix in (("zh-Hant",""),("en",".en")):
        state=workflow.load(copy/"assets"/("home"+suffix+".json"))
        new="Three" if suffix else "三顆"
        r=impact.preview(folder,spec,"model0.py",state,"buttons",new,lang)
        assert r["memory"]["review"]==["color","contrast"]
        approved=vibecore.review(state,"buttons",new)
        changed=vibecore.apply(state,"buttons",new,approved["token"])
        assert vibecore.compact(changed,"buttons")["review_ids"]==["color","contrast"]
        assert workflow.navigate(changed)[0]=="decide"
    assert "VIBEGUARD" in dashboard.document(dashboard.pages(folder/"STATUS.json",folder/"STATUS-memory.json"))
    assert before==digest(folder)
    return dict(files=len(spec["files"]),cases=5,labeled_targets=20,results=results,changed_files=0)


if __name__=="__main__":
    with TemporaryDirectory() as tmp:
        print(json.dumps(run(Path(tmp)),indent=2))
