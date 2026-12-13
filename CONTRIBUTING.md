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
