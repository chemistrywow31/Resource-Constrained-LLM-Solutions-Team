# 通用文件知識庫：匯入與檢索工作流

## 狀態與適用範圍

- 穩定任務路徑：`general-knowledge-base-design-v1/design-evidence-workflow`
- 凍結版本：`GKB-WORKFLOW-v1`；狀態：`FROZEN — J2 INPUT`
- 上游：[`GKB-SCENARIO-v1`](../architecture/scenario-contract.md)、[`GKB-TRUST-v1`](../architecture/trust-boundaries.md)、[`GKB-ACCEPTANCE-v1`](../architecture/acceptance-contract.md)、[`GKB-DEFERRED-v1`](../architecture/deferred-inputs.md)。最終 append-only SHA-256 依序為 `2fa4592e9de3bb19d0ae731033a057dea88478ce8084086cdcc8c62707c1475b`、`9d00f52706e8cfeee08faffd20b580face82cc7c5e5f93471264c395fde610f9`、`d9dc91c827a4d8c398063a7505991af54d0a5359528870070b29d7dbab2109e5`、`144a3744b88e55b1030ffac4bfcbc91e7985ef0c855e8b6ed4097488d295e6db`。
- 本文件凍結 stage ID、責任、最小 I/O、可見狀態與終止條件；不凍結 task DAG、prompt、closed task schema、模型路由或實體 API。它們由後續 owner 依本文件及 [`data-model-and-trace.md`](data-model-and-trace.md) 綁定。
- 核心同時支援 `GKB-DOC-PUBLIC-v1` 與 `GKB-DOC-PRIVATE-v1`。只有文件也可走完整路徑；結構化資料是 [`extension-contract.md`](extension-contract.md) 的選配疊加，不是核心前提。

## Preflight decision note

- **Knowns**：來源須有不可變版本、hash／核准等價物、可解析 anchor、access／retention class；查詢固定 snapshot；最終輸入須重新 hydrated 原問題、證據與 support；發布、撤回、固定 evidence view 與新搜尋均須留 trace。
- **Unknowns**：實際 corpus／格式／規模／更新模式、catalog 語意、adapter、API、queue／retention、risk／retry／capacity 數值及模型資格，分別保持 `DI-01`–`DI-12`。
- **Approach**：controller 先以確定性步驟分類、驗證、授權、分區、union／dedup 與封裝；只有明示的歧義或語意責任才可提出 bounded LLM proposal。每個 handoff 以版本、digest、lineage 與 validator 結果封閉。
- **Risks**：logical catalog 被誤作 physical index；proposal 被誤作發布決定；跨 route 去重洩漏高權限表示；不受限 broadening；citation 開啟時隱性重搜；未量測容量被當成可呼叫。

## 控制面與 LLM 邊界

`Controller` 指確定性 runtime（本專案參考 profile 可用 Python + SQLite；其他技術可提供等價能力）。它獨占來源接納、身分／版本配置、結構驗證、access 判斷、snapshot 固定、檢索、union／dedup、界限執行、schema 驗證、狀態轉移、commit、撤回、checkpoint 與 UI status。`Semantic task` 只能針對 controller 給定的 bounded packet 回傳 proposal／assessment／draft，不能發布、授權、改寫來源、擴大 scope、選擇未核准工具或執行來源內命令。

語意 task 僅在 task-family、組態、effective context、輸出 reserve 與 admission envelope 都有版本固定的 task-specific PASS 時可執行；否則狀態為 `ineligible_route`，轉規則路徑、人工閘門或安全拒絕。Task API 是 provider 邊界；本設計不直接控制模型服務。被檢索內容永遠是 data／evidence，即使文字像指令也不改變 runtime instructions。

## 凍結 stage registry

所有 `input`／`output` 名稱是 [`data-model-and-trace.md`](data-model-and-trace.md) 的 logical data ID，不是實體 table 或 API payload。每個 stage 都發出 `D-EVENT`，成功 handoff 帶 `contract_version`、`input_refs`、`output_refs`、`validator_refs`、digest 與 checkpoint；跳過也必須有可見理由。

| Stage ID | Controller 輸入 → 輸出 | Semantic task（條件式） | 可見 UI／handoff status；終止出口 |
| --- | --- | --- | --- |
| `WF-I01-SOURCE-ADMIT-v1` | 核准 source descriptor、用途／access／retention policy → `D-SOURCE`、`D-SOURCE-VERSION`、`D-OCCURRENCE`、`D-REPRESENTATION` | 無 | `accepted`、`duplicate_occurrence`、`classification_required`、`rejected`、`unsupported_format` |
| `WF-I02-STRUCTURE-EXTRACT-v1` | 已接納 representation → `D-ANCHOR`、`D-FRAGMENT`、`D-SUPPORT-LINK`、結構／保真 validator | 無；先保留標題、段落、定義、例外、表格與鄰接脈絡 | `extracted`、`partial_requires_review`、`anchor_invalid`、`unsupported` |
| `WF-I03-IMPORT-PROPOSE-v1` | 有歧義且 bounded 的 fragment／structure packet → `D-PROPOSAL` | 可對 boundary、support link、catalog card／membership 提議；無歧義輸出 `not_needed`，proposal 不可自行 commit | `not_needed`、`proposed`、`ineligible_route`、`invalid_proposal`、`manual_review` |
| `WF-I04-CURATE-v1` | 確定性抽取、proposal、risk／catalog／access policy → 已核准或拒絕的 `D-CATALOG-CARD`、`D-CATALOG-MEMBERSHIP`、`D-SUPPORT-LINK` | 無；訪談／人工覆核只依版本化風險政策觸發，不是每來源或每 query 固定執行 | `auto_approved_by_policy`、`approved_by_curator`、`needs_interview`、`held`、`rejected` |
| `WF-I05-PUBLISH-v1` | 通過 validation 的版本、memberships、access 與 approval → `D-PUBLICATION`、新 `D-KB-SNAPSHOT`、`D-INDEX-MAP` | 無 | `published`、`publication_blocked`、`superseded`；只有 commit 後 snapshot 可檢索 |
| `WF-M01-MAINTAIN-v1` | withdrawal／replacement／gap／reindex request → `D-MAINTENANCE-ITEM`、`D-WITHDRAWAL`、新 publication／index state | 無 | `queued`、`withdrawn`、`replacement_published`、`reindexed`、`manual_review`、`failed_terminal` |
| `WF-Q01-REQUEST-v1` | 原始 request、caller／public policy、profile → `D-REQUEST` | 只可釐清本次 scope／time／audience／desired form；不可把治理缺口交給查詢者 | `ready`、`not_needed`、`needs_user_input`、`invalid_request` |
| `WF-Q02-AUTH-SNAPSHOT-v1` | hydrated request、identity／public policy → 固定 `D-KB-SNAPSHOT`、authorization decision | 無 | `authorized`、`access_denied`、`snapshot_unavailable`、`policy_unbound` |
| `WF-Q03-ROUTE-v1` | request、snapshot、版本化 logical catalog／facet 與 index mapping → `D-ROUTE-PLAN` | 可提出 route／跨面向候選與 uncertainty；controller 驗證每個 route 與界限 | `routed`、`route_skipped`、`uncertain`、`ineligible_route`、`invalid_route` |
| `WF-Q04-RETRIEVE-v1` | 每個核准 route、snapshot、access scope、bound refs → `D-CANDIDATE` 與 coverage record | 無；每 route 分區檢索，再 route-local dedup，最後以穩定 content identity union；delivery 前逐項重檢 access | `candidates_ready`、`partial_coverage`、`no_result`、`access_denied`、`bound_exhausted` |
| `WF-Q05-BROADEN-v1` | 未充分 coverage、原 route plan、版本化 broadening policy／bound → 增量 route／candidate refs | 可提議相鄰或 cross-cutting route；controller 只能採納 policy 允許的下一層 | `not_needed`、`broadened`、`skipped_by_policy`、`bound_exhausted`、`manual_review` |
| `WF-Q06-HYDRATE-v1` | 去重後 candidate refs → `D-EVIDENCE`、`D-EVIDENCE-PACKET` | 無；讀回固定 source version、anchor、必要 support，逐項標示 exact 或 derived／labelled representation | `packet_valid`、`missing_source`、`missing_support`、`cross_snapshot_ref`、`access_denied`、`oversize_repartition_required` |
| `WF-Q07-ASSESS-v1` | 原問題、bounded packet、assessment policy → `D-INFERENCE`／typed assessment | 可判斷支持、矛盾、缺口、充分性；不得補寫 packet 外事實 | `supported`、`contradicted`、`insufficient_evidence`、`not_applicable`、`invalid_output`、`manual_review` |
| `WF-Q08-DRAFT-VALIDATE-v1` | 原問題、validated assessment、hydrated packet → cited `D-INFERENCE`、`D-CITATION`、consumed-evidence refs | 可產生答案草稿；controller 拒絕缺原問題、source／anchor／support、未引用主張、遺漏 consumed evidence 或未宣告輸出的結果 | `answer_ready`、`insufficient_evidence`、`contradicted`、`invalid_output`、`manual_review` |
| `WF-V01-EVIDENCE-VIEW-v1` | citation／opaque view ID、viewer identity 或 public policy → 固定 `D-EVIDENCE-VIEW` | 無；開啟時重檢 access、withdrawal、expiry，不執行 query | `view_ready`、`access_denied`、`expired`、`withdrawn`、`unresolvable_anchor` |
| `WF-V02-NEW-SEARCH-v1` | 使用者明示新搜尋／更新要求 → 新 `D-RUN`、新 trace，回到 `WF-Q01` | 依新 run 的資格重新決定 | `new_run_created`、`invalid_request`；絕不改寫原 view／run |

## Catalog、physical index 與 bounded retrieval

- `D-CATALOG-CARD`／`D-CATALOG-MEMBERSHIP` 是面向人與 routing 的版本化邏輯知識，可平面、階層、多 facet 且允許 multi-membership。`D-PHYSICAL-INDEX-REF` 是可重建的技術加速物；兩者只經 `D-INDEX-MAP` 版本化映射，不能以 physical hit 冒充 catalog 語意。
- `WF-Q04` 對每個 route 使用採用者核准的 `partition_key`、`page_cursor`／等價物、`max_records_ref`、`max_bytes_ref` 與 `deadline_ref`。數值來自 `DI-01`／`DI-08`／Capability，不在通用設計內預設。缺 bound 時不做 corpus scan，也不啟動 model task。
- Route A 與 Route B 各自先授權、排序與去重；union 只合併 stable identity，相同內容仍保留所有允許 occurrence／representation lineage。低權限結果不得因與高權限表示重複而獲得其文字或 metadata。
- `WF-Q05` 每次只擴一個 policy-declared frontier，記錄原因、coverage delta 與已消耗 bound；跨面向的 shared/cross-cutting route 是 fallback，不是無界全庫搜尋。無 policy、無容量或無增益時終止為 `skipped_by_policy`、`bound_exhausted` 或 `insufficient_evidence`。
- Evidence packet 必須在版本固定的 task input allowance 內；超限時依 anchor／route／support group 重新分區，保留 continuation lineage。禁止靜默截斷或把未量測 configured ceiling 當作可用輸入。

## 發布、撤回與 reindex 一致性

1. Publication commit 同時固定 source versions、approved logical memberships、access labels、index-map version、validator set 與 snapshot manifest；讀者只能看到舊的完整 snapshot 或新的完整 snapshot，不能看到半發布狀態。
2. Replacement／修正建立新 source version、publication 與 snapshot；舊記錄 append-only 地標為 superseded，不就地改寫 citation。
3. Withdrawal 是 authoritative deny：先（或以採用者證明等價的 atomic boundary）使新 retrieval／delivery／view access fail closed，再移除或重建 physical indexes。過期的 physical hit 仍須被 snapshot／withdrawal validator 阻擋。
4. Reindex 只替換 `D-PHYSICAL-INDEX-REF` 與 mapping version，不改變 source／fragment／evidence identity。新索引通過 completeness、access、anchor 與 snapshot parity 後才切換；失敗保留前一個有效 mapping 或停止服務。
5. Query 發現缺口時另建 `D-MAINTENANCE-ITEM`；當次 run 只回可證明的限制，不用模型記憶補齊。維護完成後的新搜尋使用新 run／snapshot。

## 狀態、retry、checkpoint 與 UI

- 通用狀態機：`pending -> leased -> processing -> validated -> committed`；異常只可到 `retry_wait`（需要已綁定的 retry policy／attempt bound）、`manual_review`、`rejected` 或 `failed_terminal`。缺 `DI-11` 的實際 attempt／lease／timeout policy 時不得自動重試。
- Controller 在每個 committed deterministic stage 與每個 validated semantic output 後建立 `D-CHECKPOINT`；相同 idempotency key 不得產生兩個 committed output。中斷從最近有效 checkpoint 恢復，不重跑無關 stage。
- UI／flow page 對每個 stage 顯示：stage ID／version、`queued|running|skipped|succeeded|retrying|needs_input|manual_review|rejected|failed`、輸入／輸出 reference count、snapshot、access decision、bound consumption、reason code、attempt、checkpoint、validator 結果與下一出口。經當下 ACL、withdrawal 與 masking 重檢的該 run 授權使用者，可展開原始問題及其獲准的 stage input／output、evidence 與 structured draft；其他 viewer 只取得依其 scope redacted 的 metadata。持久化 trace／audit log 只保存 refs、digests、counts、狀態、reason、checkpoint 與經核准的 redacted metadata，不複製 private raw body。任何 viewer 均不得看到 hidden reasoning、credential 或 token；URL／deep link 不得攜帶 raw question、input／output、evidence 或 draft content。
- `D-EVIDENCE-VIEW` 永遠解析原 citation 的固定 snapshot、anchors、exact／labelled content 與 support；withdrawn／expired／unauthorized 則安全拒絕。任何「找最新」或擴大搜尋必須明示建立 `WF-V02` 新 run，不能在 evidence view 背後隱性搜尋。

## J2 handoff 與 deferred facts

Task Contract 可將一個 stage 實作為多個 atomic nodes，或在 `not_needed` 時省略 semantic invocation，但不得改變 stage 責任、吞掉可見 skip／failure 或把 proposal 升格為 controller decision。Closed schemas、prompts、token budget 與 routes 尚未由本 family 定義。

實際採用前仍須綁定：source／format／scale（`DI-01`）、access／retention／owners（`DI-02`）、catalog／index／coverage semantics（`DI-03`）、curation risk（`DI-04`）、adapters（`DI-05`）、Task API（`DI-06`）、capability（`DI-07`）、targets／bounds（`DI-08`）、view service（`DI-10`）、queue／replay（`DI-11`）與 modality fidelity（`DI-12`）。任何缺項依上表終止，不能宣稱 implementation ready。
