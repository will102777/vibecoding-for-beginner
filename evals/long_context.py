"""Bilingual deterministic replay of structured decisions, not a chat parser."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/vibecoding-for-beginner"
sys.path.insert(0, str(SKILL / "scripts"))
import vibecore as core


def replay(lang):
    en = lang == "en"
    source = SKILL / "assets" / ("home.en.json" if en else "home.json")
    state = json.loads(source.read_text(encoding="utf8"))
    first = core.encode(state)
    old = state["items"]["buttons"]["text"]
    target = "Three buttons" if en else "首頁三顆按鈕"
    # A preview, deferral and a simulated explicit approval in a disposable fixture.
    proposal = core.review(state, "buttons", target)
    assert core.encode(state) == first
    for reply in ("", "continue", "繼續", "稍後"):
        try:
            core.apply(state, "buttons", target, reply)
        except ValueError:
            continue
        raise AssertionError("unexpected write")
    assert core.encode(state) == first
    saved = core.apply(state, "buttons", target, proposal["token"])
    saved["items"]["privacy"] = dict(kind="decision", version=1, status="active",
                                      text="Local only" if en else "只在本機", depends=["profile"])
    for i in range(200):
        text = ("Profile revision " if en else "個人檔案修訂 ") + str(i)
        preview = core.review(saved, "profile", text)
        saved = core.apply(saved, "profile", text, preview["token"])
        if i in (49, 99, 149, 199):
            saved = json.loads(core.encode(saved))
            view = core.compact(saved, "buttons")
            assert view["current"]["items"]["buttons"]["text"] == target
            assert view["current"]["items"]["budget"] == state["items"]["budget"]
            assert view["current"]["actual"] == state["actual"]
    for i in range(300):
        saved["items"]["extra"+str(i)] = dict(saved["items"]["profile"], text=("Side task " if en else "旁支需求 ")+str(i))
    before = core.encode(saved)
    view = core.compact(saved, "buttons")
    assert core.encode(saved) == before
    assert saved["history"][0]["previous"]["text"] == old
    assert saved["history"][0]["evidence"] == state["evidence"]
    assert old not in core.encode(view) and not view["current"]["evidence"]
    assert view["review_ids"] == ["color", "contrast", "privacy"]
    assert view["current"]["pending"] == ["buttons", "color", "contrast", "privacy", "profile"]
    assert view["review_due"] and not view["over_character_budget"]
    assert view["archived"] == 201 and view["omitted"] == 300
    return dict(lang=lang, restarts=4, **{k:view[k] for k in
        ("full_characters","characters","archived","omitted","review_ids","review_due")})


if __name__ == "__main__":
    print(json.dumps([replay(lang) for lang in ("zh-Hant","en")], indent=2))
