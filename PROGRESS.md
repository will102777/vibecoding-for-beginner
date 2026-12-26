# VibeGuard 2.0 改善紀錄

固定起點為 [001c4ba](https://github.com/will102777/vibecoding-for-beginner/commit/001c4ba0f71daf69e53ad7272940607cfa73b7de)。RC7.3 原始碼已納入 GitHub。Source candidate on GitHub.

## RC7.4 · 進度與交付 / Progress and delivery

09 原本只標示任務狀態，容易誤解為整個階段完成。現在三行內保留階段、任務、可用證據與下一步，來源受阻時保留可用線索。新增五項測試。未推論真人理解度。
Stage 09 now separates task and stage status within three lines and keeps available leads on input failure. Five tests added. No human comprehension claim.

10 原本打包要靠工作區外腳本。新增可從儲存庫執行的離線工具，明列收錄範圍並核對完整 ZIP，不覆寫既有檔案。新增六項測試。
Stage 10 replaces a machine-local build script with a repository tool using explicit inventory, full ZIP comparison and no overwrite. Six tests added.

Windows 解壓驗證共 174 項，173 通過，1 項符號連結略過。較 RC7.3 增加 11 項，較固定起點增加 120 項。其他平台須等本版本對應的測試。
Windows extracted build had 173 passes and one symlink skip across 174 checks, up 11 from RC7.3 and 120 from baseline. Additional OS verification must use this revision.

## GitHub 交接 / Repository handoff

從只在線上保存交接文件，改為將 RC7.3 的完整原始碼、測試與交接一起維護。保留原提交歷史與交接連結。這次只調整維護流程及紀錄，Skill 行為未改。各平台結果見對應提交的 GitHub Actions。舊紀錄的本機狀態描述當時版本。

RC7.3 source, tests and handoff now share one repository. History and the handoff link are preserved. No skill behavior change. Check Actions for the specific commit. Local-only notes below describe earlier snapshots.

## 目前總覽 · 2026-12-17 · RC7.3

09 文字進度。RC7.2 靠對話指引縮短回報，RC7.3 增加 --brief，在本機先整理成最多三行。未變更預設 JSON。新手能否獨立理解仍待觀察。只說「繼續」不能當作理解證明。既有 HTML 為歷史快照。  
Stage 09. RC7.2 requested concise updates. RC7.3 adds --brief to produce up to three lines locally. Default JSON unchanged. A request to continue cannot establish learner comprehension. Existing HTML remains historical.

新增六項短版測試，總計 163 項，比 RC7.2 多 6 項，比起點多 109 項。沒有量測模型 Token。  
Six new checks. 163 tests total, up six from RC7.2 and 109 from baseline. Model token usage unmeasured.

## 歷史 · 2026-12-17 · RC7.2

第 09 階段收到使用者意見。改用簡短文字回報位置、驗證與下一步，保留頁面選用。歷史頁面是舊快照。只調整指引及紀錄，未測新版模型或新人理解度，未量測 Token 節省。
Stage 09 feedback led to brief in-chat progress, checks and next steps. Existing pages remain optional historical snapshots. Guidance and records only. No new model or learner trial or token measurement.

## 歷史 · 2026-12-17 · RC7.1 V08

[完整驗收 / Full report](evals/RC7.1-trials.md) · RC7 模擬封存時遺漏未決選項，RC7.1 兩場均保留用途、配色適用範圍和免費限制。第二場在暫緩後主動壓縮，繼續仍維持暫緩。兩場各六輪，未測自然溢出。原始起點無同條件結果。  
RC7 omitted open choices. Both RC7.1 trials preserved roles, style scope and cost limits. Explicit compaction between defer and continue in session two preserved the boundary. Two six-turn trials. No natural overflow or comparable baseline trial.

本輪只更新證據、交接與進度，Skill 未變。程式測試 157 項，較 RC7 不變，較固定起點多 103 項。下一步真人試用及跨平台驗收。  
Evidence, handoff and status updates only. Skill unchanged. 157 tests, unchanged vs RC7 and 103 more than baseline. Human and cross-platform checks pending.

## 歷史 · History · 2026-12-17 · RC7.1

[RC7 獨立驗收 / Independent trials](evals/RC7-trials.md) · V07 通過。V08 模擬封存漏列待決事項，且沿用舊版配色。RC7.1 要求把明確限制與範圍已變的決策分開，暫緩後不擴大工作。兩場皆為繁中模擬。RC6 與起點沒有同題實測，無法推算提升。  
V07 passed. V08 omitted unresolved decisions and assumed prior styling. RC7.1 separates constraints from decisions needing review and limits scope after deferral. No model retest or comparable RC6 or baseline trials.

RC7.1 本機 157 項，156 通過，1 項 Windows 符號連結略過。與 RC7 數量相同，較固定起點多 103 項。Skill 只有主指引與兩份記憶說明變更，已驗隔離辨識和雙語進度頁。  
157 tests, 156 passed and one Windows symlink skip. Same count as RC7, 103 more than baseline. Only the skill entry and two memory guides changed in the package. Verified isolated discovery and bilingual progress rendering.

## 歷史 · History · 2026-12-17 · RC7

**07 新手體驗 · P4 已驗 / Beginner experience · P4 verified**

原先只有手動產生的快照。新增可選本機同步與離線匯出，共用既有進度邏輯。Edge 在 390、1280 像素驗證資料變更、保留語言與展開階段、來源損壞時隱藏舊結果和恢復。無法代替人工驗收。  
The dashboard now supports optional local sync and offline exports with the same progress rules. Edge at 390 and 1280 px verified changes, language, expanded sections, stale-result suppression and recovery. Human checks remain separate.

157 項測試有 156 通過，1 項 Windows 符號連結略過。比 RC6 多 8 項，比起點多 103 項。9 個模組與 9 條依賴無警告。新增同步頁讓記憶核心影響候選從 23 變 25。隔離載入成功。  
156 passed of 157. One Windows symlink skip. Added 8 vs RC6 and 103 vs baseline. Audit clear across 9 modules and 9 edges. Impact candidates for the memory core increased from 23 to 25. Isolated discovery passed.

**03、08 對照與隔離驗收 / Comparison and isolation**　千檔合成案例中，加入正確的資料流後，20 個目標的漏列從 5 降為 0。未納入手填成本，無法推算其他專案。  
On a 1,000-file fixture, supplying correct flow declarations reduced misses from 5 to 0 across 20 targets. Manual entry cost excluded. No generalization.

**文件與剩餘項目 / Documentation and open work**　[操作與驗收紀錄](docs/RC7.md) · [獨立試用](TRY.html)。V07、V08 模型、真人和跨平台驗收未完成，未發布。  
See the guide and standalone exercise above. Independent model, human and additional platform trials remain pending. Unpublished.

## 歷史 · History · 2026-12-17 · RC6

**05 模組整合 · P3 已驗 / Integration · P3 verified**

原先各自查匯入與文件。新增唯讀預演，串接 Python 匯入、文件提及、測試、手填資料流與記憶取代提案。對記憶核心預演列出 23 個候選檔案。這是檢查範圍，未證明實際故障。尚需人工確認動態載入、其他語言與清單外關係。  
Previously imports and docs were reviewed separately. The read-only preview joins Python imports, mentions, tests, declared flows and replacement proposals. The memory example returned 23 candidates. Verify runtime behavior, other languages and unlisted files separately.

[影響圖 / Viewer](IMPACT.html) · [預演資料 / Preview](engineering/impact.json) · [驗收 / Checks](tests/test_impact.py)

149 項測試，148 通過，1 項 Windows 符號連結略過。較 RC5 多 10 項，較起點多 95 項。8 模組 8 依賴無架構警告。已驗隔離載入、雙語圖表 390 與 1280 像素。新增清單與操作說明。新版尚未發布，下一步 P4。  
148 passed of 149 with one Windows symlink skip. Added 10 vs RC5 and 95 vs baseline. Clean audit across 8 modules and 8 edges. Isolated loading and bilingual viewer at 390 and 1280 px verified. Added inventory and usage notes. Local only. Next P4.

## 歷史 · History · 2026-12-17 · RC5

**04 記憶與上下文 · P2 結構化回放完成，階段未完 / Memory and context · replay done, stage open**

原本 focus 只量單一任務，其他已定案的決策可能略過。新增 compact 同時核對全體和目前任務的字元門檻，保留限制、決策與依賴，必要時改用證據索引。既有快照格式不變，未刪除聊天。  
The new compact command checks global and scoped character thresholds, keeps decisions outside the focus component and indexes bulky evidence when helpful. Snapshot format unchanged. No chat deletion.

139 項中 138 通過，Windows 符號連結略過 1 項。較 RC4 增加 8 項，較起點增加 85 項。架構檢查與隔離載入通過。另用解壓包雙語核對「繼續」無法當確認碼、模擬核准後另存重讀。新增[量測說明與 V08](evals/RC5.md)。真實平台壓縮後的模型表現未驗，下一步 P3。  
138 of 139 passed, one Windows symlink skip. Added 8 vs RC4 and 85 vs baseline. Audit and isolated discovery passed. Extracted package rejected Continue as a confirmation digest and reloaded simulated approvals in both languages. Added measurements and V08. Live model compaction unverified. Next P3.

## 歷史 · History · 2026-12-17 · RC4

**06 模型行為驗證 · P1 工具完成，階段未完 / Model evaluation · helper done, stage open**

以前任一來源讀取失敗只報錯。現在分開讀取進度表與快照，保留可用線索，缺少來源時不判定完成。「繼續」只接回已同意的檢查。核可與記憶寫入未改。  
A single read failure used to end reporting. Independent reads retain evidence and leave completion unknown. Continue resumes agreed checks only. No approval or memory write changes.

131 項中 130 通過，1 項 Windows 符號連結略過。比 RC3 多 9 項，比起點多 77 項。架構檢查通過，隔離載入成功。新增[雙語備案與案例](evals/RC4.md)，V07 用三輪測試「繼續」。工具及案例格式已驗，模型表現未驗。下一步 P2。  
130 of 131 passed, one Windows symlink skip. Added 9 tests vs RC3 and 77 vs baseline. Audit and isolated discovery passed. V07 adds a three-turn Continue scenario. Helper and case formatting verified. Independent model behavior pending. Next P2.

## 歷史 · History · 2026-12-17 · RC3

[全局進度 / Project status](STATUS.html) · 07 新手體驗 / Beginner experience · P0 完成 / complete · P1 待辦 / next

**產品 / Product**　原本 next 只列待辦。現在 Skill 依進度表與記憶快照，分開回報本輪、階段與全案，列出影響、證據、限制、差異、下一步及決定權。證據版本過期會退回待核對。核可與記憶寫入流程未改。  
Previously next listed pending work. The skill now separates task, stage and project completion, reports impact, evidence, limits, deltas and the next decision, and flags stale evidence. Approval and memory writes are unchanged.

**驗證 / Verification**　unittest 共 122 項，121 通過，Windows 符號連結測試略過。比 RC2 的 112 項多 10 項，比起點的 54 項多 68 項。新增進度測試 10 項全過，架構檢查 7 模組、7 依賴無警告，隔離 Codex 可辨識 RC3。雙語頁面通過 Edge 390 與 1280 像素寬度、展開狀態及切換檢查。  
121 passed, one Windows symlink skip. 122 tests total, up 10 from RC2 and 68 from baseline. All 10 navigation tests passed. Audit clean across seven modules and seven edges. Codex discovered RC3 in isolation. Edge retained expanded sections across languages at 390 and 1280 pixels.

**文件與限制 / Documentation and limits**　新增雙語狀態頁、維護規則與交接入口。手動更新資料後需重新產生網頁。未重跑 RC2 模型評測，未驗長對話及真人使用。測試數只反映覆蓋範圍。  
Added a bilingual snapshot, maintenance instructions and handoff links. Regenerate after manual updates. No repeated live model benchmark, long-context or human trial. Counts describe coverage only.

## 歷史 / History · 2026-12-16

### RC2 · [LLM 實測 / Live evaluations](evals/live-rc2/README.md)

本次只補驗證紀錄，Skill 未改。RC2 六個可執行情境通過，另有一次受阻；RC1 只測 N，也通過。公開起點無同條件數據。無法推算版本進步幅度。既有 112 項程式測試與模型評分分開。

Evidence only. Six scorable RC2 cases passed plus one blocked attempt. RC1 also passed N. No comparable public baseline. No measured improvement claim. Model checks are separate from unit tests.

### RC2 · 核心串接 / Connected delivery

| 測試 / Tests | VG-00 | RC1 | RC2 | 較上版 / Delta | 較起點 / Total |
|---|---:|---:|---:|---:|---:|
| 總數 / Total | 54 | 98 | 112 | +14 | +58 |
| 通過 / Passed | 53 | 97 | 111 | +14 | +58 |
| 失敗 / Failed | 0 | 0 | 0 | 0 | 0 |
| 略過 / Skipped | 1 | 1 | 1 | 0 | 0 |

RC1 只會留下待驗清單。RC2 新增獨立 workflow 工具，單向依賴記憶核心，串接提案、指定檔案、預覽、核可摘要、實作版本與逐項驗證。檢查舊核可、換圖、測後改檔、失敗與漏測，未結事項保留。模組 5 → 6，直接依賴 5 → 6，未放寬舊規則。移除 workflow 時改人工核對，RC1 保留。雙語 Edge 暫存頁測按鈕事件、藍底白字與原操作；核可是模擬，並未測真實應用的搜尋服務或使用者體驗。Windows 略過符號連結測試。Codex 在乾淨測試專案辨識 RC2。

RC1 left pending checks open. RC2 connects reviewed decisions, target files, preview, approval digest and evidence to a new snapshot. The separate workflow module imports the memory core only. Six modules and six static edges. Manual review remains possible. Edge verified event output, colors and the original control in both languages with synthetic approval. Codex detected the isolated installation. One Windows symlink test skipped. No live coaching or backend validation. Supplied evidence and human authorization still require independent review.

### RC1 · 可攜雙語安裝包 / Portable bilingual package

| 測試 / Tests | VG-00 | VG-02d | RC1 | 較上版 / Delta | 較起點 / Total |
|---|---:|---:|---:|---:|---:|
| 總數 / Total | 54 | 90 | 98 | +8 | +44 |
| 通過 / Passed | 53 | 89 | 97 | +8 | +44 |
| 失敗 / Failed | 0 | 0 | 0 | 0 | 0 |
| 略過 / Skipped | 1 | 1 | 1 | 0 | 0 |

新增依任務輸出、重複欄位拒收、文件引用檢查、雙語交付指引、獨立示例。Windows 測試庫解壓縮後 Codex CLI 0.178.0-alpha.5 skills/list 顯示 repo 且 enabled。中英示例都省略 profile、保留限制及依賴。略過 Windows 符號連結。未驗真人教練效果、其他系統與平台上下文壓縮。早期內部文件仍部分單語。見 [短交接](HANDOFF.md)。

Added scoped context, duplicate-key rejection, documentation impact checks, bilingual delivery guidance and standalone examples. The extracted ZIP was listed as enabled in a clean Windows repository. Both samples omitted profile and kept protected constraints. One Windows symlink test was skipped. Live coaching, cross-platform behavior and platform compaction remain unverified. Some historical engineering notes remain single-language.

### VG-02d · 第 03 課 / Lesson 03

| 測試 / Tests | VG-00 | VG-02c | VG-02d | 較上版 / Delta | 較起點 / Total |
|---|---:|---:|---:|---:|---:|
| 總數 / Total | 54 | 84 | 90 | +6 | +36 |
| 通過 / Passed | 53 | 83 | 89 | +6 | +36 |
| 失敗 / Failed | 0 | 0 | 0 | 0 | 0 |
| 略過 / Skipped | 1 | 1 | 1 | 0 | 0 |

修正布林值被當成版本號的問題。雙語記憶工具只翻譯提示，同輸入的確認碼與輸出檔逐位元組相同。兩份語言範例及 101 份合成快照通過格式檢查。CLI 對頂層欄位與版本採更嚴格檢查，含額外欄位或浮點版本的舊檔可能被拒絕。Windows 略過符號連結案例，未測其他平台。

The CLI now rejects boolean revisions. The same input yields identical digests and saved bytes across languages. Both samples and 101 synthetic snapshots passed schema validation. Extra top-level fields and floating-point revisions may now be rejected. One Windows symlink check was skipped. Other platforms remain untested.

### VG-02c · 第 02 課 / Lesson 02

| 測試 / Tests | VG-00 | VG-02b | VG-02c | 較上版 / Delta | 較起點 / Total |
|---|---:|---:|---:|---:|---:|
| 總數 / Total | 54 | 80 | 84 | +4 | +30 |
| 通過 / Passed | 53 | 79 | 83 | +4 | +30 |
| 失敗 / Failed | 0 | 0 | 0 | 0 | 0 |
| 略過 / Skipped | 1 | 1 | 1 | 0 | 0 |

原先只能顯示中文備案。現在五個模組都支援 --lang zh-Hant 或 en，預設繁中。資料檔的 goal、fallback 從字串改成語言字典，舊資料仍能讀，直接讀新 JSON 的外部工具則需按語言取值。規則沒有放寬。Windows 符號連結案例略過，未驗其他平台。練習見 [LEARN.md](LEARN.md)。

Previously, manual advice was only available in Chinese. All five removal previews now share identical affected IDs and rules across languages. The reader accepts legacy strings. Consumers reading the new goal and fallback fields directly need to select a language. Windows skipped one symlink case. Other platforms were not tested.

### VG-02b · 第 01 課 / Lesson 01 · 2026-12-16

| 測試 / Tests | VG-00 | VG-02 | VG-02b | 較上版 / Delta | 較起點 / Total change |
|---|---:|---:|---:|---:|---:|
| 總數 / Total | 54 | 76 | 80 | +4 | +26 |
| 通過 / Passed | 53 | 75 | 79 | +4 | +26 |
| 失敗 / Failed | 0 | 0 | 0 | 0 | 0 |
| 略過 / Skipped | 1 | 1 | 1 | 0 | 0 |

[示意頁 / Demo](start.html) 從單語改為繁中、英文共用 5 個狀態與 40 組文字。Edge 390、1280 像素均驗過切換、暫緩、繼續、核可與交接。Windows 仍略過符號連結案例。尚未測實體手機，其他單語內容見 [小課 / Lessons](LEARN.md)。

The demo now shares five states and 40 labels across both languages. Edge passed the language-switching journeys at 390 and 1280 px. Windows skipped the symlink case. Physical phones and full repository parity remain unverified. Run the optional browser check from the root with Edge and playwright-core available via node engineering/check-demo.cjs.

## VG-02 歷史總覽 / Prior snapshot

| 指標 | VG-00 | VG-01 | VG-02 | 比上版 | 比起點 |
|---|---:|---:|---:|---:|---:|
| 測試總數 | 54 | 64 | 76 | +12 | +22 |
| 通過 | 53 | 63 | 75 | +12 | +22 |
| 失敗 | 0 | 0 | 0 | 0 | 0 |
| 略過 | 1 | 1 | 1 | 0 | 0 |
| 架構專項測試 | 0 | 0 | 12 | +12 | +12 |

## VG-02 · 2026-12-16 · 能預演移除的開發者自檢

先前需逐檔查閱。現在 [掃描器](engineering/audit.py) 從 5 個工具讀到 5 條內部直接匯入，這次規則內無告警。[預演](engineering/report.json) 顯示抽掉 git_context 會影響兩個上游工具，未實際刪除。另測循環、缺件、未登記、動態與外部匯入等。程式碼雜湊和規則摘要記在報告。新增決策理由、備案與 [Agent 里程碑](VIBECORE-ROADMAP.md)。未更改安裝用 Skill。

Windows Python 3.12.7 全套 76 項，42.149 秒，略過同一符號連結案例。代價是需要維護規則，工具無法識別所有動態關係與文件引用。未量測實際 Agent 正確率與成本。下輪先驗證文件引用失效。退回 VG-01 可使用保留的原版壓縮包另解開比對。

## VG-01 歷史總覽

| 指標 | VG-00 公開基準 | VG-01 核心原型 | 比上一功能版 | 從起點累計 |
|---|---|---|---|---|
| 自動測試總數 | 54 | 64 | +10 | +10 |
| 通過 / 失敗 / 略過 | 53 / 0 / 1 | 63 / 0 / 1 | +10 / 0 / 0 | +10 / 0 / 0 |
| 可執行的記憶操作 | 無此 CLI | 預覽、另存、重讀 | +3 | +3 |
| 需求取代後的連帶檢查 | 由教練判斷 | 沿已知依賴查直接與間接影響 | 新增程式檢查 | 同左 |
| 模型判斷正確率、真實 Token、真人完成時間 | 未測 | 未測 | 無法比較 | 無法比較 |

第一個功能版的上版就是起點。新增測試反映覆蓋範圍，不能推算產品效果提高幾成。

## VG-00 · 公開版

保留教練、只拿提示詞、按圖核可、Git 練習、恢復和交接。基準測試在 Windows、Python 3.12.7 執行。兩版都略過相同的本地符號連結案例。

## VG-01 · 需求取代與記憶封存

**使用者體驗**　「一顆改三顆」可先看提案。套用後需求升版，實作仍一顆，保留免費限制，藍色與白字對比待確認。原有證據進歷史。說「繼續」不構成核可。

**實際改動**　沿用原版全部既有檔案。忽略換行差異，既有檔中僅改 [Skill 入口](skills/vibecoding-for-beginner/SKILL.md)。新增 [核心](skills/vibecoding-for-beginner/scripts/vibecore.py)、[雙語指南](skills/vibecoding-for-beginner/references/memory.md)、[測試](tests/test_vibecore.py)、範例與示意頁。介面和核心還沒有連線。

**驗證與修正**　第一次回歸因缺少配對英文指南而失敗，補齊後重跑通過。將容量欄位改成 over_character_budget，避免跟核可混淆。核心測試涵蓋過期提案、間接影響、循環、失效引用及重開。詳見 [重跑方式](START.md)。

**量測限制**　100 次合成取代，101 份快照格式合格。完整 JSON 31,964 字元，current 493 字元。兩個數字來自同一份最終快照，未量測舊版對話。讀檔仍會載入完整 JSON。舊版沒有相同測例，所以不填跨版節省率。

**仍待補**　LLM 意圖只由 Skill 引導，尚無模型呼叫或自動查歷史決策。關係由人填入。確認碼能查資料變更，無法辨認誰同意。未支援多人同步、完成待驗項或自動清除聊天。

## VG-01a · 追蹤方式

新增本頁與維護說明。重跑按鈕預覽及 101 份快照驗證。未改核心，功能版數值沿用 VG-01。往後每次改進追加一筆，總覽保留固定基準與上一版。

## 下次要比較的三個問題

1. 同一份一顆按鈕的底稿，分別問「三顆如何」「再加三顆」「改成三顆」，模型能否區分討論、合計四顆與合計三顆？
2. 在相同模型、任務、底稿下比較只讀對話、加有效摘要、再查一條相關舊決策。記下誤判、額外提問、實際輸入 Token 和耗時。
3. 若舊決策和現況不同，能否指出差異、保留限制且沒有未經同意的寫入？
