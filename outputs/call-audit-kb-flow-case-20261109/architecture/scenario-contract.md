# Scenario Contract — `intake-v0.1`

- Engagement ID: `call-audit-kb-handoff-research`
- Stable task: `call-audit-kb-handoff-research/intake-solution-architecture`
- State: `FROZEN_J1_TRUST_PASS_2026-11-06`
- Objective: 讀懂已核准的階段性分析、CAIS 交接與來源檔，續研 call audit 後續實作所需的知識庫功能，形成可追溯的功能分區、研究路線與少量實質確認點。
- Consumers: 需求決策者、call audit 產品／工程、知識管理、稽核內容 owner、模型／平台與獨立驗收角色；不綁個人身分。

## In scope

1. 核對 CAIS 交接包的現行／歷史／草稿／失效證據與決策權威。
2. 盤點法遵與電腦稽核文件、說明檔、CAIS 報表參數檔的格式、抽取可行性與應扮演的知識角色。
3. 將「文件型引用知識」與「報表／SQL 結構知識」分開建模，再規劃共同查詢、出處、版本、權限與更新能力。
4. 定義續研及日後實作需要的功能、證據、驗收與晚綁介面；保留來源事實、衍生事實與推論的差異。
5. 明列哪些既有決定可保留、哪些只屬舊團隊程序、哪些因本次來源快照不同而須重驗。

## Out of scope

- 本輪不修改 call audit 應用、不實作 ingestion／SQLite／prompt／API、不部署、不連業務資料庫、不執行 SQL、巨集或交接包程式。
- 不把文件內容轉成法規、稽核、發行或最終業務判斷；不自行決定規則門檻。
- 不宣稱任何模型、context、batch、concurrency、latency、effectiveness 或 production readiness 已通過。
- 不把舊組織角色、停工程序或待 WOW 核的歷史題目自動升格為本次產品需求。

## Approved workload and source identity

| Source | Classification for this task | Observed role | Identity / limitation |
| --- | --- | --- | --- |
| `CAIS交接包-2026-11-06.zip` | `USER_APPROVED_ANALYSIS_INPUT` | 決策、方案、核稿、靜態程式與歷史證據 | 132 members；包內 131/131 manifest hashes match；包裝完整不代表設計或 runtime ready |
| `知識庫-法遵.zip` | `USER_APPROVED_ANALYSIS_INPUT` | 文件型知識候選 corpus | 82 members、81 distinct byte hashes；格式／抽取已對帳，視覺與 currentness 仍待後續 |
| `知識庫-電腦稽核.zip` | `USER_APPROVED_ANALYSIS_INPUT` | 文件型知識候選 corpus | 108 members、97 distinct byte hashes；含 legacy DOC、DOCM、TXT、XLSX；巨集／公式未執行，視覺與 currentness 仍待後續 |
| `report_km.txt` | `USER_APPROVED_ANALYSIS_INPUT` | CAIS 欄位與用途說明的規範來源候選 | SHA-256 `1421945273a2...` 與交接 scope 所引說明檔相符 |
| `TS0009-TS0009+輔助報表參數-BASE_20261008.xlsx` | `USER_APPROVED_ANALYSIS_INPUT` | CAIS 結構抽取來源候選 | SHA-256 `49aec21be7e7...` 與 scope 所引舊去識別檔 `f3ba2fe0daaa...` 不同；同列欄數不能證明同快照 |
| 既有 `dept-knowledge-wiki-gemma4-12b-v0.1` | `APPROVED_DESIGN_BASELINE` | 引用式知識庫比較基線 | 設計 contract 已接受；真實效果未跑、routing denied、production no-go，不可繼承 operational PASS |

## Representative functional workload

- 文件型：使用者提出查核問題，系統只從有權限且版本有效的文件片段形成答案，逐項回到可驗證原文位置；找不到、相互矛盾、來源過期或圖片／表格未覆蓋時明確拒答或送人工。
- 結構型：使用者查某報表用途、使用哪些 table／欄位、實際 SQL 寫出的 join／alias／條件結構、來源與狀態；系統不查詢資料列、不把觀察到的 join 宣稱為主外鍵。
- 聯合型：從查核主題導向相關制度文件與 CAIS 報表結構，兩邊各自保留 provenance、版本、權限與證據強度，不將跨域關聯冒充來源事實。

## Resource envelope

- Production design boundary: company-owned Python + SQLite + LLM Task API.
- Source scale observed so far: 190 archive members plus one standalone workbook and one explanation text; CAIS workbook structure observed as 269 report rows and 23 columns, but snapshot equivalence to the old scope is not established.
- Source formats: PDF, XLSX, DOCX, DOCM, DOC, TXT. Text/table/image coverage is source-review evidence, not assumed.
- Vector database decision: `DEFERRED`; the older baseline used SQLite FTS5 + hierarchical navigation and no vector database, but this engagement has not re-approved that constraint.
- Configured context ceiling: `UNKNOWN_FOR_THIS_ENGAGEMENT`; any project-level `131072` value is metadata only.
- Measured capacity / task fit: `NOT_YET_MEASURED`; no model configuration is eligible from this intake alone.
- Actual LLM Task API, ACL, corpus lifecycle, storage, OCR/vision and current app interfaces: `UNKNOWN / DEFERRED`.

## Expected research artifacts

- This intake family and `continuation-research.md` under `engagements/call-audit-kb-handoff-research/architecture/**`.
- Source coverage ledgers under `architecture/source-review/**`.
- If the user later approves a full implementation-ready design, downstream owners produce version-pinned Capability, Workflow, Task Contract and Assurance families after J1; this intake does not self-accept them.

## Readiness boundary

This contract is ready for independent trust/completeness review when the four intake files exist. It does not authorize implementation or claim that the supplied source is complete/current for production.

## Freeze record

- Independent review task: `call-audit-kb-handoff-research/review-intake-trust`
- Verdict: `PASS` (reported as `DONE_WITH_CONCERNS`; concern was a stale coordination note, not a contract defect)
- Frozen scope: research continuation and implementation planning only; no J2–J6 or production-readiness claim.
- Post-freeze product resolution (2026-11-06): 使用者選定「共用搜尋，文件與報表證據分開呈現」。這落在既有聯合型 workload 內，不擴張為 implementation authorization；詳細 UX/API 仍 deferred。
