# Call Audit 知識庫實作交接：START HERE

- 狀態：`PRODUCER_FROZEN_TEAM_HANDOFF_2026-11-06`
- 範圍：可攜式工程交接；不是已匯入、已整合或可上線聲明。
- 已定方向：**共用搜尋入口，文件證據與報表結構證據分開呈現**。

## 團隊第一個任務

先做「現況發現與映射」，不要直接匯入：由 call audit 技術負責人會同 App、資料、ACL／資安及 LLM 平台 owner，查清現行應用的真實資料流、儲存 schema、身分／ACL、搜尋介面、LLM Task API、部署與回復方式；交付一份 `current-state-map`、一份 `proposed-mapping`、一份有 owner 的 `gap-register`。未知項保持 gap，不自行發明 endpoint、CLI、migration 或 table。

上述 mapping 通過內部技術／資安檢視後，才實作**隔離的 import staging**；staging 先產生 receipt 與逐項狀態，再做文件 anchors、CAIS 結構抽取，最後才接搜尋。收檔成功、抽取成功、語意驗證、可搜尋與啟用是五個不同狀態。

## 會收到的檔案

| 類別 | 檔案 | 用途／限制 |
| --- | --- | --- |
| 文件來源 | `知識庫-法遵.zip`, `知識庫-電腦稽核.zip` | 可進文件 staging；保留 ZIP/member occurrence、ACL、版本與 coverage |
| CAIS 結構來源 | `TS0009-TS0009+輔助報表參數-BASE_20261008.xlsx` | 只做報表／SQL 結構；不執行 SQL、不取資料列 |
| 規則／描述來源 | `report_km.txt` | 報表用途與 deterministic/rule inference 依據；需帶行號與 hash |
| 歷史參考 | `CAIS交接包-2026-11-06.zip` | **reference-only，永不進知識索引**；只供查決策沿革 |
| 收檔 metadata | [source manifest](../../workflow/team-handoff/source-manifest.json)、[member manifest](../../workflow/team-handoff/member-manifest.jsonl) | 以原檔 hash、member、角色與 baseline count 對帳；不以檔名猜 currentness |
| 首次匯入程序 | [first import runbook](../../workflow/team-handoff/first-import-runbook.md) | 隔離 staging、receipt、reconciliation、失敗與 rollback 的作業契約 |
| 回傳契約 | [import receipt requirements](../../workflow/team-handoff/import-receipt-requirements.md) | 定義 source/import/activation/rollback receipts 與 `NOT_RUN/null` 語意；不是內部 API/schema |

四個可匯入原檔與歷史參考 ZIP 要分區交付；設計文件不包含或重包 raw payload。190 members、178 unique bytes、269 reports、525 Base/Data units 都是這次 snapshot 的 reconciliation baseline，不是永久 hard-coded 限制。

## 必守邊界

1. 原檔 immutable；所有結果綁 source/member hash、版本、locator、transform/parser/rule version 與 run ID。
2. 相同 content hash 可避免重複抽取，但不得合併 member/library provenance 或 ACL，也不得洩漏無權 duplicate location。
3. 文件知識至少分內規、外規／框架、歷史缺失、計畫／草稿、表單／調閱、control/curation；後三類不得冒充現行規範。
4. CAIS 正式知識預設只有 `source_fact`、`deterministic_derived`、`rule_inferred`、`human_verified`；模型候選只可進隔離 review queue。
5. observed join 不是 key/cardinality/grain；parser AST 也不是語意正確。舊三列排除清單與 496 AST 數都不能當驗收結果。
6. ACL 在取出 evidence 或送入模型前執行；currentness/coverage 不明就顯示 unknown、拒答或送人工。
7. 未通過 golden evaluation、activation approval 與 rollback rehearsal 前，不得把 staging 標成 active。

## 建議閱讀與執行順序

1. 本檔 → [實作工作單](implementation-work-orders.md) → [包裝索引](package-index.md)。
2. 閱讀已接受的 [研究規劃](../continuation-research.md)、[來源身分](../source-identity-audit.md) 與 [獨立驗收](../../assurance/research-acceptance.md)。
3. 依 Workflow [首次匯入程序](../../workflow/team-handoff/first-import-runbook.md) 完成 dry receipt；不要先寫入 active index。
4. 按 WO-00～WO-07 執行；每單完成都回傳 output、evidence、未解 gaps 與 owner approval。

## 可直接貼給接手團隊的 brief

> 目標：在不改動原檔、不假設現有 API/schema 的前提下，為 call audit 建立共用搜尋，並把文件證據與 CAIS 報表結構證據分開呈現。第一步請查明現有 App、儲存、ACL、LLM Task API、部署／rollback 介面，提交 current-state map、proposed mapping 與 gap register；經內部檢視後才做隔離 staging。首次匯入使用四個核准來源與 manifests，CAIS 歷史交接 ZIP 只供參考、禁止索引。每一筆需有 source locator、evidence class、coverage/currentness、ACL 與 receipt state；不得執行 SQL／巨集／公式，不得把 parser success 當語意正確。完成 staging、文件 anchors、CAIS deterministic 結構、分證據搜尋、golden evaluation 與 activation/rollback gate 後，再由指定 product/security/operations owner 決定是否啟用。
