# VS Code 滑鼠版：把改壞的一行找回來

[English](en/git-vscode.md) · [終端機版](git-practice.md) · [VS Code 官方快速入門](https://code.visualstudio.com/docs/sourcecontrol/quickstart)

走完這五步不用打終端機指令，但電腦仍需安裝 Git。只做在新建、空白、與所有作品分開的練習資料夾。任何一步看到原有檔案、其他倉庫或未存內容，先停，不點「捨棄變更」。每步完成先給學員一句具體鼓勵，再說還有幾步。

| 在黑框會做 | 在 VS Code 點哪裡 |
| --- | --- |
| `git init`、`git status` | 「原始檔控制／Source Control」（左側分岔圖示）→ Initialize Repository；看 Changes |
| `git diff`、`git add` | 點 Changes 的檔名比對 → 檔案旁 **＋** → 點 Staged Changes 的檔名再確認 |
| `git commit`、`git log` | 輸入訊息 → **Commit**；看 Source Control Graph |
| `git revert` 的恢復效果 | 讀上一筆的好內容，手動貼回再 **Commit**；保留歷史，不是執行同一條指令 |

## 1／5　開對地方

在檔案總管／Finder 在所有專案及下載包外新增空資料夾 `git-practice`（同名就換名字，別清空舊的）。用 VS Code **File → Open Folder…** 開它，不要開它的上層。確認視窗與 Explorer 顯示正確名稱，檔案總管顯示隱藏檔後仍是空的。到 **Source Control**，只在看到 **Initialize Repository** 且沒有其他倉庫時點它。看到父層專案、Git 未安裝或沒有按鈕就停。Git 安裝後先重開 VS Code；今天不想裝，可以先做離線模擬，不記「會操作 Git」。

## 2／5　存好的一版

在 Explorer 新增 `practice.txt`，只輸入「求助可以送出」（不要引號）並存檔。Source Control 應在 **Changes** 看到它。只點這一個檔名旁的 **＋**。到 **Staged Changes** 點檔名看差異，確認只有這一行。訊息輸入「記錄可送出的練習版本」再按純 **Commit**，不點 **Commit & Push／Sync／Publish Branch**。若 Git 問姓名或信箱，先停，不輸入真實資料、不改全機設定；可請教練協助把虛構署名設在此練習庫，或切回 [CLI 第 2 步](git-practice.md#2-存一個能比較的版本)。同一資料夾已有提交時不要重跑初始化。

## 3／5　看懂錯的一行

把同一行換成「求助無法送出」並存檔。點 **Changes** 下的檔名，對照左邊舊句與右邊新句。找不到差異，先看有沒有存檔或已在 **Staged Changes**。說出哪一行錯，再只暫存它，訊息用「模擬一次錯誤變更」，按 **Commit**。這時有兩筆提交。若按錯 **＋**，可以點 **－／Unstage**，它保留修改；**Discard** 才會丟掉修改。

## 4／5　把好內容放回來

先確認練習庫沒有其他變更。在 **Source Control Graph** 找兩筆提交，展開較早那筆並點 `practice.txt`，讀當時新增的那行。Graph 找不到，可在 Source Control 面板的 **… → Views → Source Control Graph** 顯示（名稱可能依版本略有不同）。先說出哪筆是錯的、要恢復哪一句。關閉歷史差異頁，從 Explorer 開現在的 `practice.txt`；貼回確認過的好句、存檔。點 **Changes** 看差異，只暫存此檔，確認是從「無法」變「可以」，再按 **Commit**，訊息用「恢復可送出版本」。這是新增一筆補救紀錄，不刪第二筆，也不需要按 Discard 或 Reset。找不到歷史就停在這步，不猜舊內容。

## 5／5　重新打開才算驗證

關閉 `practice.txt` 再從 Explorer 打開。確認是「求助可以送出」、Source Control 沒有待提交項目，而且 Graph 仍有三筆。請學員說明哪筆出錯、為什麼它還留在歷史裡。跟著做叫「已跟做」；能在另一個空練習庫換一句自行重做，才記「可獨立完成」。真正作品仍要單獨保留工作並核對起點。

> 例如：「你剛從差異找出『無法』，第 3／5 步完成。剩下恢復和重開確認；現在只打開較早那筆找原句。」
