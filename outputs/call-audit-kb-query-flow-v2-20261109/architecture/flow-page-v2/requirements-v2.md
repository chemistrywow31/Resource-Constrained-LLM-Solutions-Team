# 知識匯入與知識查詢分流需求 v2

- 狀態：`PRODUCER_FROZEN_PENDING_INDEPENDENT_DELTA_REVIEW`（design correction only）。
- 修正目的：知識 owner 訪談只發生在匯入／知識整理生命週期；一般查詢不得臨時找 owner、等待回覆或把沉默當確認。
- 範圍：功能需求與個金 AML 查詢示例，不是已發布知識庫、UI/API/schema、SQL 執行或 production readiness。
- Workflow 的逐步實例與 SQL 入口：[query-walkthrough-v2.md](../../workflow/flow-page-v2/query-walkthrough-v2.md)。

## 1. 兩條生命週期

| 生命週期 | 主要輸入 | 主要輸出 | 可否訪談 owner |
| --- | --- | --- | --- |
| 知識匯入／整理維護 | 原始文件、報表 metadata、版本與既有 gap | 經驗證、帶版本/範圍/ACL 的 `PUBLISHED` 知識；或保留待補 gap | 可以；只在此處由 business/data/content/security owner 核實 |
| 知識查詢 | 使用者本次問題、日期/範圍/輸出偏好、已發布知識 | 文件證據、資料對應、檢核計畫、SQL 建議與可見 gap | 不可以；只釐清本次需求，不釐清長期業務規則 |

查詢遇到缺少的業務知識時，建立 `curation_gap` 送回匯入維護佇列；依賴該知識的分支停止，但其他有證據的分支繼續，查詢不等待 owner。

## 2. 匯入／知識整理流程（I01–I06）

| ID | Input → Output | Owner / gate |
| --- | --- | --- |
| `I01` 來源登錄 | 檔案、member、hash、source role、ACL → immutable source occurrence/version record | 知識維護人員；來源身分或 ACL 不明則不發布 |
| `I02` 結構抽取 | 已登錄來源 → page/cell/paragraph anchors、報表用途、physical/output lineage facts | ingestion owner；抽取不完整保留 coverage state |
| `I03` 語意草案 | 抽取 facts + 既有 published knowledge → proposed meaning、衝突、版本候選、owner questions | 知識維護人員；LLM hypothesis 只能形成問題，不能成正式知識 |
| `I04` Owner 核實 | 去重問題、來源證據、影響範圍 → owner-confirmed answer 或 unresolved gap | business/content owner 核控制意圖；data owner 核 tables/codes/keys/grain；security owner 核 ACL |
| `I05` 發布前審查 | answer、source/schema/rule versions、scope、ACL、review receipt → `VERIFIED` 或退回 | reviewer；缺版本、證據或權限即 fail closed |
| `I06` 發布／取代 | verified record → `PUBLISHED` version；舊版轉 `SUPERSEDED/WITHDRAWN` 且仍可追溯 | publisher；不得覆寫歷史或把單次 user intent 升為規則 |

可重用業務語意至少綁 report/predicate、source/schema/rule versions、業務範圍、answer owner/evidence、ACL、有效與待覆核狀態；任一版本或 scope 改變即重新進 I03–I05。

## 3. 一般知識查詢流程（Q01–Q08）

| ID | 為何／本案 Input → Output | 本案結果與下一條件 |
| --- | --- | --- |
| `Q01` 本次需求 | 只確認這次要查什麼；「找個金 AML 規範、既有 tables，建議數支 SQL」+ 未指定日期/輸出格式 → 個金、文件+報表證據分開、SQL preview、日期未綁 | 不問長期規則；必要時只追問本次日期、輸出欄位或抽樣目的 |
| `Q02` 文件知識檢索 | query scope + published policy index → 規範卡、版本、頁碼、authority/currentness | 本案 demo 從核准快照找到 C006、C014、C051、C054/C055；C069 僅待上傳版本候選 |
| `Q03` 報表／資料檢索 | query scope + published report/data index → report purpose、cell locator、physical source、output relation、semantic gaps | workbook rows 63/240/242/244 命中 DM2024、ZZ0002、ZZ0004、ZZ0006 |
| `Q04` 證據配對 | Q02 文件卡 + Q03 資料卡 → control/data match、版本/適用性、`SUPPORTED/UNBOUND/UNSUPPORTED/CURATION_GAP` | DM2024 原樣排除個金，理由與 reuse 為 `CURATION_GAP`；不是 table blacklist，也不在查詢中移除 filter |
| `Q05` 檢核計畫 | 可支持 matches + gaps → 有來源的 checks、預期 grain、參數與 unsupported list | 建立 ZZ0002 設定/資料品質例外、ZZ0004 高風險/SAR 脈絡、ZZ0006 警示前案件脈絡三個候選；DM2024 適配不生成 |
| `Q06` SQL 建議 | check plans + published field semantics + 本次日期/scope → SELECT drafts、lineage、parameters、limitations | 沿用 Q-01/Q-02/Q-03 三份 `DRAFT_UNBOUND`；日期、個金代碼、live schema、grain、ACL 仍未綁定 |
| `Q07` 靜態驗證 | exact drafts + dialect/parser version → grammar/statement receipt、錯誤或通過 | 三稿均一個 Select AST、query-only；schema/semantic/performance/result 全部 `NOT_RUN` |
| `Q08` 回覆與 gap 回送 | 文件/報表證據、drafts、receipts、gaps → 使用者答案 + curation-gap refs | 立即回三份草稿與限制；DM2024 gap 送 I03/I04，查詢不等訪談；execution 仍 `NOT_RUN` |

`Q01–Q08` 每步都要顯示 input refs、output refs、來源/版本、採用/排除理由、狀態、ACL/masking 與下一條件；缺 ACL 時 fail closed。查詢只讀同 scope/version 的 `PUBLISHED` 語意，不得把 research note 或 model hypothesis 偽裝為已發布知識。

## 4. 本案正常回覆摘要

**輸入**：個金 AML 相關規範 + 既有資料來源 + 數支 SQL 建議。

**輸出**：

1. 文件證據：C014 pp.26–29/33–42、C054 pp.17–18、C055 pp.42–47 支持監控與持續/定期審查背景；C006/C051 提供 KYC/名單掃描 anchors，但 currentness 仍需 published version metadata。
2. 資料證據：ZZ0002 的 source-observed physical lineage包含 AML customer + deposit、output relation=`ZZ0002`；ZZ0004 包含 AML customer + SAR case、output relation=`ZZ0004`；ZZ0006 包含 SAR case/scenario + deposit/stop/illegal-report sources、output relation=`ZZ0006`。這些不是 live schema 證明。
3. SQL 建議：三份既有 SELECT preview 分別做設定/資料品質例外、高風險/SAR 脈絡、警示設定前案件脈絡抽樣；皆 `DRAFT_UNBOUND/NOT_RUN`，完整入口見 [Workflow Q06](../../workflow/flow-page-v2/query-walkthrough-v2.md#q06--draft-sql)。
4. 明示缺口：DM2024 排除個金的理由與 source reuse 尚待知識整理；申報時效、強制 KYC 逾期、名單掃描時效均缺足夠資料對應，不產生 SQL。

這就是本次知識查詢的完整結果；訪談是後續知識維護工作，不是使用者取得上述答案的前置條件。

## 5. Published 模式與本次 demo 必須分開

- **預期正式運作**：Q02–Q06 只消費 `PUBLISHED` 且 ACL 可見的文件、版本、控制語意與資料字典；輸出引用 published record/version。
- **本次實際狀態**：來源是核准研究快照，尚未證明已匯入或發布；因此用 `RESEARCH_DEMO_EVIDENCE`、`DRAFT_UNBOUND`、`CURATION_GAP`、`NOT_RUN`，不得顯示 confirmed semantics。

## 6. v1 生命週期取代規則

- [v1 requirements](../flow-page/flow-page-requirements.md) 與 [v1 case](../flow-page/case-walkthrough.md) 保持 immutable historical evidence；本 v2 只取代「查詢時訪談」的生命週期設計。
- `FP-S04I` 從 active query path 退役；其未解 DM2024 問題移到 I03/I04。舊 attempt、package、hash 與三份 SQL 不改寫。
- 新 portable package 必須帶相對連結、checksums 與 supersedes 關係；獨立 delta review 驗 IQ01–IQ05。這不是新的 full J2–J6/runtime gate。
