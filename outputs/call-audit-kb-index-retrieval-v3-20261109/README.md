# call audit 知識庫：多索引檢索與 LLM 交接設計 v3

日期：2026-11-09。這份交接包延伸已接受的 v2 匯入／查詢生命週期，提供資料分類、片段檢索、LLM 任務交接及證據檢視頁的設計規格。

## 建議閱讀順序

1. [同一個金 AML 案例的逐步 Input / Output](engagements/call-audit-kb-handoff-research/task-contracts/index-retrieval-v3/worked-aml-handoffs.md)
2. [來源支持的索引分類與流程需求](engagements/call-audit-kb-handoff-research/architecture/index-retrieval-v3/taxonomy-and-flow.md)
3. [完整 JSON 交接範例](engagements/call-audit-kb-handoff-research/task-contracts/index-retrieval-v3/examples/worked-aml-handoffs.json)
4. [整合交付清單與未決介面](engagements/call-audit-kb-handoff-research/architecture/index-retrieval-v3/solution-manifest.md)
5. [首次匯入操作規劃](engagements/call-audit-kb-handoff-research/workflow/team-handoff/first-import-runbook.md)
6. [獨立內容驗收](engagements/call-audit-kb-handoff-research/assurance/index-retrieval-content-review.md)

## 交付範圍

- 共用搜尋；文件與報表／資料證據分組呈現。業務語意訪談在匯入／維護進行。
- v3 是來源走查與設計範例，沒有宣稱已發布知識庫、已執行模型、資料庫 SQL 或已實作 URL。
- SQL 是草稿，實際欄位語意、版本、權限、參數及執行環境仍待綁定；模型能力與容量尚未量測。
- 原始 ZIP、PDF、工作簿等由原交接來源另行提供，本包只含設計與來源清單。
- 歷史 flow-page/sql-drafts.md 僅沿用 SQL 證據；其中舊有查詢時訪談安排已由 v2/v3 取代。
- 保留 repository 相對目錄以維持文件連結。SHA256SUMS.txt 核對本包檔案；後續整合／ZIP 驗收報告另交，避免報告與 ZIP 雜湊互相引用。
