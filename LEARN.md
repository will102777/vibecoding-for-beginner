# VibeGuard 2.0 ｜ 一次學一件事 · Learn by building

**第 1、2 課概念已確認。第 3 課工具已完成，練習待你試。**  
**Lessons 1 and 2 concepts checked. Lesson 3 is implemented. Try the exercise below.**

[繁中示範](start.html) · [English demo](start.html#en) · [改善紀錄 / Progress](PROGRESS.md)

在本機用瀏覽器開啟 start.html。每次只做一小段，預留幾分鐘自己試。時間是學習建議，無法預測帳戶額度。  
Open start.html locally in a browser. Finish one small change at a time and leave a few minutes for practice. Time estimates describe study time, not account usage.

## 01　翻譯文字，保留決定 · Change language, keep the decision

**5 分鐘 / 5 minutes**　按「確認整理」，再切 English。你應該看到 “Three requested, one implemented”。切回繁中，按「模擬換對話」，你仍要確認顏色。這是前端模擬，重新整理會重置，不寫入檔案。  
Choose “Confirm memory update”, switch to 繁體中文 and back, then simulate a new chat. The app should still ask about colors. This front-end simulation resets on refresh and writes no files.

**10 分鐘 / 10 minutes**　打開 start.html 的原始碼，搜尋下面三個名稱。  
Open the source of start.html and find these three names.

| 名稱 / Name | 作用 | Role |
|---|---|---|
| stage | 使用者已走到哪一步，例如 accepted | Current workflow state, such as accepted |
| locale | 要顯示哪種語言，zh-Hant 或 en | Display language, zh-Hant or en |
| render() | 依照狀態讀取翻譯表並重畫文字 | Look up translated text for the current state and redraw |

```js
const [heading, body, choices] = flow[stage]
const t = messages[locale]
document.getElementById('title').textContent = t[heading]
```

這是簡化版。第一行由目前狀態取得標題代號，第二行找到對應語言的字典，第三行顯示翻譯。切語言只改 locale，按確認才會把 stage 設為 accepted。這種把文字和邏輯分開的設計叫國際化（i18n）。  
Simplified code. The state selects a heading key. The locale selects a dictionary. The last line displays its translation. Changing locale leaves the workflow untouched. This separation supports internationalization (i18n).

**5 分鐘 / 5 minutes**　先預測，後操作。按「只說繼續」，切換到英文。此時可以把三顆按鈕算成已同意嗎？哪一個變數能證明你的答案？  
Predict first. Choose “Just say continue”, then switch languages. Is the three-button proposal approved? Which variable tells you?

<details><summary>做完再看 / Check after trying</summary>

stage 仍為 waiting。locale 只決定顯示用語。切換語言不能造成新的核可。  
stage is still waiting. locale controls display text only. Changing language cannot grant approval.
</details>

## 02　用 Python 字典挑出備案 · Look up advice in Python

[繁中報告](engineering/report.json) · [English report](engineering/report.en.json) · [字典資料 / Data](engineering/modules.json) · [程式 / Code](engineering/audit.py)

**先觀察 / Observe**　翻到兩份報告底部。affected 列出模擬拿掉的工具和連帶受影響的工具。manual_options 以模組名稱對應人工備案。兩份名單相同，只有說明文字不同。  
Compare the bottom of the two reports. affected includes the simulated removal and its dependents. manual_options maps each module name to manual advice. The IDs stay the same.

**動手寫 / Try it**　下面是去掉錯誤檢查的教學版，可在 Python 執行。  
This teaching example omits validation. Try it in Python.

```python
advice = {
    "zh-Hant": "手動核對版本",
    "en": "Check the revision manually"
}

def translate(messages, lang):
    return messages[lang]

print(translate(advice, "en"))
```

- 字典 dict 把鍵 key 配到值 value。這裡的 "en" 是鍵，英文句子是值。  
  A dictionary maps keys to values. The key "en" selects the English sentence.
- def 定義函式。呼叫時 advice 傳給 messages，"en" 傳給 lang。名稱可以不同，位置決定這次怎麼配對。  
  def defines a function. In this positional call, advice becomes messages and "en" becomes lang.
- return 把找到的字串交回去；print 才把它顯示出來。  
  return hands back the string. print displays it.

**對照實作 / Real code**　搜尋 audit.py 裡的 translate。實作還接受舊版純文字，並檢查新版字典是否缺翻譯。命令列的 --lang en 會把 en 傳給函式。這裡使用已寫好的對照表，不需要呼叫 LLM。  
Find translate in audit.py. It accepts old plain-text entries and validates both languages for new dictionaries. The CLI passes the selected language to the function. No model call is needed.

在專案根目錄重跑，兩次都是預演，不改檔。Run from the project root. Both previews are read-only.

```powershell
python -B engineering/audit.py --without git_context --lang zh-Hant
python -B engineering/audit.py --without git_context --lang en
```

**練習 / Exercise**　先不執行。把最後一行改成 print(translate(advice, "zh-Hant"))，你預測會印出什麼？如果換成 messages["lang"]，它會找哪一個鍵？  
Predict the output with "zh-Hant". What key would messages["lang"] look up instead of messages[lang]?

## 03　JSON 與資料驗證 · Reading and validating JSON

[中文範例](examples/home.json) · [English sample](examples/home.en.json) · [格式規則 / Schema](examples/state.schema.json) · [程式 / Code](skills/vibecoding-for-beginner/scripts/vibecore.py)

**先讀懂一筆資料 / Read a record**  
JSON 是可以存進檔案的文字格式。Python 用 json.loads 把 JSON 文字讀成資料，json.dumps 則把資料轉回 JSON 文字。下面節錄一筆需求，並非完整快照。  
JSON is a text format. Python parses it with json.loads and serializes data with json.dumps. This example is a single requirement, not a full snapshot.

```python
import json
raw = '{"text":"首頁一顆新增按鈕","version":1,"depends":[]}'
row = json.loads(raw)
print(row["version"])
row["version"] += 1
print(json.dumps(row, ensure_ascii=False))
```

這只改變程式中的資料，不會改寫檔案。version 表示第幾版，與按鈕數量無關。實際工具會在確認需求變更後同步更新 text 和 version，保留 actual 的觀察。  
This snippet only changes in-memory data. Version counts revisions, not buttons. After confirmation the real tool updates text and version while preserving the observed implementation in actual.

| 層次 / Check | 案例 / Example | 判斷 / Result |
|---|---|---|
| 語法 / Syntax | `{"version":1,}` | 尾端逗號，解析失敗 / Trailing comma fails parsing |
| 格式 / Type | `"version":"1"` | 正整數欄位收到文字 / String where an integer is required |
| 關係 / Reference | `"depends":["missing"]` | 查不到該 ID / The referenced item must exist |
| 事實 / Reality | `"text":"Three buttons"` | 要看實際畫面與測試 / Inspect the UI and test it |

**唯讀練習 / Read-only practice**　從專案根目錄執行，同一份中文資料搭配兩種語言。Run from the project root with the same source.

```powershell
$tool = 'skills/vibecoding-for-beginner/scripts/vibecore.py'
python -B $tool review examples/home.json --key buttons --new "新增、搜尋、設定" --lang zh-Hant
python -B $tool review examples/home.json --key buttons --new "新增、搜尋、設定" --lang en
```

兩份輸出只有 message 不同。獨立英文範例包含不同原文，預期有不同的確認碼。CLI 只用內建檢查；examples/verify.py 另用 jsonschema 驗證。  
Only message changes. The separate English sample has different source text, so its digest differs. The CLI uses built-in checks. The optional examples/verify.py also uses jsonschema.

**換你試 / Your turn**　版本 1 的一顆按鈕需求改成三顆，第一次套用後 version 是多少？若輸入 `"version":true`，是 JSON 語法出錯，還是版本欄位的型別不符合？  
After one accepted change from one button to three, what is the new revision if it started at 1? Does `"version":true` fail JSON parsing or type validation?

## 小課順序 · One checkpoint per lesson

| 課 / Lesson | 學什麼、做什麼 / Build | 何時可以停 / Done when |
|---|---|---|
| 01 | 國際化與狀態 / Localize the demo | 五個狀態切語言不跳步 / All five states survive switching |
| 02 | Python 字典、參數 / Bilingual audit messages | 同一移除預演，受影響名單相同 / Same impact IDs in both languages |
| 03 | JSON 與資料驗證 / Localize memory CLI and sample inputs | 相同決策得到相同狀態 / Same transition and preserved user data |
| 04 | Markdown 相對連結 / Pair guides and roadmaps | 從兩個入口都找得到重跑方法 / Both routes reach rerun instructions |
| 05 | 版本與證據 / Localize historical reports, release checks and contributor docs | 數字、例外和版本對齊 / Matching figures, caveats and versions |
| 06 | 自動檢查 / Audit language coverage | 刻意漏翻時測試失敗 / A missing translation fails a check |
| 07 | AST 與文件引用 / Trace documentation to CLI to imports | 能指出移除工具會壞的教學步驟 / Flag broken instructions |
| 08 | LLM 意圖辨識 / Discuss, add or replace | 三句相似需求不會誤改 / Ambiguous prompts cause no edits |
| 09 | RAG / Retrieve the right decision | 新要求與舊提案分開 / Rejected proposals stay historical |
| 10 | 開源驗收 / Verify a clean install | 兩種語言都能完成一個流程 / Both languages complete a journey |

每課都同步做兩種語言並保留測試。舊版中文文件、部分核心工具與歷史報告仍需補齊，整個專案尚未通過雙語驗收。  
Each new increment includes both languages and a check. Older guides, some core tools and historical reports still need translation and parity checks.

## 續接 · Resume

「先核對第 03 課練習，等我準備好再進入第 04 課，學習 Markdown 和雙語文件連結。」  
“Check my lesson 03 exercise first. When ready, start lesson 04 on Markdown and bilingual links.”
