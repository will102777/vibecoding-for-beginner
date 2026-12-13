# 安裝來源不等於專案資料夾

[English](en/platforms.md)

- **Codex**：原專案以 Codex 為主要驗證環境；`$vibecoding-for-beginner` 是 Codex 的明確叫法，`agents/openai.yaml` 是它的 UI 資料。這不代表其他 Agent 也會用同樣方式觸發。
- **Antigravity**：如果已經把完整技能包成全域 Plugin，從該 Plugin 裡的 `skills/vibecoding-for-beginner/SKILL.md` 找同一層的 `scripts/`、`assets/`、`references/`。呼叫方式見 [Antigravity 技能](https://antigravity.google/docs/skills/)與[從 Codex 遷移](https://antigravity.google/docs/migration/codex/)。曾以 Antigravity CLI 1.5.30 在隔離環境驗證本機安裝、技能辨識及從另一個專案執行腳本。登入後在聊天中觸發技能尚未驗證；此次文件更新沒有重測。
- **兩個位置要分開**：腳本地址是「技能安裝位置下的 `scripts/init_project.py`」；它收到的參數才是「你的作品路徑」。例如先唯讀確認兩者，再用 `python "/實際技能位置/scripts/init_project.py" "/實際作品位置"` 預覽。只在確認清單、範圍與寫入授權後才加 `--write`。找不到路徑就選手動教案，不執行同名腳本或亂猜路徑。

大型／高階推理模型較適合完整的多輪流程；較小模型可能漏掉後面的限制。沒做模型排行，也不假設模型會自動守住邊界：一次只給一步、先對照結果，再讀下一份參考。真正作品仍按權限與驗收實做。
