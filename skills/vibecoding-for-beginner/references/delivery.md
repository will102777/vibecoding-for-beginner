# 一次變更，走到驗收
使用者說「不知道接下來講什麼」時，先找最後一次驗過的結果。已有授權就接著完成可逆工作；只剩取捨時提出一個具體問題和推薦。沒剩工作就直說能停。不要用課程或選單拖延交付。

## 選用的本機紀錄
單人專案、已完成 [記憶預覽與另存](memory.md) 才用。執行 python scripts/workflow.py，以下 S 是最新快照，T 是一個已存在的目標檔，可重複 --target；只傳入已檢查的本機路徑。先確認備份，不能覆蓋舊紀錄。
1. next S --lang zh-Hant 只列待決與待驗 ID。stop 只表示無登記待辦。沒有快照則依 [專案地圖](project-map.md) 做同樣核對。
2. 參照 [提案](../assets/change.json) 填寫 decisions（每項待決內容）、checks（每個受影響 ID 的驗收）、regression（保留行為）、recovery（已核對的復原位置）。可見變更先給使用者看圖，internal 僅限純內部，省略 --preview。核對風險、費用和權限，必要時另問。
3. plan S --spec change.json --target T --preview P --out ticket.json。說明範圍、決定與回復方式。只有人明確核可這個版本後，才用 authorize S --ticket ticket.json --confirm DIGEST --target T --preview P --out approval.json。DIGEST 取自 ticket。雜湊不能證明本人同意，記憶核可也不授權產品編輯。
4. 另行修改、檢查完整差異。build S --approval approval.json --target T --preview P 取得 revision。實跑每項及回歸測試，結果檔格式見 [英文指南](en/delivery.md)。檢查真實輸出與版本，失敗不准改寫為成功。
5. finish S --approval approval.json --target T --preview P --evidence results.json --out final.json。保留舊檔。用 next final.json 查看剩餘，focus 只取下一項需要的內容。若變更目標、預覽、需求或測試後又改程式，重查受影響的核可或證據。失敗保留原待辦。

此工具不執行產品修改、不驗證圖片內容或證據真偽、不掃描宣告範圍外改動、不支援並行。若有多條互相阻塞的需求、刪檔或新建檔，改用人工對照與測試，不要跳過保護。
