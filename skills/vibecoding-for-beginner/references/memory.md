# 專案記憶 · Project memory
[English](en/memory.md)
Only on explicit replacement, compare the latest saved snapshot with the real project. Never turn exploration or an addition into replacement. Ask separately about unresolved scope, memory edits and approval for visible changes. A token binds the preview, it cannot prove consent. Never run this tool in prompt-only mode.

先辨識「三顆如何」是探索、「再加一顆」是擴充、「改成三顆」才是取代。只有最後一種適用本工具。缺少已授權的狀態檔就以文字列出建議，別讀取私人聊天或自行初始化。預設不送出資料。

- 由技能目錄呼叫 python scripts/vibecore.py resume SNAPSHOT。檢查 current.actual 是否仍吻合工作區。review 狀態僅供追問，pending 需重新檢查。over_character_budget 只依本機有效 JSON 字元數觸發，可用 --limit 調整，不等於平台 Token。遇到需求取代、交接或超額時才批次提示。使用者暫緩就停止，別反覆詢問。
- 先用 review SNAPSHOT --key ID --new TEXT。把 before / after、間接影響、待失效證據和保留限制翻成人話。未知關係要查程式。限制衝突或未決歧義先解決相關部分。詢問是否將舊需求移出有效清單並保留歷史，可拒絕。
- 只有確認該份變更及目標路徑後，以相同參數改用 apply 並加 --confirm TOKEN --out NEWFILE。重讀最新來源，核對沒有其他候選分岔。這只是單人副本流程，不能並行寫入。重開讀新檔；舊檔留存可比較，恢復需另提案。不可宣稱刪掉平台紀錄。
- 報告想要什麼、現有什麼、誰驗過、還缺什麼。此工具不核可新圖、不驗產品、不自動完成 pending。實際編輯與驗收依主流程。

知道任務 ID 時，先用 python scripts/vibecore.py focus SNAPSHOT --key ID --lang zh-Hant。只載入相關項目、限制、待確認與未驗事項和它們的前置項。omitted 是略過項目數。超額時先提議批次整理，不要靜默裁掉限制。若需建立第一份快照，經授權後參照 [範例](../assets/home.json) 建立新檔，移除示例證據，使用目前實際觀察。

## 長對話交接

從 Skill 目錄執行 `python -B scripts/vibecore.py compact SNAPSHOT --key buttons --limit 2000 --lang zh-Hant`。交接時讀最新已核對來源。這只產生唯讀摘要。保留所有限制、決策、未結事項、相依項及對應現況。省略不相關需求不會改檔。full_characters 與 characters 分別計算有效資料和摘要 current 的精簡 JSON 字元數，不含歷史、外層欄位和排版，並非平台用量。

- review_due 為真就提議一次整理。說明取代前後、受影響決策與過期證據。若沒有明確取代項目就不封存。暫緩或「繼續」都不能核准，直到需求或範圍改變才再提醒。
- evidence_indexed 為真時只列 evidence_counts。核對成果前用 focus 讀取對應原始證據並比對版本。review_ids 要重新確認，actual 保留觀察，不能拿新需求當現況。若 over_character_budget 仍為真，縮小工作範圍，不能靜默截斷。
- 例：「目標改成三顆，畫面仍是一顆。原配色與對比要重查，免費限制保留。要把一顆的舊需求及舊驗收移入歷史，另存新快照嗎？」只有同意這份提案和路徑才可 apply。

## 取代後的待決事項

影響分析、模擬封存、另存與交接都要列出尚未決定的項目。逐項核對來源和適用範圍。明確限制持續有效，舊版觀察、助手提議與尚未確認的新設計要分開。沒有快照時也要人工做同樣檢查。

例：舊版一顆按鈕是藍底白字，使用者只確定要三顆且不可付費。交接應保留免費限制，把三顆的用途及哪些沿用舊配色列為待確認，對比與點擊須重驗。若暫緩整理後只說「繼續」，維持暫緩。已同意的檢查做完就停。
