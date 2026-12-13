# 把改壞的一行找回來

[English](en/git-practice.md)

不想開終端機？走 [VS Code 圖形化五步](git-vscode.md)，對照按鈕操作也能練。

假設 AI 把「求助可以送出」改壞了。你要找出它改動的那一行，還原內容，並留下出錯的紀錄。整個練習都在本機完成，不需要 GitHub 帳號。

**給帶練的人**　一次只帶一步，等學員說出看到的結果再繼續。答錯時指出一個已做對的地方，再給一個提示讓他重試。已能親手展示五個動作的人可直接核對證據，圖形介面的等價操作也可以。

第一次帶練，先用兩句話交代目的與通過條件，再示範第一步。可以這樣說「Git 讓你比較改壞的那一行，未提交工作和外部資料仍要另存。自己找回舊內容並重開驗證，才算學會這步。你也可隨時把 Git 交給 Agent；它會接手確認還原點，跟你繼續做作品。」

## 1. 找到自己的練習目錄

在下載目錄和所有專案之外新建一個空資料夾，取名 `git-practice`。確認包含隱藏檔在內都是空的，不要在這裡安裝技能。從這個資料夾另開終端機。逐行操作，有錯就停在當步。

- Windows：檔案總管打開新資料夾，在「檢視 → 顯示」勾「隱藏的項目」與「副檔名」。按 Alt + D 在位址列輸入 `powershell`，按 Enter。用 `Get-Location` 核對位置，再用 `Get-ChildItem -Force` 查是否為空。
- Mac：Finder 選「顯示方式 → 顯示路徑列」，按住 Control 點下方的新資料夾，選「在終端機中打開」。
- Linux：新資料夾空白處右鍵選「在終端機開啟」。Mac／Linux 沒有選單時，開終端機打 `cd` 加一個空格，拖入新資料夾再按 Enter。用 `pwd` 核對位置，再用 `ls -A` 查是否為空。

位置必須完全正確，且連隱藏檔都沒有。有任何東西就保留，另建新資料夾。

```sh
git --version
```

應看到 `git version` 和版本號。找不到 Git 就停在這一步，可以先練紙上例子，不要貼下一行。

確定位置與空資料夾之後，再執行：

```sh
git rev-parse --show-toplevel
```

這時出現 `not a git repository`（繁中 Git：`不是一個 git 版本庫`） 才符合預期。若印出另一個專案位置或出現其他錯誤，先停下來核對。

```sh
git init
git status
```

**輪到你**　指出練習庫在哪裡、目前有幾筆提交。若看見原有檔案或提交，保留它們，另找空目錄。

## 2. 存一個能比較的版本

提交會記錄名稱與信箱。請先確認身在剛剛建立的練習庫。以下為虛構署名，只設定這個練習庫，避免沿用真實姓名與信箱。

```sh
git config --local user.name "Practice"
git config --local user.email "practice@example.invalid"
```

用文字編輯器建立 `practice.txt`，以 UTF-8 儲存，只有一行「求助可以送出」，不含引號。Windows 記事本「另存新檔」選「所有檔案」與 UTF-8；Mac 文字編輯先選「格式 → 製作純文字」。Windows 若看到雙重 `.txt`，先把副檔名顯示出來，核對實際檔名，不要往下。確認 `git status --short --untracked-files=all --ignored` 顯示 `?? practice.txt`，表示 Git 還沒追蹤這個檔案。

```sh
git add -- practice.txt
git --no-pager diff --cached
```

正在編輯的檔案放在工作區。`git add` 把當下選定的內容放進暫存區，供下次提交使用。如果 Git 的查閱畫面最下面顯示 `(END)`，可按 `q` 回到終端機。**先讀暫存差異**，確認只加入這一個檔案和這一句話，再存版。

```sh
git commit -m "記錄可送出的練習版本"
```

## 3. 讀懂這次改動

把同一行改為「求助無法送出」並存檔。執行 `git --no-pager diff -- practice.txt`，自己指出 `-` 刪掉哪一句、`+` 加上哪一句。看不到差異時，先核對是否存檔、目錄是否正確、改動是否已暫存。

```sh
git add -- practice.txt
git --no-pager diff --cached
```

確認暫存區只有預期的改動，再執行 `git commit -m "模擬一次錯誤變更"`。現在有兩筆提交。

## 4. 決定該撤銷哪一筆

```sh
git rev-parse --show-toplevel
git --no-pager log -2 --oneline
git --no-pager show HEAD~1:practice.txt
git status --short --untracked-files=all --ignored
```

`HEAD` 指目前版本，`HEAD~1` 在這裡指它的前一版。`git show` 只讀出舊內容。請先說出哪筆有錯、你預測撤銷後檔案會寫什麼。

**只在這個練習庫操作**。確認最新一筆正是剛才模擬的錯誤，上一筆內容正確，且最後一行指令沒有輸出，才執行下面這一步。若有未存工作、其他人的提交或衝突，停下來保留現況。

```sh
git revert --no-edit HEAD
```

## 5. 自己證明恢復成功

從磁碟重新開啟 `practice.txt`，確認文字回到「求助可以送出」。不要用編輯器裡尚未更新的舊畫面覆寫檔案。

```sh
git --no-pager log -3 --oneline
git status --short --untracked-files=all --ignored
git --no-pager diff HEAD~2 HEAD -- practice.txt
```

應看到三筆提交，後兩個指令都沒有輸出。請學員用自己的話解釋為什麼第二筆還在，內容卻回來了。若只看到 AI 執行，最多記「已示範」。照著指令完成可記「已跟做」。能在另一個空白練習庫換一句話自行重做並解釋，才記「可獨立完成」。

### 選用工具

完成上面**原句**練習後，可用 Python 3.10 以上與 Git 做本機比對。從下載的 `vibecoding-for-beginner` 專案根目錄執行，將最後一個參數換成自己建立且信任的練習庫完整路徑。

```sh
python skills/vibecoding-for-beginner/scripts/check_practice.py "D:/practice/git-practice"
```

也可在練習開始前加 `--before-start`，先唯讀確認當前指定資料夾是否空白、在專案外且有 Git。此工具為選用；沒有 Python 時按第 1 步人工確認即可。若系統的 Python 指令是 `python3`，替換第一個字即可。[檢查程式](../scripts/check_practice.py) 唯讀核對三筆提交、原句、還原結果和工作區。練習庫中只應有 `.git` 與 `practice.txt`。若多出檔案或使用自訂例子，保留紀錄，改用上面的人工確認。工具成功只表示「指定樣本的紀錄相符」。它無法判斷誰操作、是否真的使用 `revert` 或學員是否理解。不要為了通過工具而刪筆記；保留它並改用人工核對。

## 回到真正的專案

學員的能力可沿用。每個專案仍要個別核對起點，Git 只記錄已提交的內容。未提交的改動、資料庫與雲端設定要另行保護。

| 狀況 | 動產品程式前要看見的證據 |
| --- | --- |
| 全新專案 | 確定根目錄，排除密鑰、真實資料和產物。只把確認過的範圍文件與必要設定納入初始提交，記下版本。此時尚無功能驗收證據 |
| 已有 Git | 核對根目錄、分支、近期提交、`git status --short --untracked-files=all`、`git diff` 和 `git --no-pager diff --cached`。另查未追蹤檔。辨認誰的工作、如何保存，找出上次通過主流程的版本及證據 |
| 舊專案未用 Git | 先做獨立副本並讀回抽查，確認資料範圍，再建立版本管理。首份快照可標「現況留存，尚未驗證」 |
| 主流程已壞 | 保留現況，回到隔離副本重現與診斷。找不到通過紀錄就標明未知，暫緩加功能 |

在[接手紀錄](../assets/templates/HANDOFF.md)分別記下五項能力、本人操作的證據、實際專案起點及現有工作的保存方式。證據可來自親自觀察或學員回報，標明來源即可。分享輸出前遮住姓名、信箱、私有路徑和任何敏感內容。
