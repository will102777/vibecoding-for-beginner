"""Create a bilingual independent navigation exercise with synthetic records."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"skills/vibecoding-for-beginner/scripts"))
import dashboard
from progress import report


def pair(zh,en):
    return {"zh-Hant":zh,"en":en}


def stage(key, title, label, action, done):
    task = dict(id=key, module=pair("預約","Booking"), title=label, action=action,
                status="done" if done else "open", revision="A")
    if done:
        task.update(verified_for="A",proof=pair("範例 A 已核對","Sample A checked"))
    return dict(id=key[1:],title=title,tasks=[task])


data = dict(project="Studio",version="Studio A",current="T02",priority=["T03"],metrics=[],
            result=pair("預約成功後，確認畫面會顯示日期與時間。","Booking confirmations show date and time."),
            impact=pair("影響預約確認頁。","Affects booking confirmation."),
            limits=pair("尚未確認取消後能否重新預約。","Rebooking after cancellation remains untested."),
            stages=[
                stage("T01",pair("選時段","Select time"),pair("可用時段","Available slots"),pair("檢查時段","Check slots"),True),
                stage("T02",pair("確認預約","Confirmation"),pair("日期與時間","Date and time"),pair("核對日期","Verify date"),True),
                stage("T03",pair("取消預約","Cancellation"),pair("釋出時段","Free a slot"),
                      pair("取消一筆示範預約，檢查該時段能否重新預約。","Cancel a sample booking and check that the slot can be booked again."),False)])


def task(en):
    if en:
        return "Navigation study · Without help, identify the current stage, what is finished, what remains and one next check. Say where you looked. No personal data."
    return "新手試用 · 請獨立指出目前階段、哪些工作已完成、哪些還沒完成，以及接下來要做的一項檢查。說明你從哪裡看出來，不需提供個資。"


if __name__=="__main__":
    html=""
    for lang in ("zh-Hant","en"):
        en=lang=="en"
        page=dashboard.render(report(data,lang=lang),en)
        start=page.index(">")+1
        html+=page[:start]+"<aside>"+task(en)+"</aside>"+page[start:]
    (ROOT/"TRY.html").write_text(dashboard.document(html),encoding="utf8")
