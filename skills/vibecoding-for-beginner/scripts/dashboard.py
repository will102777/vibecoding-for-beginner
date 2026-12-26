"""Bilingual snapshots and an opt-in read-only loopback dashboard."""
import argparse
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import secrets
import sys
import progress

def render(r,en,live=False):
    def tr(zh,eng):
        return eng if en else zh
    def val(s):
        return escape(str(s))
    head=tr("本輪","Task"),tr("階段","Stage"),tr("全案","Project")
    chips=''.join(f'<b class="{"done" if r[key+"_done"] else "open"}">{label} · {tr("已完成","Done") if r[key+"_done"] else tr("未完成","Open")}</b>' for label,key in zip(head,["task","stage","project"]))
    lines=[]
    for s in r["stages"]:
        here=s["id"]==r["position"][0]
        lines.append(f'<details data-stage="{val(s['id'])}" {"open class=current" if here else ""}><summary><strong>{val(s["id"])}</strong> {val(s["title"])} <i>{val(s["label"])}</i></summary>')
        for item in s["tasks"]:
            lines.append(f'<article><small>{val(item["id"])} · {val(item["module"])} · {val(item["label"])}</small><h3>{val(item["title"])}</h3>{val(item["proof"] or tr("待核對","Unverified"))}<br>{val(item["action"])}</article>')
        lines.append('</details>')
    delta=''.join(f'<p>{val(m["name"])} <strong>{m["current"]}</strong><br>{tr("較前版","Previous")} {m["vs_previous"]:+d}　{tr("較起點","Baseline")} {m["vs_baseline"]:+d}</p>' for m in r["metrics"])
    return f"""<section lang="{'en' if en else 'zh-Hant'}" {'hidden' if en else ''}>
<small>{tr('同步進度','Live progress') if live else tr('全局進度快照','Project snapshot')} · {val(r['version'])}</small>
<h1>{val(' / '.join(r['position'][:2]))}</h1>
<h2>{val(r['position'][2])} / {val(r['task'])}</h2>
<nav>{chips}</nav>
<p>{val(r['result']) if r['task_done'] else tr('目前任務尚未驗收，請核對最新證據。','Current task unverified. Check the latest evidence.')}</p>
<div class="grid"><div><h2>{tr('全局地圖 · 點開查看','Roadmap · Expand to inspect')}</h2>{''.join(lines)}</div>
<div><aside><small>{tr('建議下一步','Next recommendation')} · {val(r['next_id'] or '—')}</small>
<h2>{val(r['action'])}</h2><p>{tr('需要你的決定','Decision needed') if r['decision_required'] else tr('目前不需要你做決定','No decision needed right now')}</p></aside>
<h2>{tr("驗證與比較","Checks and comparison")}</h2>{delta}<p>{val(r['proof'] or '')}</p>
<h2>{tr('影響與限制','Impact and limits')}</h2><p>{val(r['impact'])}</p><p>{val(r['limits'])}</p>
</div></div></section>"""


STYLE = """<style>*{box-sizing:border-box}body{background:#f6f4eb;color:#143c34;font:16px/1.65 system-ui;margin:0}main{margin:auto;max-width:1050px;padding:30px 5% 60px}header,nav{display:flex;gap:10px;align-items:center;flex-wrap:wrap}header{justify-content:space-between;border-bottom:1px solid #b7c8bf;margin-bottom:32px;padding-bottom:18px;letter-spacing:.09em}h1{font-size:clamp(30px,5vw,46px);line-height:1.2;margin:10px 0}h2{font-size:20px;margin:22px 0 12px}h3{margin:4px 0}b{background:#f8e4ca;color:#6a3413}button{border-radius:10px;padding:6px 12px;background:#e4e6de;font-size:15px}b.done,button{background:#17483c;color:white}button{cursor:pointer;border:0}small{font-weight:700;letter-spacing:.06em}.grid{display:grid;grid-template-columns:1.45fr 1fr;gap:32px}.grid>div{min-width:0;overflow-wrap:anywhere}details{background:white;border-radius:12px;margin:8px 0;padding:14px}summary{cursor:pointer}i{float:right;font-size:13px;font-style:normal;color:#52645e}article{border-top:1px solid #d7ddd0;margin-top:12px;padding-top:10px;font-size:14px}aside{margin-top:20px;background:#153f38;color:white;padding:22px;border-radius:18px}aside small{color:#ffdc91}aside h2{margin:6px 0}aside p{margin-bottom:0}.current{border:2px solid #37896e;background:#e9f6ef}strong{color:#167863;margin-right:5px}a{color:#145541}@media(max-width:720px){.grid{display:flex;flex-direction:column-reverse;gap:0}i{float:none;display:block}}
body{overflow-wrap:anywhere}b{padding:6px 12px;border-radius:9px}
#health{font-size:14px;font-weight:600;padding:8px 0}#health[data-bad="true"]{color:#943207}
footer{display:flex;flex-wrap:wrap;gap:24px;margin-top:20px}</style>"""
SCRIPT = """
let english = false, last = null;
const main = document.querySelector('#content'), button = document.querySelector('#lang'),
      health = document.querySelector('#health');
function selectLanguage(){
  document.documentElement.lang = english ? 'en' : 'zh-Hant';
  button.textContent = english ? '繁體中文' : 'English';
  main.querySelectorAll('section').forEach(s=>s.hidden = (s.lang==='en')!==english);
  if(health.dataset.bad==='true') unavailable();
  else if(document.body.dataset.live==='yes') healthy();
}
function states(){
  return new Map([...main.querySelectorAll('section:not([hidden]) details')].map(d=>[d.dataset.stage,d.open]));
}
function restore(saved){
  main.querySelectorAll('details').forEach(d=>{if(saved.has(d.dataset.stage))d.open=saved.get(d.dataset.stage)});
}
button.onclick=()=>{const saved=states();english=!english;selectLanguage();restore(saved)};
function unavailable(){
  main.hidden=true;
  health.dataset.bad='true';
  health.textContent=english?'Sync interrupted. Completion unknown. Check the local process and both files. Retrying…':'同步中斷，完成狀態未知。請核對本機程序與兩份檔案，正在重試…';
}
function healthy(){
  main.hidden=false;
  health.dataset.bad='false';
  health.textContent=(english?'Local sync · checked ':'本機同步 · 已核對 ')+new Date().toLocaleTimeString();
}
async function poll(){
  try{
    const r=await fetch(location.pathname+'/data',{cache:'no-store',signal:AbortSignal.timeout(4500)});
    if(!r.ok)throw Error();
    const value=await r.json();
    if(last!==value.pages){
      const saved=states();
      main.innerHTML=value.pages;
      restore(saved);
      last=value.pages;
    }
    healthy();selectLanguage();
  }catch{unavailable()}
  finally{setTimeout(poll,2000)}
}
if(location.protocol==='http:' && document.body.dataset.live==='yes')poll();
"""


def pages(roadmap, snapshot, live=False):
    paths = (roadmap,snapshot)
    def stamp():
        return [(info.st_ino,info.st_size,info.st_mtime_ns) for info in (p.stat() for p in paths)]
    before = stamp()
    data, memory = [progress.workflow.load(path) for path in paths]
    if before != stamp() or memory is None:
        raise ValueError("Inconsistent inputs")
    content = ''.join(render(progress.report(data, memory, lang),lang=="en",live) for lang in progress.LANGS)
    content.encode("utf8")
    return content


def document(content="", live=False, links=False):
    footer = ('<footer><a href="PROGRESS.md">改善紀錄 / Changes</a>'
              '<a href="IMPACT.html">影響圖 / Impact</a></footer>') if links else ''
    return f"""<!doctype html><html lang="zh-Hant"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>VibeGuard · Progress</title>
{STYLE}<body data-live="{'yes' if live else 'no'}"><main>
<header><strong>VIBEGUARD / 2.0</strong><button id="lang">English</button></header>
<div id="health" role="status"></div><div id="content">{content}</div>{footer}</main>
<script>{SCRIPT}</script></body></html>"""


def server(roadmap, snapshot):
    route = "/" + secrets.token_urlsafe(24)

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def reply(self, status, mime, text):
            body = text.encode("utf8")
            self.send_response(status)
            self.send_header("Content-Type", mime+"; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control","no-store")
            self.send_header("Referrer-Policy","no-referrer")
            self.send_header("X-Content-Type-Options","nosniff")
            self.send_header("Content-Security-Policy",
                             "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.headers.get("Host") != "127.0.0.1:"+str(self.server.server_port):
                return self.reply(403,"text/plain","")
            if self.path == route:
                return self.reply(200,"text/html",document(live=True))
            if self.path != route+"/data":
                return self.reply(404,"text/plain","")
            try:
                content = pages(roadmap,snapshot,True)
            except progress.INPUT_ERRORS:
                return self.reply(503,"application/json","{}")
            self.reply(200,"application/json",json.dumps(dict(pages=content),ensure_ascii=False))

    httpd = ThreadingHTTPServer(("127.0.0.1",0), Handler)
    return httpd, route


def main():
    parser = argparse.ArgumentParser(description="專案地圖 / Project dashboard")
    parser.add_argument("roadmap",type=Path)
    parser.add_argument("--snapshot",required=True,type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--out", type=Path)
    mode.add_argument("--live", action="store_true")
    a = parser.parse_args()
    if a.out:
        html = document(pages(a.roadmap,a.snapshot))
        with a.out.open("x",encoding="utf8") as f:
            f.write(html)
        return
    httpd,route=server(a.roadmap,a.snapshot)
    with httpd:
        print(f"http://127.0.0.1:{httpd.server_port}{route}",flush=True)
        print("停止 / Stop: Ctrl+C",flush=True)
        httpd.serve_forever()


if __name__=="__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
    except progress.INPUT_ERRORS:
        sys.exit("請核對兩個來源與新檔路徑 / Check both inputs and the unused output path.")
