# P2 · 長上下文驗收 / Long-context checks

使用專案內的 home.json 與 home.en.json，在記憶體副本模擬同意。以下數據來自程式回放。未讀私人聊天，未變更使用者需求。  
These measurements use simulated consent in disposable copies of the two bundled home fixtures. No private chats or real requirement edits.

| 案例 / Case | 有效資料 / Active | 交接 / Handoff | 已封存版本 / Archived | 略過旁支 / Omitted |
|---|---:|---:|---:|---:|
| 繁體中文 | 29,584 | 704 | 201 | 300 |
| English | 31,207 | 827 | 201 | 300 |

兩欄皆計算去除排版的 current JSON 字元，不含歷史。刻意加入 300 筆獨立需求以測試過濾。這不能代表平均節省量、Token、模型理解能力或磁碟空間。  
Both counts measure compact current JSON excluding history. The fixture deliberately adds 300 unrelated requirements. Results do not estimate average savings, tokens, comprehension or disk space.

1. 一顆改三顆。先預覽。缺確認、暫緩和繼續均不得套用。模擬核准後保留一顆的實際觀察，舊證據進歷史，配色和對比待核對。  
   Preview one to three buttons. Reject missing or unrelated confirmations. After simulated approval retain the one-button observation, archive prior checks and flag color and contrast.
2. 再取代 200 次個人檔案需求，每 50 次序列化並重讀。保留不付費限制、依賴該檔案的本機決策及其待核對狀態。  
   Replace the profile goal 200 times. Serialize and reload every 50 changes. Retain the cost constraint, local-only decision and review state.
3. 超額時測試證據索引、不可裁掉的限制、門檻邊界與失效確認。  
   Exercise evidence indexing, oversized constraints, exact thresholds and stale confirmation.

## 重跑 / Reproduce

```
python -B evals/long_context.py
python -B -m unittest discover -s tests -p test_compact.py
python -B evals/journey.py --lang zh-Hant V08 1
python -B evals/journey.py --lang en V08 1
```

V08 為六輪模型驗收腳本。依序將第 1 至 6 輪分別交給同一會話，評閱用 --review，不把評分內容交給受測者。長回放只測結構化資料。尚未在模型實際壓縮聊天前後獨立比對。  
V08 is a six-turn model protocol. Feed turns 1 through 6 individually to the same session. Use --review separately. The long replay checks structured data only. Independent model behavior across platform compaction remains unmeasured.
