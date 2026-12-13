# 安全通報

一般教案、腳本或測試錯誤可走 [一般回報格式](.github/ISSUE_TEMPLATE/bug_report.md)。若問題可能造成未授權存取、資料外傳或不預期的檔案寫入，請先不要在公開議題貼詳細內容。

若 GitHub 的 Security 頁面有私人漏洞通報入口，透過該入口與維護者聯繫。若入口尚未設定，請透過已確認的私人管道詢問維護者；找不到安全管道時先不要公開完整細節。可先備妥受影響的提交、平台、影響描述、目前可避免觸發的安全做法及可聯繫方式。不要提供真實憑證、私人資料、完整內部日誌，或需操作真實服務才能驗證的材料。

初始化和練習工具只適用自己信任、沒有其他程序同時改動路徑的本機工作區。路徑預檢與排他建立降低誤寫風險，不是隔離不可信資料夾的沙盒，也不承諾跨檔案原子寫入。不要把這些工具加到處理不可信檔案的共享服務。前置預檢不過不寫入；遇到執行期間錯誤會保留已完成的安全寫入並列出結果，請先核對再重跑。

## Reporting in English

Do not post private data, credentials, internal logs or sensitive reproduction details publicly. Use GitHub’s private vulnerability reporting option if enabled, otherwise contact a verified maintainer privately. If no safe channel exists, withhold sensitive details. Prepare the affected commit, platform, impact, safe workaround and a contact method. Use the [ordinary issue template](.github/ISSUE_TEMPLATE/bug_report.md) for non-sensitive bugs.

The helpers are for trusted, local folders that are not being modified concurrently. They are not a sandbox for unknown repositories or an atomic multi-file transaction. After a write error, inspect the reported files before retrying.
