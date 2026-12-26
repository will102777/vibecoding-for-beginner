# VibeGuard 2.0 RC7.4 · 短交接 / Short handoff
共同版本是 GitHub main。先讀 [RC7.3 歷史交接](docs/VibeGuard-2.0-RC7.3-HANDOFF.md) 與 [協作方式](CONTRIBUTING.md)。先交付雙語 Skill，暫停教學。使用者要恢復上課時再從第 3 課練習開始。Agent 只是構想。不用載入整段對話。
GitHub main is the shared baseline. See the handoff and contribution guide above. Lessons are paused at the lesson 3 exercise. An autonomous agent is optional. No chat replay needed.

[跨裝置接手 / New machine](README.md) · [308a134 三平台驗證 / Windows, Ubuntu and macOS passed](https://github.com/will102777/vibecoding-for-beginner/actions/runs/51918329196) · 正式發行仍待決定。Stable release pending.

- 09 新手體驗仍待自然觀察。10 已有離線打包及核對工具。例行用 progress.py --brief。直接以簡短文字交代進度，不要求點連結或答題。V08 複測通過。Stage 09 requires first-time learner observations. Stage 10 has offline packaging and verification. Use progress.py --brief. Use brief chat updates without required links or quizzes. V08 retest passed.
- 入口 / Entry　[安裝與驗收 / Installation](RELEASE.md) · [Skill](skills/vibecoding-for-beginner/SKILL.md)
- 基準 / Base　001c4ba → VG-02d → RC1 → RC2 → RC3 → RC4 → RC5 → RC6 → RC7 → RC7.1 → RC7.2 → RC7.3 → RC7.4 候選 / candidate. [比較 / Comparison](PROGRESS.md)
- 本版 / Scope　同一 Skill 支援雙語教練、提示詞模式、交接、需求封存、按任務讀取與依賴預演。Bilingual coach, prompt-only mode, handoff, replacement archive, scoped context and impact preview.
- 限制 / Limits　單人快照，手填關係，不自動清除平台記憶。Single writer, declared dependencies, no platform history deletion.
- 交付 / Delivery　需求更新後用 workflow.py 追蹤核可、底稿、實作與驗收，next 僅提供待辦提示。Track approvals, targets and evidence with workflow.py. next is advisory.
- 結果 / Result　RC7.4 Windows 解壓測試 173 通過、1 略過。已驗隔離安裝與雙語 Edge 示範，核可為模擬。RC7.4 Windows clean extraction 173 passed, 1 skipped. Isolated installation and bilingual Edge fixture verified with synthetic approval.
- RC2 [模型實測 / Live checks](evals/live-rc2/README.md)　六題通過，另有讀檔受阻。[RC4 失效測試 / Fallback checks](evals/RC4.md) · RC2 had six passes and one blocked attempt. RC7 was a local checkpoint. [記憶測試 / Memory tests](evals/RC5.md)
