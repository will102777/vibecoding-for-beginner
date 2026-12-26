# 共同維護 VibeGuard / Working together

## 從本機搬到 GitHub / Moving to GitHub

原本 RC7.3 的程式、測試和進度在本機，線上只有舊版和交接檔。現在整個專案一起追蹤。以 `main` 為共同基準，每次交接附上分支和 commit，讓接手人能找到相同內容。下載 ZIP 是一次性複本。磁碟上存檔不會自動更新 GitHub。

The full RC7.3 project now lives alongside the handoff. Treat `main` as the integrated version. Include the branch and commit when handing off unfinished work. Neither local saves nor ZIP downloads synchronize automatically.

### 直接在線上改 / Edit online

在 GitHub 開啟檔案，按鉛筆編輯。一次改多個檔案可在儲存庫按句點鍵開啟 github.dev。選新分支提交，建立 Pull Request，檢查差異與測試後合併。從瀏覽器修改也要確認沒有意外覆蓋其他人的工作。

Use the pencil for a single file or press the period key at the repository to open github.dev. Commit related edits on a new branch, open a pull request, inspect the diff and checks, then merge.

### 在電腦修改 / Edit locally

第一次使用新電腦才需要前兩行。已有 Git 副本就先進入該目錄。若 git status 顯示未提交工作，先保留它再換分支。以下範例只提交一份交接文件，請改成實際修改的路徑及分支名。

Run the first two lines only for a new clone. If status shows local changes, preserve them before switching branches. Replace the sample branch name and file with your own.

```sh
git clone https://github.com/will102777/vibecoding-for-beginner.git
cd vibecoding-for-beginner
git status
git switch main
git pull --ff-only
git switch -c docs/update-handoff
```

修改後檢查差異與測試。 / Review and test after editing.

```sh
git diff
python -B -m unittest discover -s tests -v
git add HANDOFF.md
git diff --cached
git commit -m "Update project handoff"
git push -u origin docs/update-handoff
```

合併後切回 main 並執行 git pull --ff-only。若更新失敗，先比較本機和遠端歷史，避免強制推送。修改已安裝的 Skill 前先保留本機自訂內容。儲存庫更新不會自動替換其他專案裡的副本。

After merging, switch back to main and pull with --ff-only. Investigate diverged history before proceeding. Installed skill copies are separate. Preserve customizations before refreshing them.

### 交接界線 / Handoff boundaries

- 以 [HANDOFF.md](HANDOFF.md) 記錄接手位置，[PROGRESS.md](PROGRESS.md) 記錄證據和差異。根目錄的 STATUS 檔只包含可公開的專案進度。 / Keep handoffs, evidence and project status public-safe.
- 繁中與英文同步調整。測試使用合成案例，切勿提交私人聊天、客戶資料、憑證、個人工作快照或 .env。 / Keep Chinese and English aligned. Use synthetic examples. Never commit private chats, customer data, credentials, personal snapshots or .env.
- 修改後在 Pull Request 交代改了什麼、驗了什麼、哪些未驗。 / Describe changes, checks and remaining gaps in the pull request.

---

# 一起改進教練

最有用的回報是一句讓教練做錯決定的話。請附上必要背景、你說了什麼、理想回應與實際問題。使用虛構例子，去除真實帳號、私人路徑、學生資料、金鑰和原始對話連結。

## 改哪裡

- 觸發時機、選擇入口或每次都會用的規則放在 [SKILL.md](skills/vibecoding-for-beginner/SKILL.md)。單一情境的內容放到相應教案，避免每次都要讀完整手冊。
- 修改教練的判斷時，補一個獨立[對話情境](evals/scenarios.json)。加在末尾，保留舊編號，讓必要條件和拒收條件可以被觀察。比較修改前後的回答。
- 修改腳本時，在 [tests](tests/) 補一個能檢驗正確行為的案例。使用暫存目錄、假資料和本機 Git。不要依賴個人設定、網路、全域 Git 身分或模型憑證。

## 送出變更前

使用 Git 和 Python 3.10 以上，從儲存庫根目錄執行。

```sh
python -B -m unittest discover -s tests -v
python evals/run.py
python evals/run.py S07
python evals/run.py S07 --review
python evals/journey.py J01 1
```

涉及跨回合時，補一條多輪情境。敏感缺陷請先走 [安全通報](SECURITY.md)。

先取得學員問題，完成獨立回答後再查看評分條件。[驗證紀錄](docs/validation.md)說明如何評閱。提交前檢查未追蹤和已暫存內容。PR 請說明改了什麼、哪個情境改善、原本哪項能力仍可用、實際跑過什麼和哪些沒測。

## Contributing in English

Report one action that led to a bad decision. Use a fictional example, necessary context, the expected response and the actual outcome. Remove private paths, account details, credentials and original conversation links. For sensitive concerns, use the [private reporting guidance](SECURITY.md).

Keep a single skill ID. Update the matching guide in each language and test both routes. If behavior changes, add a case to the end of the relevant evaluation file, preserve old IDs and keep prompts separate from grading criteria. For scripts use disposable local repositories, not personal settings, network calls or model credentials. Run the commands above with Git and Python 3.10+. In a PR, identify what improved, what stayed intact, what you tested and what remains unverified.
