# VibeGuard 2.0 · VG-02
[架構自檢、模組移除預演與 Agent 路線](VIBECORE-ROADMAP.md) ｜ [自檢報告](engineering/report.json)

以下保留 VG-01 的記憶原型說明。最新數據見改善紀錄。
[查看每次改善、上一版差異與從起點累計的變化](PROGRESS.md)
先開 start.html，分別試「繼續」、暫緩和確認。這是前端示意，重新整理重置。PLAN.md 記錄規劃。此資料夾是完整候選原始碼；README 與公開下載連結保留原版說明。尚未安裝、發行或連接真實 App。

## 技術選型與實際採用
| 來源 | 學到的做法 | 本輪決定 |
|---|---|---|
| [OpenSpec](https://openspec.dev/docs/glossary) | 現行規格、變更提案與歷史分開 | 借用流程觀念。review 純讀取，apply 需要相符的內容摘要，另存新檔。未引入 CLI |
| [Graphiti](https://github.com/getzep/graphiti) | 目前有效與歷史事實分離 | 用版本、歷史與明確依賴做最小實驗。尚無時序查詢、圖資料庫或語意抽取 |
| [jsonschema](https://python-jsonschema.readthedocs.io/en/stable/validate/) | 以明確格式檢查資料 | 實際用 4.26.0 作開發驗證，非日常執行依賴。驗證快照格式，依賴與授權另查 |
| [dependency-cruiser](https://github.com/sverweij/dependency-cruiser) | JS/TS 匯入關係可提供程式證據 | 留到真實 App 試驗；此例只有手工關係，程式引用也無法證明私訊權限 |

## 可重跑的本機實驗
在此目錄開 PowerShell。使用 Python 3.12。下列只對假資料操作。確認整理後才執行 apply 那一行，輸出檔必須不存在。不想整理就停在 review。

```powershell
$tool = 'skills/vibecoding-for-beginner/scripts/vibecore.py'
$change = '新增、搜尋、設定'
$plan = python -B $tool review examples/home.json --key buttons --new $change | ConvertFrom-Json
$plan
# 同意封存後才執行
python -B $tool apply examples/home.json --key buttons --new $change --confirm $plan.token --out home-v2.json
python -B $tool resume home-v2.json
python -B -m unittest discover -s tests -v
# 選用，驗證環境需要 jsonschema 4.26.0
python -B examples/verify.py
```

## 驗證紀錄
Windows、Python 3.12.7。公開基準 54 項中 53 通過；候選 64 項中 63 通過。兩者均跳過 Windows 本機符號連結案例。第一次回歸發現英文配對指南缺失，補齊後重跑。Skill Creator 格式驗證通過。獨立代理試走預覽與「繼續」，無寫入；此後將容量欄位改名 over_character_budget，避免與核可混淆。另以 Node 模擬 DOM 走過選項，未做實機瀏覽器排版驗收。

100 次合成取代加上起點，共 101 份快照通過 Schema，負版本遭拒。最後完整 JSON 31,964 字元，current 493 字元（不計外層欄位）。這只衡量刻意累積歷史後的傳輸差，沒有量測模型 Token 或真人效果。resume 仍從完整快照讀檔，僅輸出排除歷史。2,000 字元提示可調，未連平台用量。

## 限制與下次開工
此版只支援單人、明確取代一筆需求。輸入為可信的結構化範例。人或教練要先辨識語意，手動維護依賴並選取最新檔。雜湊檢查輸入與提案是否一致，無法認證本人，舊副本仍可分岔。示範檔中的觀察與舊證據都是假資料。未實作多人鎖、永久刪除、自動掃描程式、平台記憶整理、清除待驗狀態或新圖核可。未修改實際按鈕。

下一輪可貼給教練：「讀 PLAN.md 與目前快照，核對首頁底稿，試做三顆按鈕的新版預覽。先問藍色適用範圍，等我看過圖再改。請分開列出畫面、三個按鈕行為與舊功能的驗收結果。」
