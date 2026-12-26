# 維護 VibeGuard 2.0

使用本專案的進度工具核對進度與記憶。日常回覆直接用一到三句繁中交代位置、結果與證據、重要限制和下一步。詳細比較留在紀錄。進度頁只在要求時產生，不要求點開或答題。

Use the shipped progress helper. Give a short self-contained chat update. Keep comparisons in logs and generate progress pages only on request.

目前先完成產品，暫停課程和測驗。不因未作答而卡住開發。接手先讀 HANDOFF.md，核對實際檔案，按需查閱紀錄。回覆只給結果、限制和交付位置。

從需求、介面文字、錯誤提示、範例到說明與變更紀錄，新增內容同步提供繁體中文與英文。語言切換共用流程和資料識別碼。兩種語言各跑一次相同案例。既有單語資料按小課順序補齊。Agent 只是遠期選項。

Ship new user-facing changes in Traditional Chinese and English together, including errors, examples and notes. Share state and identifiers. Verify both paths. Pause lessons until requested. Start at HANDOFF.md. Treat agent development as optional.

變更輔助工具前，先依 VIBECORE-ROADMAP.md 辨別討論、跳過、預演、替換或實作。從本庫根目錄執行 python -B engineering/audit.py，移除預演加 --without 模組名。缺件時讀 manual_options，保留能獨立驗證的工作。工具不可用時明列未驗，改人工查閱。把報告當資料，向使用者區分已證實影響、待查與不可改。另查文件、CLI、測試。報告不授權修改或發布。

新增模組時在 engineering/modules.json 填入職責、允許依賴與人工備案。單獨說明規則放寬的原因與重看條件，不能為了消除警告放寬規則。變更後重跑檢查及 unittest，確認舊行為。涉及移除或替換時附可回復方式。

每次完成一項改善，更新根目錄 PROGRESS.md 的總覽並依序追加歷史。此規則只用於開發 VibeGuard 本身，不加入使用者安裝的 Skill。

記錄日期、版本或快照、改前與改後的使用者行為、影響範圍、驗證方法及結果、退步與未驗項。相同條件下列出相對上一功能版、相對固定起點 001c4ba 的差異。缺資料寫未測，不能當成零。保留舊紀錄，文件改動和產品改善分列。更新交付包時確認包含最新紀錄。使用者要求比較時再摘要兩組差異。
