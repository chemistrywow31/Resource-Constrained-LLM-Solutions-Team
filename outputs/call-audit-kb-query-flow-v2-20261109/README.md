# Call Audit 知識查詢流程 v2

請先讀 [個金 AML 實際查詢走查：每步 Input / Output](workflow/flow-page-v2/query-walkthrough-v2.md)。

- [修正後需求：知識匯入與知識查詢分流](architecture/flow-page-v2/requirements-v2.md)
- [三份既有 SQL 草稿與來源對應](workflow/flow-page/sql-drafts.md)
- [首次匯入手冊](workflow/team-handoff/first-import-runbook.md)
- [原始資料清單](workflow/team-handoff/source-manifest.json)

**本版生命週期以 v2 為準**：業務 owner 訪談在知識匯入／整理階段完成；查詢只釐清本次需求，知識缺口送回維護佇列，查詢不等待訪談。舊 flow-page 的 FP-S04I 查詢訪談節點已退役；舊文件與驗收報告保留為歷史證據。

本包仍是研究示範與需求設計，沒有已發布知識庫或實作 UI；三份 SQL 維持 DRAFT_UNBOUND / NOT_RUN。五份原始資料另附，既有 ZIP 不變。

所有 owner 文件逐 byte 複製。[PACKAGE-SHA256SUMS.txt](PACKAGE-SHA256SUMS.txt) 提供校驗；本版獨立 delta review 報告另附，避免雜湊循環。
