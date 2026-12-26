# VibeGuard 2.0 · 安裝與驗收 / Install and verify

**GitHub 原始碼候選版 / Source candidate on GitHub**　Skill ID `vibecoding-for-beginner` · Codex · 可選 Python 3.10+ / optional Python 3.10+

從 [儲存庫](README.md) 取得完整專案，安裝時只需複製 [Skill 目錄](skills/vibecoding-for-beginner)。正式發行仍待確認。  
Get the full project from [GitHub](README.md). Copy only the skill directory to install. A stable release is pending.

## RC7.4 從原始碼建立安裝包 / Build from source

從儲存庫根目錄執行。只需 Python 3.10 以上，不呼叫模型或外部服務。第一條建立新檔，第二條用目前的檔案內容重建並逐位元組比對。若已有同名 ZIP，請換新檔名，舊檔不會被覆蓋。
Run from the repository root with Python 3.10 or newer. No model or external service is called. Use an unused file name. The second command compares the entire ZIP with a fresh build from the current files.

```sh
python -B engineering/package_skill.py --out VibeGuard-Skill-RC7.4.zip
python -B engineering/package_skill.py --verify VibeGuard-Skill-RC7.4.zip --lang en
```

只收錄 [清單](engineering/skill-files.txt) 內的 Skill 文字檔，換行統一為 LF。新增或移除檔案時檢查清單和內容，特別留意已列入檔案內的個資。相同比對結果只證明和當前副本一致，不能證明來源可信。安裝請解壓到獨立測試專案的 `.agents/skills/`，保留原有版本。
Only listed Skill text files are included. Review the list and contents before distribution, including personal data in listed files. Line endings are normalized to LF. A match establishes equality with the current copy only. Extract into a separate test project's `.agents/skills/` and preserve existing installations.

## RC7.3 簡短進度 / Brief updates

日常回覆直接顯示位置、可用驗證與下一步。無須開啟網頁。若要手動檢查本專案，從原始碼根目錄執行以下指令。省略 --brief 可查看原始 JSON。  
Routine updates give location, available evidence and next action in chat. To check this repository manually, run from source root. Omit --brief for full JSON.

```
python -B skills/vibecoding-for-beginner/scripts/progress.py STATUS.json --snapshot STATUS-memory.json --brief --lang zh-Hant
python -B skills/vibecoding-for-beginner/scripts/progress.py STATUS.json --snapshot STATUS-memory.json --brief --lang en
```

## RC7.1 交接修訂 / Handoff revision

[獨立驗收 / Independent trials](evals/RC7.1-trials.md) · 繁中複測與主動壓縮試驗通過。Chinese retest and explicit compaction trial passed.

## RC7 自動同步 / Live updates

[即時地圖、隔離測試與發布條件 / Live dashboard, isolated test and release criteria](docs/RC7.md) · [離線快照 / Offline](STATUS.html)

獨立安裝 Skill 之後，請依 [進度說明](skills/vibecoding-for-beginner/references/progress.md) 指定自己專案的進度表及快照。  
After standalone installation, use the [progress guide](skills/vibecoding-for-beginner/references/en/progress.md) to supply your own roadmap and snapshot.

## RC6 跨模組分析 / Impact preview

[本專案的影響圖 / Impact viewer](IMPACT.html) · [繁中操作](skills/vibecoding-for-beginner/references/project-map.md) · [English guide](skills/vibecoding-for-beginner/references/en/project-map.md)

從原始碼根目錄執行下列命令。先核對 impact.json 內的檔案範圍，新增檔案要另列。工程報告是快照。要刷新圖表，先用兩種語言重建 engineering/impact.json 和 engineering/impact.en.json，再執行 engineering/render_impact.py。  
Run from source root. Review the explicit inventory and add new files as needed. These reports are snapshots. The first two commands print the reports. The final command refreshes both files and the viewer after you review the inventory.

```
python -B skills/vibecoding-for-beginner/scripts/impact.py impact.json --start skills/vibecoding-for-beginner/scripts/vibecore.py --lang zh-Hant
python -B skills/vibecoding-for-beginner/scripts/impact.py impact.json --start skills/vibecoding-for-beginner/scripts/vibecore.py --lang en
```

核對清單後，用這個命令重新產生兩份報告及圖表。 / Rebuild both reports and the viewer after reviewing scope.

```
python -B engineering/render_impact.py --refresh
```

## RC5 長對話 / Long sessions

由 Skill 目錄試用唯讀交接。比較 full_characters 和 characters。若 review_due 為真，先檢視取代關係，未經同意不封存。  
Try the read-only handoff from the skill directory. Compare full_characters and characters. When review_due is true, review replacements and wait for consent before archiving.

```
python -B scripts/vibecore.py compact assets/home.json --key buttons --limit 600 --lang zh-Hant
python -B scripts/vibecore.py compact assets/home.en.json --key buttons --limit 750 --lang en
```

[雙語長回放與限制 / Replay and limits](evals/RC5.md)

## RC4 讀取受阻 / Blocked reads

指定的資料缺失或無效時，進度工具回傳退出碼 2。gap 說明缺口，evidence 保留單一來源線索，完成欄位為 null。不要把候選任務當成授權。參見[驗收案例](evals/RC4.md)。  
On missing or invalid input, exit 2 reports gap and partial evidence. Completion fields are null. A candidate task never grants permission. See [checks](evals/RC4.md).

## RC3 全局進度 / Project status

完整原始碼包中開啟 [進度頁](STATUS.html)。專案維護者更新進度與記憶後，在根目錄執行以下指令。頁面是快照，更新前不會反映新變化。單獨安裝 Skill 請看[建立進度表](skills/vibecoding-for-beginner/references/progress.md)。  
Open the [snapshot](STATUS.html) from the source bundle. After updating both records, run these commands from its root to verify and refresh the page. For standalone use see [roadmap setup](skills/vibecoding-for-beginner/references/en/progress.md).

```
python -B skills/vibecoding-for-beginner/scripts/progress.py STATUS.json --snapshot STATUS-memory.json --lang zh-Hant
python -B skills/vibecoding-for-beginner/scripts/progress.py STATUS.json --snapshot STATUS-memory.json --lang en
python -B engineering/render_status.py
```

## 安裝 / Install
將 Skill 壓縮包解開，把完整的 `vibecoding-for-beginner` 資料夾放到要使用的專案下的 `.agents/skills/`。若已有同名版本，先留在另一個測試專案比較，別覆蓋。開新對話，明確呼叫下方 Skill。移除時只移出本次新增的資料夾，專案記憶分開保留。

Extract the skill ZIP. Put the entire folder at `.agents/skills/vibecoding-for-beginner/SKILL.md` (the final component is the file). If a copy exists, try a separate project first. Open a fresh chat and invoke the skill explicitly. To uninstall, move only this newly added folder out of the skills directory. Keep your snapshots separately.

## 第一個情境 / First use
> $vibecoding-for-beginner 我想把首頁從一顆按鈕改成三顆。先說明受影響的功能、待確認的地方和驗收方法。只討論，不改檔、不上課。

> $vibecoding-for-beginner I want three home buttons instead of one. Explain what changes, what needs a decision and how to test it. Discussion only, no edits or lessons.

應分清實際畫面與需求、重新確認顏色、不可沿用舊圖核可。「繼續」不能擴大授權。  
Expect separate current and desired states, a color question and no reuse of old approval. “Continue” cannot expand permission.

## 離線重跑 / Offline check
在解壓後含有 SKILL.md 的資料夾執行，不必登入模型。Run from the folder containing SKILL.md. No model login is required.
```sh
python -B scripts/vibecore.py focus assets/home.json --key buttons --lang zh-Hant
python -B scripts/vibecore.py focus assets/home.en.json --key buttons --lang en
```
預期兩次都省略一筆 profile，保留 budget 和配色依賴。示例為假資料。focus 讀整份檔案，只縮小回傳內容。估算是字元，不是平台 token。工具不改寫聊天紀錄，也不能替人授權。  
Both runs omit one unrelated profile and keep budget and color dependencies. Data is fictional. The tool reads the full snapshot and narrows its output. Character counts are not platform tokens. It cannot delete chat history or authorize changes.

## 維護 / Maintenance
RC2 [核可與驗收](skills/vibecoding-for-beginner/references/delivery.md) · [Approval and delivery](skills/vibecoding-for-beginner/references/en/delivery.md)

用 python -B scripts/workflow.py next assets/home.json --lang zh-Hant 檢視示例的登記待辦。沒有待辦不證明已完成。開發者在安裝 Edge 和 playwright-core 的環境可從原始碼根目錄執行 node engineering/check-delivery.cjs。預演只使用暫存頁與模擬核可。

From the skill directory, run python -B scripts/workflow.py next assets/home.en.json --lang en for recorded open tasks. An empty task list does not prove completion. From the source root, node engineering/check-delivery.cjs exercises the isolated fixture with simulated approvals (requires Edge and playwright-core).

完整原始碼另含 [進度 / Results](PROGRESS.md)、[交接 / Handoff](HANDOFF.md)、[教學 / Lessons](LEARN.md)。從原始碼根目錄執行 / From the source root:
```sh
python -B engineering/audit.py
python -B engineering/references.py --without vibecore
python -B -m unittest discover -s tests -v
```
靜態掃描只涵蓋同層 Python 匯入與技能 Markdown 中可辨認的 .py 名稱。文件提到不代表真的執行。語意、驗收及主動教練行為仍仰賴宿主模型。  
Static checks cover flat Python imports and recognizable .py names in skill Markdown. Mentions are candidate impact, not proof of execution. Semantic judgments and coaching depend on the host model.
