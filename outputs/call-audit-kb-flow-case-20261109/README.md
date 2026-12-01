# Call Audit 流程頁面與個金 AML 案例交接

先讀 [逐步案例：每一步的輸入與輸出](workflow/flow-page/worked-case-trace.md)。

- [流程頁面功能需求](architecture/flow-page/flow-page-requirements.md)
- [案例與業務釐清設計](architecture/flow-page/case-walkthrough.md)
- [步驟、狀態與輸入輸出契約](workflow/flow-page/step-contracts.md)
- [三份 SQL 草稿、來源欄位與未綁定參數](workflow/flow-page/sql-drafts.md)
- [原有實作交接入口](architecture/team-handoff/START-HERE.md)
- [原有首次匯入手冊](workflow/team-handoff/first-import-runbook.md)
- [五份原始資料清單](workflow/team-handoff/source-manifest.json)

本包包含新增需求與案例，以及原有研究／交接佐證的逐 byte 副本。五份原始資料仍需另附。20261106 原交接 ZIP 保持不變。

這是功能設計與案例草稿；尚未實作 UI、對接資料庫或執行 SQL。DM2024 的業務釐清維持未決，其他三份草稿維持 DRAFT_UNBOUND。各文件狀態及界線以 owner 文件為準。

檔案校驗見 [PACKAGE-SHA256SUMS.txt](PACKAGE-SHA256SUMS.txt)。本次獨立驗收報告另外提供，避免與 ZIP 雜湊形成循環。
