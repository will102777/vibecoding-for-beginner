# VibeGuard 2.0 RC7.3｜專案交接 / Project handoff

**接手位置：第 09 階段真人理解度待驗，第 10 階段已將候選版原始碼搬到 GitHub。** 正式發行另行確認。完整程式就在這份文件的上一層。

[專案首頁 / Repository](../README.md) · [如何協作與同步 / Editing and sync](../CONTRIBUTING.md) · [最新交接 / Current checkpoint](../HANDOFF.md) · [測試 / Tests](../tests)

**從本機到線上**　過去傳交接檔還要另外找原始碼。現在傳儲存庫連結就能讀取同一版本的程式、雙語指引、測試與進度。接手先核對分支與提交，修改開新分支，合併後大家再同步。人人可讀取公開版本，寫入仍受 GitHub 權限控制。

**From local to online**　Source, bilingual guides, tests and progress now share a Git history. Use the repository link for handoff, verify the branch and commit, and merge reviewed changes into main. Public visibility does not grant write access.

## 01　接手先看

VibeGuard 是給程式新手使用的雙語 Codex Skill。它結合專案現況、歷史決策、使用者意圖與驗證證據，讓使用者知道現在做什麼、哪些不能動、下一步怎麼驗。由模型理解語意，程式核對依賴、版本與狀態。獨立 Agent 是選項，教學目前暫停。

- 以儲存庫根目錄為工作區。舊本機資料夾與 ZIP 為備份。第一次接手可直接在線上編輯，或按 [協作步驟](../CONTRIBUTING.md) 取得 Git 副本。
- 固定比較起點為 [001c4ba](https://github.com/will102777/vibecoding-for-beginner/commit/001c4ba)。目前的共同基準是 main。
- 先核對 `HANDOFF.md`、`STATUS.json`、`STATUS-memory.json` 與現有檔案。歷史比較看 `PROGRESS.md`。舊 HTML 是快照。
- 平常用繁中一到三句交代目前位置、本輪結果與證據、下一步。重要限制要明說。免點連結、免答題，互動頁面僅按需使用。新增功能和使用說明同步提供繁中與英文。

## 02　已完成與證據

| 項目 | 可用能力與限制 |
|---|---|
| P0 進度 | 分辨任務、階段、全案是否完成。RC7.3 增加 `--brief`，本版繁中輸出由 6,618 字元縮為 86 字元，並非 Token 量測。 |
| P1 工具受阻 | 只讀到部分資料時保留線索，標出未驗項。RC7 的 V07 通過模擬受阻測試。 |
| P2 記憶 | 保留限制與待決事項。舊需求經同意後另存封存，不刪平台對話。RC7.1 的 V08 兩場六輪均通過，第二場在第三輪後主動觸發一次真實壓縮。未驗自然溢出或多次壓縮。 |
| P3 影響 | 追蹤指定清單中的簡單 Python 匯入、文件提及與手填資料流。1,000 個合成檔案中，補入已知關係後漏列由 5 降至 0。未驗外部專案泛化。 |
| P4 地圖 | 可選本機同步進度表與記憶快照。資料失效時隱藏舊結果，不會自行驗收程式。 |

Windows 解壓版共 163 項測試，162 通過、0 失敗、1 項符號連結權限測試略過。較 RC7.2 多 6 項，較固定起點多 109 項。V07、V08 為前版證據，尚未獨立重測 RC7.3 的模型回覆。

## 03　接下來怎麼做

1. 在正常合作中觀察使用者是否能指出目前階段與未完事項。只說「繼續」不能證明理解，也不能代替封存、改畫面或發布核准。
2. 已同意且可逆的工作主動接續。若本輪已完成，說明結果並停下。針對真正需要選擇的問題，一次只問一項。
3. 發布前檢查 `RELEASE.md`、`.github/workflows/check.yml` 和版本差異。308a134 的三平台檢查已通過，仍需核對最新提交與真人驗收。對外發布前另取得明確授權。
4. 每項改善在 `PROGRESS.md` 記錄改前改後、測試與未驗範圍。保留原始人工修改與復原點。

**可貼到新對話**

> 接手 VibeGuard 2.0 RC7.3。請讀取 https://github.com/will102777/vibecoding-for-beginner 的 HANDOFF.md、進度與記憶，從第 09 階段接續。預設只用一到三句文字回報，免開網頁。保留中英雙語、歷史比較和核准邊界。先做能獨立驗證的工作，不要自行發布。

## 04　English handoff

VibeGuard is a bilingual Codex skill for beginners. It combines project evidence with prior decisions and user intent. Model reasoning is supported by explicit checks for dependencies, approvals and verification. Lessons are paused. Autonomous operation is optional.

**Resume at stage 09.** Brief chat reporting works. Observe comprehension in ordinary use without requiring a quiz or a dashboard. Give the current position, evidence and next action in one to three sentences. Continue only within agreed scope. A request to continue does not approve archiving, UI changes or publishing.

P0–P4 cover navigation, partial-read recovery, scoped memory, impact analysis and optional live reporting. RC7.1 passed two V08 trials including one explicit context compaction. Natural overflow and repeated compaction remain untested. RC7.3 passed 162 of 163 Windows tests with one symlink skip. Earlier model trials do not validate RC7.3 behavior.

For stage 10, recheck the latest CI after the successful three-platform run at 308a134, check the release diff and obtain explicit publication approval. Keep both languages in sync. Record improvements against the previous version and baseline. Clone this repository or open it in github.dev. Only the historical archives below are machine-specific.

## 05　重現檢查 / Reproduce from the source root

```sh
python -B skills/vibecoding-for-beginner/scripts/progress.py STATUS.json --snapshot STATUS-memory.json --brief --lang zh-Hant
python -B skills/vibecoding-for-beginner/scripts/progress.py STATUS.json --snapshot STATUS-memory.json --brief --lang en
python -B engineering/audit.py
python -B -m unittest discover -s tests -v
```

安裝時把解開的 `vibecoding-for-beginner` 目錄放到測試專案的 `.agents/skills/`。保留既有同名安裝。 / Install in a separate test project to preserve existing copies.

驗收紀錄 / Evidence: `evals/RC7-trials.md`, `evals/RC7.1-trials.md`, `docs/RC7.md`, `PROGRESS.md`.

### 遷移前歷史備份 / Pre-migration archive hashes · SHA-256

```
01387cf5b853bb5738ecc447fcd40f29c40ab62545cf11a76aa414ef19294b5c  VibeGuard-2.zip
716c65be5c617ff5d64b7f2565978c76ff52f9486191fa0360934762b38a039b  VibeGuard-Skill-RC7.3.zip
```
