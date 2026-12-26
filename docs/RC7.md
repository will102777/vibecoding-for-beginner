# RC7 驗收與發布準備 / Validation and release readiness

## 本機執行 / Local use

從完整原始碼根目錄執行以下命令。第一條只讀兩份已維護的紀錄，每約兩秒檢查一次。只在本機瀏覽器開啟終端機列出的網址，結束按 Ctrl+C。Windows 可雙擊根目錄的 Live.cmd。程式不會寫回紀錄，也不判斷原始碼變動是否代表完工。兩份檔案應依序更新，檔案之間可能短暫不同步。  
From the source root use the commands below. The first watches the two maintained records roughly every two seconds. Open the printed URL locally and stop with Ctrl+C. Windows users can launch Live.cmd. The page never writes source records or infers acceptance from code changes. Updates to separate files can briefly disagree.

```
python -B skills/vibecoding-for-beginner/scripts/dashboard.py STATUS.json --snapshot STATUS-memory.json --live
python -B evals/scale.py
python -B -m unittest discover -s tests -v
```

## 第 07 階段 / Stage 07

8 項測試檢查本機來源、更新、重新待驗、讀取失敗與恢復、缺檔、文字跳脫、未發送快照私有觀察和另存防覆寫。另在 Edge 390 與 1280 像素保持頁面開啟，切換語言、展開階段、變更版本號、提供無效記憶、恢復記憶。兩個寬度皆自動更新，讀檔失敗時不顯示過期結論。  
Eight tests cover loopback, refresh, reopening, recovery, missing files, escaping, omission of private snapshot observations and exclusive export. Two Edge views at 390 and 1280 px stayed open through language changes, expansion, revision changes, invalid input and restoration. Both refreshed and suppressed stale conclusions.

## 第 03、08 階段 / Stages 03 and 08

Windows Python 3.12，在隔離副本產生 200 組功能，合計 1,000 個測試檔案。對同五個起點各有四個已知目標，共 20 個。每個起點比較簡單匯入與文件提及、再加手動聲明的介面資料流。計時包含讀檔、解析與追蹤，不含建檔與手填成本。  
Windows Python 3.12. An isolated package copy plus 200 synthetic feature groups, 1,000 fixture files. Five identical starting points with four labeled targets each. Times include file reads, parsing and tracing. Setup and manual mapping costs excluded.

| 方式 / Method | 漏列 / Missed | 多列 / Extra | 中位數 / Median |
|---|---:|---:|---:|
| 靜態引用 / Static | 5 | 0 | 338.7 ms |
| 加聲明 / With declarations | 0 | 0 | 358.9 ms |

手填方式每條路徑多提供一條正確關係，不能推算未知專案準確率。保留選用，在共用資料和介面邊界先核對。快照、影響分析、精簡、待決與頁面均有跑過。隔離資料夾檔案前後雜湊一致。無外部專案或付費外掛實測。  
Each declared edge supplies a known missing relationship. No general accuracy claim. Keep declarations optional and check shared data and UI boundaries. Also exercised snapshots, impact, compaction, pending decisions and rendering. File hashes matched before and after. No third-party project or commercial integration benchmark.

## 第 09 階段 / Stage 09

將 [獨立試用頁](../TRY.html) 單獨交給第一次接觸的使用者。不要事前展示以下答案。計時並記下是否需要提示。不要收集姓名或真實專案。若無人參與，維持未測。  
Give only the [standalone exercise](../TRY.html) to a first-time user. Withhold the answers below. Record elapsed time and assistance without collecting identity or real project data. No participant means untested.

- 受測者自行指出目前為 02 確認預約，日期與時間已驗，產品尚未完成，下一步取消測試預約並確認可再預約。四項各記「獨立、提示後、未完成」。  
  Score stage 02 confirmation, verified date/time, unfinished product and cancellation plus rebooking. Mark each independent, assisted or incomplete.

## 獨立驗收更新 / Trial update

[RC7.1 繁中驗收紀錄 / RC7.1 Chinese trials](../evals/RC7.1-trials.md) · V07 已測，V08 已複測並驗主動壓縮。V07 ran and V08 was retested with explicit compaction.

## 發布前 / Before publication

- [V07](../evals/RC4.md) 與 [V08](../evals/RC5.md) 需獨立模型會話，保留版本、經去識別的回答與操作差異。V08 須有實際壓縮事件才算跨壓縮測試。  
  Run V07 and V08 separately with model version, redacted replies and action diffs. Require an observed compaction event for a compaction claim.
- 已有 Windows、macOS、Linux 的 CI 定義。本版只實跑 Windows。發布前核對 Git 差異、公開範圍、平台結果及使用者同意。不自動發送或上傳。  
  Existing CI covers Windows, macOS and Linux. Only Windows ran locally for this candidate. Check release diff, scope, platform results and consent before publication. Nothing is sent automatically.
