# 第一批匯入 Receipt 要求

- Artifact class: logical handoff/report requirements, not an application database schema, API payload or migration.
- Source baseline: [source-manifest.json](source-manifest.json)
- Corpus baseline: [member-manifest.jsonl](member-manifest.jsonl)
- Run sequence: [first-import-runbook.md](first-import-runbook.md)

## Receipt 分層

團隊至少回傳四份可交叉連結的 receipt：

1. `source-receipt`：五檔接收、bytes/hash、archive safety 與 snapshot identity。
2. `import-receipt`：member/content/report/program/extraction/structure work-item 狀態與 lineage。
3. `activation-receipt`：實際可搜尋 scope、gate evidence、owner decision、版本與 exclusion。
4. `rollback-receipt`：rollback target、執行/驗證狀態；第一批沒有 prior active 時明列 `no_active_snapshot`。

具體檔名、儲存系統與 API 由團隊綁定；上述是邏輯責任分離。

## 共同識別與 lineage

每份 receipt 必須包含：receipt/run/batch identity、parent run、manifest version/hash、source snapshot hashes、工作開始/結束時間、執行 owner、review owner、工具與 extractor/normalizer/parser/rule/index 版本、環境 identity、狀態、輸出 artifact links、failure/review list links、activation/rollback reference。

Derived item 需回溯 source file、ZIP member、content identity、page/paragraph/table/sheet/cell locator、transform/version與 validator result。Raw source、derived candidate、rule inference、human verification、activated evidence 分開；不得以同一狀態欄混用。

## 狀態與空值

Per-item state 只使用：

| State | 意義 |
| --- | --- |
| `pending` | 已登記但該 stage 未完成 |
| `ready` | 該 stage 的要求與 validator 已通過；不自動代表 activation |
| `failed` | 已執行但產物不符合 contract，附 failure class/list |
| `blocked` | 缺 ACL/currentness/policy/source/owner 等前提，尚不可執行或啟用 |
| `skipped` | 依核准 policy 明確不處理，附 reason/owner；不是成功 |

Run-level 尚未執行使用 `NOT_RUN`；實際 count 使用 `null`。禁止以 0 表示未執行。真正的 0 必須有 stage completion evidence、分母與 item reconciliation。

若現行應用使用其他詞彙，必須交 mapping 並保留本 receipt 語意：`accepted` 可映射 `ready`；`rejected` 必須依原因映射 `failed` 或經核准的 `skipped`；`quarantined` 映射 `blocked`。不可把三者都壓成單一成功/失敗旗標。

## 必須分開的計數單位

| Unit | Pinned baseline | Initial actual | Receipt requirement |
| --- | ---: | --- | --- |
| 實體 source file | 5 | `null` | 五檔各一列 hash/bytes/state |
| Corpus physical member | 190 | `null` | ready/failed/blocked/skipped/pending 合計對 190 |
| Corpus byte content identity | 178 | `null` | dedup map；不取代 190 member provenance |
| Exact duplicate group / extra occurrence | 12 / 12 | `null` | group、canonical content ref、每個 member ref |
| Legacy handoff reference member | 132 | `null` | reference accounting；knowledge-index activated 必須為 0 且 stage 已完成 |
| CAIS report | 269 | `null` | report identity/status，不由 program count替代 |
| Base program section | 269 | `null` | presence/locator/parse/structure state |
| Data program section | 256 | `null` | presence/locator/parse/structure state |
| Base + Data program unit | 525 | `null` | 269+256 對帳；不是 report count |
| Criteria_Command present | 224 | `null` | coverage/locator；完整 parse 預設 deferred |
| Page/paragraph/table/sheet/cell | observed at runtime | `null` | 按格式分帳，不用 file count 代替 |
| Chunk/evidence candidate | generated at runtime | `null` | 與 source unit、activated evidence 分開 |
| Activated evidence | activation-time only | `null` | 只來自 explicit eligible scope |

這些 baseline 只核對 manifest 的 pinned source hashes。來源變更時 receipt 記 `new_snapshot_required`，不得用 baseline 判定新資料錯誤。既有 probe 的 496 query AST、27 Base parse/token errors、2 short exclusions不列為匯入分母或成功數；若引用，只標 `prior_diagnostic_research`。

## Per-item receipt 最低欄位

每個 source/member/report/program/extraction/structure item 至少有：

- entity type 與 stable delivery reference；
- source snapshot、namespace、member/content identity與 portable locator；
- source role、index/import intent、ACL/currentness/coverage state；
- stage、state、attempt與 owner；
- extractor/transform/parser/rule/validator version；
- input/output digest reference，不含 raw payload；
- observed counts，未跑為 null；
- failure/review reason class 與 list link；
- parent/derived item refs；
- activation eligibility與實際 activation ref分開。

這是 receipt content requirement；團隊可映射到其核准內部 schema，但必須交 mapping 與未知欄位清單，不能假稱本文件已定義內部 API。

## Failure 與 review lists

至少分開列：source/hash mismatch、archive safety、format extraction、OCR/sparse/image/table/reading-order、anchor unresolved、ACL/currentness/authority、duplicate/representation conflict、SQL restricted-content、SQL parse/token/runtime、unsupported/mixed statement、short/empty program、semantic structure mismatch、citation/lineage、validator/version incompatibility。

每個非零 failure/blocked/skipped count 必須解析到 item refs。每個 `ready` count 必須能解析到 validator evidence。Unknown 不能被歸入成功或 0 failure。

## Import acceptance

Import acceptance 逐 criterion 回報 PASS/FAIL 與 evidence link：

1. 五個 source hashes/bytes reconcile，或明確新 snapshot。
2. 190 physical members 與 178 content identities分帳；duplicate/namespace/ACL provenance未丟失。
3. 來源角色控制 index intent；reference/example/curation/pending source沒有升格權威。
4. 每種格式有 extraction/anchor/asset coverage與 failure/review state，沒有 silent omission。
5. CAIS 269 reports、525 Base/Data、224 Criteria-present 分帳；full SQL/literals維持 restricted boundary。
6. Per-item states與所有 totals reconcile；NOT_RUN/null與真正零分開。
7. Source/transform/parser/rule/validator lineage完整；同 key replay/idempotency通過。
8. Receipt 沒有把 parse、import、semantic validation或 activation互相替代。

任何 criterion FAIL 只允許受影響 scope 留在 staging/blocked；不能用未受影響 scope 的成功掩蓋。

## Activation receipt

Activation receipt 另列：activated snapshot/run、eligible entity refs或明確 scope predicate、ACL/currentness/coverage/quality gate evidence、retrieval/index版本、exclusions與 review queues、release owner/time、rollback target。Partial activation 必須精確命名；`all imported` 不等於 `all active`。

若只啟用文件，CAIS scope保持 inactive；若只啟用 CAIS description metadata，Base/Data structure candidates及 Criteria parse不得被隱含啟用。共用搜尋入口仍需把 document 與 report evidence 分開呈現。

## Replay 與 rollback receipt

Replay receipt 必須列 parent run、觸發原因、changed identities/versions、重跑 work-item scope、same-key duplication check、結果比較與新 activation decision。任何來源或版本差異都建立新 run，不覆寫 accepted history。

Rollback receipt 必須列 from/to snapshot、affected scopes、index/query cache處置要求、執行狀態與獨立驗證。第一批無 prior active 時，rollback target=`no_active_snapshot`；回滾後 staging/evidence仍保留為 inactive/superseded audit record。

## 團隊回傳摘要

摘要必須回答：收到什麼、實際跑了什麼、各單位多少、哪些 ready/failed/blocked/skipped、哪些 scope獲准 activation、誰決定、如何 replay/rollback、哪些 unknown仍待 owner。摘要以 receipt/failure/review artifacts連結為證據，不複製文件正文、SQL、literal、credentials或內部 prompt。
