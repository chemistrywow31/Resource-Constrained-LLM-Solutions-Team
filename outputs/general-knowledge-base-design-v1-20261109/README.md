# 通用知識庫功能設計 v1

這份設計提供跨領域知識庫可重用的核心流程、採用前提、選配能力及整合契約。所有範例皆為合成中性資料；實際分類、語意、介面、權限及模型容量由採用者綁定。

## 閱讀入口

1. [通用設計主文件](architecture/generic-design.md)
2. [採用前提與導入檢核](architecture/adoption-checklist.md)
3. [整合清單與驗收狀態](architecture/solution-manifest.md)
4. [匯入與檢索流程](workflow/ingestion-and-retrieval.md)
5. [任務交接契約與範例](task-contracts/task-contracts.md)
6. [獨立內容檢查的目前結論](assurance/content-review.md#current-aggregate-verdict-and-finding-closure)

文件核心可獨立運作，結構化資料與查詢草稿是選配。技術選擇屬參考實作設定，不是所有知識庫的必要條件。此交付是功能設計與合成範例驗證，沒有執行模型、匯入實際知識庫或操作目標系統。

SHA256SUMS.txt 可核對每個檔案。最終整合與 ZIP 驗收報告另行提供，避免報告與套件雜湊互相引用；包內的 frozen/pending 標記表示文件凍結當時的階段。
