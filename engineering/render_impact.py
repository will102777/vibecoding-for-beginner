"""Build an offline viewer from the two P3 reports."""
from pathlib import Path
from html import escape
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def panel(lang, suffix):
    data = json.loads((ROOT / ("engineering/impact"+suffix+".json")).read_text(encoding="utf8"))
    def t(zh,en):
        return en if suffix else zh
    links = {(e["source"],e["target"]):e for e in data["evidence"]}
    kinds = {"mention":t("文件提及","Mention"),"import":t("程式匯入","Import"),"declared":t("手填關係","Declared")}
    parts = []
    for name in sorted(data["candidates"], key=lambda n:(n!="STATUS.html",len(data["routes"][n]),n)):
        route = data["routes"][name]
        lines = []
        for a,b in zip(route,route[1:]):
            e = links[a,b]
            label = kinds[e["kind"]]
            detail = e.get("field") or t("第 "+str(e.get("line"))+" 行","line "+str(e.get("line")))
            lines.append(f'<li><b>{escape(b)}</b><small>{label} · {escape(detail)}</small></li>')
        opened = " open" if name=="STATUS.html" else ""
        parts.append(f'<details{opened}><summary>{escape(name)} <i>{len(lines)} {t("步","steps")}</i></summary>'
                     f'<ol><li>{escape(route[0])}</li>{"".join(lines)}</ol></details>')
    hidden = " hidden" if suffix else ""
    return f"""<section lang="{lang}"{hidden}><h1>{t("修改記憶核心會影響哪裡？","What depends on the memory core?")}</h1>
    <p>{t("起點","Start")} · {escape(data["start"])}</p>
    <aside><strong>{len(parts)}</strong> {t("個候選檔案，點開查看最短路徑","candidate files. Expand to inspect a shortest route.")}</aside>
    <p>{escape(data["note"])}</p><p>{t("保護清單","Protected")} · {escape(", ".join(data["protected"]))}</p>
    {"".join(parts)}</section>"""


if __name__ == "__main__":
    if sys.argv[1:] == ["--refresh"]:
        scripts = "skills/vibecoding-for-beginner/scripts/"
        for lang, suffix in (("zh-Hant",""),("en",".en")):
            data = subprocess.check_output([sys.executable,"-B",scripts+"impact.py","impact.json",
                    "--start",scripts+"vibecore.py","--lang",lang], cwd=ROOT)
            (ROOT / ("engineering/impact"+suffix+".json")).write_bytes(data)
    html = """<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>VibeGuard · P3</title><style>
body{margin:0 auto;padding:28px 5%;max-width:900px;color:#103f34;background:#f7f6ef;font:16px/1.55 system-ui;overflow-wrap:anywhere}
header{display:flex;justify-content:space-between;align-items:center;letter-spacing:.1em;font-weight:bold}
button,aside{background:#134b3c;color:white;border:0;padding:10px 18px;border-radius:12px}
button,summary{cursor:pointer;font-weight:600}h1{font-size:clamp(26px,5vw,42px);line-height:1.15}
strong{font-size:32px;color:#f9df99;vertical-align:middle;margin-right:6px}details{padding:14px;margin:10px 0;background:white;border-radius:12px}
details[open]{outline:2px solid #47836e}small,i{display:block;color:#526861;font-weight:400;font-style:normal}li{padding:6px}
ol{border-left:2px solid #c7dbd2;margin-left:8px;padding-left:30px}
</style><header>VIBEGUARD · P3<button>English</button></header>""" + panel("zh-Hant","")+panel("en",".en")+"""
<script>document.querySelector("button").onclick=function(){const a=document.querySelector("section:not([hidden])"),b=document.querySelector("section[hidden]");const rows=a.querySelectorAll("details");b.querySelectorAll("details").forEach((r,i)=>r.open=rows[i].open);a.hidden=true;b.hidden=false;document.documentElement.lang=b.lang;this.textContent=b.lang==="en"?"繁體中文":"English"}</script></html>"""
    (ROOT/"IMPACT.html").write_text(html, encoding="utf8")
