![vibecoding for beginner • 用 Git 存一版、改壞一行、再把它救回來](docs/flow.svg)

# vibecoding for beginner

給第一次用 AI 寫程式的人。這個繁體中文 Agent Skill 帶你從「幫我做一個 App」開始：定好這版要做什麼、看懂 AI 動了哪裡，最後親手驗收。改壞時，先保住沒存的工作，再決定怎麼找回上一版。

[開始練 Git](skills/vibecoding-for-beginner/references/git-practice.md) · [看一段完整對話](skills/vibecoding-for-beginner/references/examples.md) · [查看 SKILL.md](skills/vibecoding-for-beginner/SKILL.md) · [English](docs/english.md) · [MIT](LICENSE)

## 從這裡開始

**第一次？先玩 3 分鐘，不用打指令。** 用 GitHub 頁面上的 **Code → Download ZIP** 下載你正在看的分支，再解壓縮。打開解壓後的資料夾，找到 `practice.html`，用瀏覽器開啟。第一關會問你：「資料夾裡已經有作品，下一步怎麼做？」這是模擬，不會動作品、登入或連線。

如果點開後看到一串程式碼，你可能還在 GitHub 上，或是用文字編輯器打開了。請從解壓後的資料夾用 Chrome、Edge 或 Firefox 開啟。手機若只能看到檔案預覽、按鈕不能點，可以先讀[第一次跟著做](第一次跟著做.md)，有電腦再玩。

**舊作品改壞了？** 先不要安裝或還原。把編輯器沒存好的內容另存，再看[保全指引](skills/vibecoding-for-beginner/references/recovery.md)。

<details>
<summary>先看一眼：第一關長這樣</summary>

<img src="docs/practice-preview.png" alt="離線 Git 模擬第一關：原資料夾還有作品時，要另開新的空資料夾" width="390">

</details>

## 先試一個問題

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

1. [下載 ZIP](https://github.com/will102777/vibecoding-for-beginner/archive/refs/heads/main.zip) 並解壓縮，或用下面的指令下載。
2. 將下載目錄裡的 `skills/vibecoding-for-beginner` **整個資料夾**複製到你的作品專案裡的 `.agents/skills/`。缺目錄可先建立，若已有同名版本，請先比較檔案。完成後應看見 `.agents/skills/vibecoding-for-beginner/SKILL.md`。
3. 從那個專案開啟 Codex，在新對話輸入下列任一句。若沒找到技能，檢查是否多包了一層資料夾，再重新開啟 Codex。

```sh
git clone https://github.com/will102777/vibecoding-for-beginner.git
```

**練 Git 時另開一個終端機**。下面三個資料夾彼此獨立，放在所有 Git 儲存庫之外的普通目錄下即可。

```text
我的工作區/
├── vibecoding-for-beginner/   下載的工具和教案，在這裡執行 Python 指令
├── my-project/                自己的作品，在這裡安裝技能與開啟 Codex
└── git-practice/              全新的空資料夾，只用來練 Git，不安裝技能
```

解壓縮 GitHub 下載檔時，第一個目錄也可能叫 `vibecoding-for-beginner-main`。找到裡面有 `README.md` 和 `skills/` 的那層就對了。

| 你的狀況 | 可以直接貼上的第一句 |
| --- | --- |
| 第一次做 | `$vibecoding-for-beginner 我想做一個記帳工具，還不知道第一版該放什麼。` |
| 接著做 | `$vibecoding-for-beginner 請先讀交接並核對現況，告訴我上次做到哪裡。` |
| 改壞了 | `$vibecoding-for-beginner 清空搜尋後資料不見了，還有未存的工作。先幫我保住現況。` |
| 展示完了 | `$vibecoding-for-beginner 下學期可能要再展示一次，怎麼保存才能重開？` |

原版曾在 Windows 的 Codex CLI 0.177.4 確認技能可被辨識；本候選版在隔離 Linux 專案驗過技能清單載入。其他平台與自動觸發請看[驗證範圍](docs/release-checklist.md)。詳見 [Codex 技能文件](https://developers.openai.com/codex/skills/)。

## 教練怎麼帶

- **還在討論**，就先比較做法，不需要先安裝 Git。開始改產品前，會核對本版界線、你能否找回版本，以及真專案的工作有沒有保存。
- **已經會 Git**，可以展示等價操作。接手新專案仍會核對現況，已通過的練習不用重做。
- **只改一個按鈕**，收尾用四行說明位置、差異、驗證和下一步。若要把私訊也放進搜尋，會先說明誰能看到什麼，再等你決定。
- **修過還是壞**，先保留原工作，在副本比較。Git 無法替你還原外部資料庫、付款或通知。

想了解細節，可看[十個階段與風險表](skills/vibecoding-for-beginner/references/workflow.md)、[復原指引](skills/vibecoding-for-beginner/references/recovery.md)和[交付與維護](skills/vibecoding-for-beginner/references/maintenance.md)。Skill 能引導對話和暫停自己的操作，無法封鎖外部編輯或保證每個模型都照做。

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

## 測試與貢獻

```sh
python -B -m unittest discover -s tests -v
python evals/run.py S07
python evals/journey.py J01 1
```

自動測試會在暫存目錄中操作練習庫，另外檢查文件連結及情境格式。[18 個教練情境](evals/scenarios.json)需要用實際對話評閱。重現方法與限制見[驗證紀錄](docs/validation.md)。歡迎用[貢獻指南](CONTRIBUTING.md)提供能重現的例子，請先移除憑證與個資。

本專案採用 [MIT License](LICENSE)。敏感問題請走[安全通報](SECURITY.md)，一般問題再開公開議題。
