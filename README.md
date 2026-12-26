# VibeGuard 2.0 RC7.4 · Vibe Coding for Beginners

## 換電腦或交給 Codex，從這裡接手 / Start here on a new machine

**這個連結代表整個開發專案。** 目標是讓零基礎的人用自然語言持續推進專案，知道 AI 做了什麼、哪些結果有證據、何時需要自己決定。優先交付可開源的雙語 Skill，教學暫停，自主 Agent 是遠期選項。保留 Python 核心可獨立運作，外掛按實測效益選用。

**給接手的 Codex**　使用者提供本儲存庫連結交接時，先讀取完整專案。首次使用可在空白工作區執行下列命令。已有副本時先檢查未提交修改和遠端版本，不覆蓋現有工作。只需開發本專案時，不用先安裝 Skill。

```sh
git clone https://github.com/will102777/vibecoding-for-beginner.git
cd vibecoding-for-beginner
git status -sb
git log -1 --oneline
python -B skills/vibecoding-for-beginner/scripts/progress.py STATUS.json --snapshot STATUS-memory.json --brief --lang zh-Hant
```

1. 先讀 [協作偏好](AGENTS.md)、[短交接](HANDOFF.md)、[完整交接](docs/VibeGuard-2.0-RC7.3-HANDOFF.md) 和 [Skill 主指引](skills/vibecoding-for-beginner/SKILL.md)。無法執行工具時直接核對 [進度表](STATUS.json) 與 [記憶快照](STATUS-memory.json)。能讀首頁不表示已讀全部檔案。
2. **回覆使用者用繁中，通常一至三句。** 說明所在階段、結果與驗證、下一步。直接在對話說清楚，不要求開網頁、答題或反覆說「繼續」。在已同意範圍內主動完成可逆工作。遇到需要取捨的決定再詢問。產品介面、文件與案例要有繁中及英文，共用相同資料與流程。
3. **決策和現況分開。** 例如一顆按鈕改成三顆，三顆是目標，一顆可能仍是現況。用途、配色與相依模組要重查，舊測試不能證明新版通過。記憶達門檻時先列出可整理項目，經確認才封存。暫緩後說「繼續」不等於核准。每次改善都更新 [前後比較](PROGRESS.md)。
4. **接續點**　P0–P4 已完成既定本機驗收。第 09 階段仍待自然觀察新手理解度。第 10 階段已將完整原始碼上線，[提交 308a134 的三平台檢查](https://github.com/will102777/vibecoding-for-beginner/actions/runs/51918329196) 全部通過。接手要查當前提交的檢查結果。正式發行仍需另行決定。交接本身不授權發布。
5. 這份儲存庫包含可移植的專案偏好、決策、測試與程式碼。私人聊天、帳號憑證、其他專案的記憶和本機工具權限不隨連結搬移。沒有額外的私人交接檔依賴。

**English** · Clone the full repository for development. Review the collaboration rules, handoff, skill instructions and both status files linked above. The goal is a bilingual beginner skill with a modular core. Lessons are paused and autonomous agents are optional. Prefer short Traditional Chinese updates to the owner, with evidence and the next step in chat. Keep both product languages aligned. Continue agreed reversible work without repeated prompts. Separate requirements, observations and verification. Preserve deferred decisions and obtain consent before archiving. Record each improvement. Stage 09 still needs first-time user observations. The linked stage 10 checks passed on Windows, Linux and macOS for that commit. Check the latest revision before release. Personal accounts, private chats, credentials and local permissions are outside this handoff.

---

**[目前版本 / Current status](HANDOFF.md) · [RC7.3 交接 / Earlier handoff](docs/VibeGuard-2.0-RC7.3-HANDOFF.md) · [安裝 / Install](RELEASE.md) · [一起修改 / Contribute](CONTRIBUTING.md)**

這個儲存庫的 `main` 是共同維護的版本。從自己的分支修改程式、文件或測試，透過 Pull Request 合併。以前的本機 ZIP 僅供比對，不會自動同步。

The default branch is the shared source of truth. Edit on a branch and merge via a pull request. Previous local ZIPs are snapshots.

| 我要做什麼 / Goal | 從這裡開始 / Start here |
|---|---|
| 使用教練 / Use the skill | [Skill](skills/vibecoding-for-beginner/SKILL.md) |
| 修改工具 / Edit tools | [Python](skills/vibecoding-for-beginner/scripts) · [雙語指引 / Guides](skills/vibecoding-for-beginner/references) |
| 接手專案 / Resume work | [短交接 / Checkpoint](HANDOFF.md) · [進度 / Status](STATUS.json) · [變更 / History](PROGRESS.md) |
| 驗證 / Verify | [測試 / Tests](tests) · [模型案例 / Evaluations](evals) · [CI](https://github.com/will102777/vibecoding-for-beginner/actions) |

安裝後，直接在對話說「用 $vibecoding-for-beginner 接手這個專案，告訴我目前做到哪一步」。日常進度直接顯示在對話裡。  
After installation, ask “Use $vibecoding-for-beginner to pick up this project and tell me where we are.” Routine updates appear in chat.

[改善紀錄 / Changes](PROGRESS.md) · [模型驗收 / Model trials](evals/RC7.1-trials.md) · [選用工具 / Optional tools](docs/RC7.md)  
目前公開的是候選版原始碼，尚未建立正式發行版。This repository contains candidate source code. A stable release is pending.

[繁體中文 ↓](#繁體中文) · [English ↓](#english) · [MIT](LICENSE)

## 繁體中文

給第一次用 AI 寫程式的人。先拆解你要做的畫面、風格和操作，再用離線小作品快速試做。當 AI 改壞東西，你可以學著用 VS Code 或終端機找回版本，也能選「先跳過（讓 Agent 幫你完成）」。每一步都會說明做到了哪裡、還差什麼、下一步要做什麼。

[中文教練規則](skills/vibecoding-for-beginner/SKILL.md) · [開工前拆解](skills/vibecoding-for-beginner/references/design-intake.md) · [VS Code 圖形練習](skills/vibecoding-for-beginner/references/git-vscode.md)

## English

A bilingual Codex skill for people building with AI for the first time. Map your screens, controls and style before you build, then try a small offline project. If an AI change breaks something, learn to recover it in VS Code or the terminal, or let the agent handle local Git for you. At every step, see what you finished, what's left and what to do next.

[Full English guide](docs/english.md) · [Design checklist](skills/vibecoding-for-beginner/references/en/design-intake.md) · [VS Code walkthrough](skills/vibecoding-for-beginner/references/en/git-vscode.md)

## 在 GitHub 直接試一題

**先試這題，不用下載。** 你想練 Git，卻發現資料夾裡有昨天的作業。要清空它，還是另外建一個？

<details>
<summary>看答案，換一題</summary>

另建一個空資料夾。原本的作業留著，練習和作品分開。

再想想：AI 改壞了音樂播放功能，你的歌單筆記還沒存。先按復原，還是先保住筆記？

**先保筆記。** 用「另存新檔」存到不同位置，再打開副本，親眼看到內容才繼續。Git 裡的舊版不會保留你剛打的字。這裡只是紙上練習，還不算會操作 Git。

</details>

## 先做出一個會動的東西

**週末小玩具**：先用 10 分鐘試一個結果，這是目標、不保證時間。下載並解壓這個分支後，打開 `skills/vibecoding-for-beginner/assets/quick-demo.html`，按鈕按兩次應看到 2。也可請教練在全新的獨立資料夾做一張假資料畫面。不用先練五步 Git、不建帳號、不裝依賴，不碰真正作品。

只做一個小功能時，記住**一個目標、一個驗收、一個可恢復起點**即可，不需四套編號（CR／AC／T／ADR）。進到第二部分，教練先問「學 Git／先跳過（讓 Agent 幫你完成）」。學到一半也能交棒。Agent 接手做本機版本檢查和必要的還原點，不把 Git 指令丟回給你。沒有 Git 時用確認能開的獨立副本，原件不動；不會自動推送。

## 先玩，或直接動手

- **在電腦玩**：在這份 README 所在的 GitHub 分支按 **Code → Download ZIP**。解壓縮，打開有 `README.md` 的那層，雙擊 `practice.html`。先過五關，再自己按順序救回一張音樂卡。全程離線，不碰你的檔案，不用帳號、指令或安裝套件。
- **在手機讀**：用[第一次跟著做](第一次跟著做.md)先練判斷。若手機只顯示預覽，等到電腦上再玩。看到程式碼？不要在 GitHub 的檔案頁執行；從解壓後的資料夾用 Chrome、Edge 或 Firefox 開啟。
- **想學真的 Git**：在練習畫面選「在電腦上跟著做」，從空資料夾走到重開驗證。也可選 [VS Code 原始檔控制五步](skills/vibecoding-for-beginner/references/git-vscode.md) 或 [終端機五步](skills/vibecoding-for-beginner/references/git-practice.md)。
- **真的改壞了**：先別安裝、覆蓋或退版。把編輯器還沒存的文字另存到安全位置，重開核對。接著看[保全指引](skills/vibecoding-for-beginner/references/recovery.md)。

<details>
<summary>看練習畫面</summary>

<img src="docs/practice-preview.png" alt="離線練習第一關：在有作業的資料夾裡，你會怎麼做？" width="390">

</details>

## 不只救檔，還要驗收 AI 的修改

這是一份能放進 Codex 的雙語 Agent Skill。它會先問你第一版要做到什麼，再陪你讀 Git 差異、測一次正常和異常情況，最後把下一步留下來。[看一段完整對話](skills/vibecoding-for-beginner/references/examples.md)。

> **你**　搜尋功能做好了，輸入「下廚」能找到兩筆。可以交了嗎？
>
> **教練**　先把搜尋框清空。剛才的五筆求助都回來了嗎？如果只剩兩筆，我們就知道搜尋能找到東西，但原本的列表還沒恢復。

| 動作 | 開啟列表 | 搜尋「下廚」 | 改搜不存在的詞 | 清空搜尋 |
| --- | :---: | :---: | :---: | :---: |
| 預期筆數 | 5 | 2 | 0 | 5 |
| 這次演練 | 5 | 2 | 0 | **2 ✗** |

這是假資料示例。真正驗收還要比對出現的是哪幾筆、有沒有重複，不能只比數量。清空後，依序比較**原始列表、篩選結果、畫面**。原始資料只剩兩筆，就先查有沒有覆寫列表。原始五筆、篩選只剩兩筆，就查篩選條件。前兩者都有五筆、畫面卻只有兩筆，才優先查畫面更新。

## 開始使用

### 我想先試試，不安裝

先看[免安裝一回合指南](skills/vibecoding-for-beginner/references/quick-start.md)，用目前的情境挑一份教案。打開 [SKILL.md](skills/vibecoding-for-beginner/SKILL.md)，把內容貼進能讀取文字的 AI 對話，再貼下方任一句。聊天工具若讀不到相對連結，一起提供相關教案。也可以直接照 [Git 五步練習](skills/vibecoding-for-beginner/references/git-practice.md) 操作，全程在本機完成。

### 我用 Codex

**正在搶救專案？** 先用上面的免安裝方式和[復原指引](skills/vibecoding-for-beginner/references/recovery.md)，先別在故障專案中新增檔案或執行程式。

1. **沿用剛才解壓的資料夾**。若還沒下載，回到這份 README 所在的分支，選 **Code → Download ZIP** 並解壓縮。不必再抓別的版本。
2. 到你要使用教練的作品裡，建立 `.agents`，在裡面建立 `skills`。把下載包裡的 `skills/vibecoding-for-beginner` **整個資料夾**複製進去。若已有同名版本，先比較，不覆蓋。完成後應看見 `.agents/skills/vibecoding-for-beginner/SKILL.md`。
3. 看到技能名稱不等於檔案完整。在技能資料夾內核對 `references/quick-start.md`、`scripts/lesson_text.py` 和 `assets/templates/HANDOFF.md`。舊版備份放在 `.agents/skills` 之外，避免同時出現兩份。
4. 從作品專案根目錄開啟 Codex，在新對話貼下方任一句。若找不到技能，先確認開啟的是作品，不是下載包或練習庫，再核對上面的完整路徑，重新開啟 Codex。

**練 Git 可用 VS Code 的原始檔控制或另開終端機**。下面三個資料夾彼此獨立，放在所有 Git 儲存庫之外的普通目錄下即可。

```text
我的工作區/
├── vibecoding-for-beginner/   下載的工具和教案，在這裡執行 Python 指令
├── my-project/                自己的作品，在這裡安裝技能與開啟 Codex
└── git-practice/              全新的空資料夾，只用來練 Git，不安裝技能
```

解壓縮 GitHub 下載檔時，第一個目錄也可能是 `vibecoding-for-beginner-` 加上分支名稱。找到裡面有 `README.md` 和 `skills/` 的那層就對了。

| 你的狀況 | 可以直接貼上的第一句 |
| --- | --- |
| 第一次做 | `$vibecoding-for-beginner 我想做一個記帳工具，還不知道第一版該放什麼。` |
| 接著做 | `$vibecoding-for-beginner 請先讀交接並核對現況，告訴我上次做到哪裡。` |
| 改壞了 | `$vibecoding-for-beginner 清空搜尋後資料不見了，還有未存的工作。先幫我保住現況。` |
| 展示完了 | `$vibecoding-for-beginner 下學期可能要再展示一次，怎麼保存才能重開？` |

**目前僅支援 Codex。** 自動測試檢查本機工具和教材，通過不代表所有 Git 版本或 Agent 都已驗證。[驗證範圍](docs/release-checklist.md) · [Codex 技能文件](https://developers.openai.com/codex/skills/)。

## 教練怎麼帶

- **還在討論**，就先比較做法，不需要先安裝 Git。開始改產品前，會核對本版界線、可復原的起點，以及真專案的工作有沒有保存；不把 Git 教學當門檻。
- **已經會 Git**，可以展示等價操作。接手新專案仍會核對現況，已通過的練習不用重做。
- **只改一個按鈕**，收尾用四行說明位置、差異、驗證和下一步。若要把私訊也放進搜尋，會先說明誰能看到什麼，再等你決定。
- **修過還是壞**，先保留原工作，在副本比較。Git 無法替你還原外部資料庫、付款或通知。

想了解細節，可看[十個階段與風險表](skills/vibecoding-for-beginner/references/workflow.md)、[復原指引](skills/vibecoding-for-beginner/references/recovery.md)和[交付與維護](skills/vibecoding-for-beginner/references/maintenance.md)。Skill 能引導對話和暫停自己的操作，無法封鎖外部編輯或保證每個模型都照做。

每過一段，教練會用你剛展示的結果告訴你做到哪裡、還剩什麼，只給一個下一步。例如：「你已經讓頁面動了，快速試玩 2／3。剩下驗收：按兩次，看看是不是顯示 2。」

**有畫面的作品先拆解再開工。** 先列第一版會有哪些畫面、看得到什麼、怎麼操作、各狀態怎麼回饋。風格、視角和操作方式有分歧時，先給選項、推薦與取捨，再定做法。[看拆解清單與手機迷宮範例](skills/vibecoding-for-beginner/references/design-intake.md)。

## 選用的本機小工具

閱讀技能只需要 Markdown。以下指令從下載的儲存庫根目錄執行，使用 **Python 3.10+** 標準函式庫，不需要安裝額外套件。若電腦上是 `python3` 或 `py`，請替換 `python`。終端機顯示亂碼時可改用 `python -X utf8`。把範例路徑改成自己的既有資料夾。

**建立三份接手文件**。先單獨執行第一行預覽，確認位置和清單後才執行第二行。只補缺檔，保留既有同名及大小寫相近項目。預覽會顯示 Git 根目錄、指定的筆記位置和忽略規則提示。指定子資料夾仍可用，不會在根目錄另建一份；若提示交接連結缺目標，請核對你既有的文件位置。在 Git 專案中需要已安裝 Git，工具會跳過暫存區或目前提交中仍有紀錄的缺檔，保留未提交的刪除與改名。若專案已有同用途文件，直接沿用即可。

```sh
python skills/vibecoding-for-beginner/scripts/init_project.py "../my-project"
python skills/vibecoding-for-beginner/scripts/init_project.py "../my-project" --write
```

| 範本 | 要留下的答案 |
| --- | --- |
| [PROJECT.md](skills/vibecoding-for-beginner/assets/templates/PROJECT.md) | 這版替誰解決什麼？怎樣算成功？哪些不能動？ |
| [ARCHITECTURE.md](skills/vibecoding-for-beginner/assets/templates/ARCHITECTURE.md) | 一筆資料從哪裡來、到哪裡去、誰能看？ |
| [HANDOFF.md](skills/vibecoding-for-beginner/assets/templates/HANDOFF.md) | 哪個版本驗過？哪些還沒測？下次先做哪一步？ |

**檢查 Git 練習**。需要 Git。請先做完[指定的三次提交練習](skills/vibecoding-for-beginner/references/git-practice.md)，只對自己建立、可信任的獨立練習庫執行。

```sh
python skills/vibecoding-for-beginner/scripts/check_practice.py "../git-practice"
```

檢查不更改練習文字、暫存項目或提交。即使符合，也請你說明第二次改了什麼、第三次為什麼能把內容救回來，並換個例子自己做一次。兩個工具都不會推送專案或呼叫模型。

**切換英文**：兩個工具都可加 `--lang en`。這會選用英文筆記範本或[英文 Git 教案](skills/vibecoding-for-beginner/references/en/git-practice.md)的指定句子，不會翻譯或覆蓋既有文件。每次預覽、寫入和檢查都要選對語言。

## 測試與貢獻

```sh
python -B -m unittest discover -s tests -v
python evals/run.py S07
python evals/journey.py J01 1
```

自動測試會在暫存目錄中操作練習庫，另外檢查文件連結及情境格式。[18 個教練情境](evals/scenarios.json)需要用實際對話評閱。重現方法與限制見[驗證紀錄](docs/validation.md)。歡迎用[貢獻指南](CONTRIBUTING.md)提供能重現的例子，請先移除憑證與個資。

本專案採用 [MIT License](LICENSE)。敏感問題請走[安全通報](SECURITY.md)，一般問題再開公開議題。
