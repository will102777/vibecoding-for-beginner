# 雙語候選版驗收｜Bilingual release checks

這是教練，不是權限管理器。可以先練一次、換題檢查，再到獨立資料夾使用真正的 Git。第一輪或第二輪成功，都不能代替本人獨立操作，也不代表原本的專案已經安全。

This is a coach, not an enforcement system. A correct answer, a simulated rescue, a matching Git history and independent recovery are **four different observations**. None of them establishes that a real project is safe to edit.

## 這次改了什麼？ What changed?

| 原本 / Before | 現在怎麼重測 / What to verify now |
| --- | --- |
| 從候選版下載卻拿到主分支。 A fixed archive link left the branch. | 在目前分支根目錄用 Code → Download ZIP，核對解壓後有語言按鈕。 For reproducible tests record the exact commit and use its archive. |
| 五關後只能重玩。 Only replay after the quiz. | 不看解答，保住未存筆記、還原音樂卡、重開確認。 Check that version 2 is still visible after the rescue. |
| 縮小畫面可能看不到答錯原因。 Feedback could disappear below the fold. | 320 × 480 下答錯、再試、答對；檢查提示、焦點、下一步。 Repeat with enlarged text and keyboard only. |
| 手機連點可能誤重玩。 A second tap could erase the result. | 在最後答案同位置快點兩下，確認結果保留。 Choose replay deliberately; check that keyboard activation still works. |
| 只有中文例句通過檢查。 Chinese-only sample. | 以同一語言從頭練到尾，英文加 `--lang en`。 Use both languages separately. Mixing them within one history must not pass. |

## 證據與限制 / Evidence and limits

2026-12-13 本機候選版。對照基準為 `a132cdce0cdc23b70039291b18d0ba0b3a94d05a`；[舊版 CI](https://github.com/will102777/vibecoding-for-beginner/actions/runs/49106438667) 結果只算舊版。新版請看[對應提交的 Checks](https://github.com/will102777/vibecoding-for-beginner/actions/workflows/check.yml)。

- Linux：從根目錄跑 `python -B -m unittest discover -s tests -v`。原本 41 項；雙語版 52 項在本機 Python 3.12 與 3.13 都通過。 These include real disposable Git repositories, note preservation, packaged references and blind rubric separation. Tests need Git and Python 3.10+, not a live model.
- 本機瀏覽器另驗，非上述 CI。測試的 `practice.html` SHA-256 為 `3198107ac7bf019d1830b0e062713e0db3970600bf4dc7ef53a450d1c603d1ae`。 Chromium, Firefox and WebKit on Linux each completed both language paths at 320×480, 390×844, 844×390 and 1280×720. Both desktop guides were reachable without JavaScript. These are scripted observations, not physical iPhone, screen-reader or learner trials.
- 對照：音樂卡完成後同座標連點，早期原型在 Chromium 的兩語系 × 五種尺寸均誤重玩。新版在相同十組完成頁連點三下仍保留結果。 This fixes a reproduced gesture issue; it is not a guarantee about all devices.
- 有測試技能清單辨識，不代表每個模型都能正確選用。升級後請完整重啟 Codex，技能清單即使顯示已載入，也可能仍保留舊版。沒有架設公開試玩站、追蹤碼或使用者成效統計。 Restart Codex after an upgrade; a listed skill can still be cached. Skill discovery is not proof of coaching quality. No child or beginner success rate is claimed.

**支援範圍 / Support scope:** 僅支援 Codex。三平台 CI 檢查套件與本機小工具，不等於三平台 Codex 對話或所有 Git 版本都已驗證。 Codex only. The OS matrix exercises the package and local tools, not live Codex conversations or every Git version.

## 發布前 / Before merging

1. 核對 PR 的確切提交和 Linux、Windows、macOS 三組結果。 Check the archive against that commit. Never unpack onto a project with pending changes.
2. 請新手用假資料獨立試一次，記錄哪一步需要別人提醒。 Ask a volunteer to try a new example in a disposable folder. Distinguish “saw it”, “followed along” and “did it unaided”. Skip private paths and account information.
3. 先確認雙語說明、練習和安裝，再評估合併或發版。 Confirm both README routes, open the offline practice and verify skill discovery in a clean test project. Keep release, hosting and promotion separate decisions.

References: [GitHub source archives](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives) · [Git revert](https://git-scm.com/docs/git-revert) · [Accessible status messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html).
