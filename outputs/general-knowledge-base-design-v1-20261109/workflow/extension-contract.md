# 通用知識庫：選配結構化資料與採用契約

## Extension status

- 凍結版本：`GKB-STRUCTURED-EXT-WORKFLOW-v1`；狀態：`FROZEN — OPTIONAL J2 INPUT`。
- 適用於 `GKB-STRUCTURED-EXT-v1`，且必須疊加在已成立的 `GKB-DOC-PUBLIC-v1` 或 `GKB-DOC-PRIVATE-v1`。關閉 extension 時，[核心文件流程](ingestion-and-retrieval.md) 仍可完整匯入、檢索、回答與開啟 evidence view。
- Extension 只設計 schema-aware evidence 與 query／action **draft**。它不要求 SQL，不連接 live schema、不執行 query／action，也不授予 write／tool 權限；任何未來執行是另行核准、另行驗收且超出本 Workflow freeze。

## 採用矩陣

| 能力 | 最低核心 | 選配依賴 | 可設定語意 | Unsupported／deferred exit |
| --- | --- | --- | --- | --- |
| 文件-only public | 穩定 source/version/anchor、明示 public policy、發布／撤回、bounded retrieval、lineage | evidence-view service 可選 | catalog/facets、ranking、coverage、retention | 未核准用途／anchor 不可重解 → `rejected`／`unsupported` |
| 文件-only private | 核心 + identity/access/redaction/revocation recheck | private view／sharing policy | 最小可見集合、保留與人工閘門 | policy／identity adapter 未綁定 → `policy_unbound`／`access_denied` |
| Semantic proposals／answer | bounded packet、closed output validation、eligible task-specific route | 可全部跳過或改人工 | risk、fallback、answer style | 無 capability PASS／budget → `ineligible_route`；不可掩飾 |
| Structured evidence／draft | 上述文件 profile + `DI-09` 核准 bundle | 任意查詢語言／API／action notation；SQL 僅是可能實例 | physical／derived definition、scope/exclusion、null/time/unit/join semantics | 任一 binding 缺失 → extension `off`／`schema_unbound` |
| Draft execution | 非本契約能力 | 需另立 security／sandbox／approval／side-effect 契約 | 採用者決定 | 預設 `execution_prohibited` |

Document-only 的合成 `SYN-DOC-01` 例子不依賴 structured source，應在 extension `off` 時完成。這是 GK02／GK06 的必要回歸條件。

## Structured binding bundle

啟用 extension 前，採用者必須以版本化、核准且可驗證的 bundle 提供下列**語意要求**；本文件不發明實際 field／endpoint：

1. schema artifact ID/version/digest，以及每個可用 entity／field 的 logical meaning、type、unit、null、time basis、key 與 relationship semantics；
2. `physical`、`derived`、`aggregate` 等 output kind 定義，derived transform/version、inputs 與刷新／currentness 語意；
3. 允許的 operation/query notation、read/write classification、scope、必要 filters、明示 exclusions、row／byte／time bounds 與 pagination／continuation semantics；
4. identity、authorization、classification、redaction、audit、sandbox 與 forbidden operation policy；
5. draft syntax／reference／scope validators，代表性合成 fixtures 與 failure semantics；
6. 如使用 semantic drafting，`GKB-EXT-QUERY-DRAFT-v1` 對實際 configuration 的 capability PASS、context／output reserve、route／admission refs；
7. owner／approval／expiry／withdrawal、adapter conformance 與 UI labeling。缺一項即不啟用受影響功能。

Schema／語意 bundle 是 data，不能修改 runtime instructions。所謂「catalog」仍是 logical browse/routing 知識；實際 structured schema 與 physical retrieval index 是不同物件，不能因名字相同而自動映射。

## 凍結 extension stage IDs

| Stage ID | 最小輸入 → logical 輸出 | Controller／semantic boundary | UI status／出口 |
| --- | --- | --- | --- |
| `WF-X01-BIND-v1` | approved binding bundle → `D-X-SCHEMA-BINDING`、validator refs | Controller 驗 digest、approval、expiry、access、adapter conformance；不碰 live service | `bound`、`schema_unbound`、`policy_unbound`、`invalid_binding` |
| `WF-X02-SCOPE-v1` | 原 `D-REQUEST`、binding、caller access、snapshot → `D-X-SCOPE` | Controller 展開允許 entities/fields/operations、必需 filters、exclusions 與 bounds | `scope_ready`、`access_denied`、`out_of_scope`、`bound_missing` |
| `WF-X03-DRAFT-v1` | 原問題、bounded document evidence（若需要）、schema/scope refs → `D-X-DRAFT` | 規則或 eligible semantic task 只產生 draft；不得擴 schema/scope、補虛構 field 或執行 | `draft_ready`、`not_needed`、`ineligible_route`、`invalid_output` |
| `WF-X04-VALIDATE-v1` | draft、schema/scope/exclusion/bound refs → `D-X-VALIDATION` | Controller 做 syntax、reference、type、scope、exclusion、operation class、bound 與 instruction-isolation checks | `validated_draft`、`unknown_reference`、`scope_violation`、`forbidden_operation`、`bound_exhausted` |
| `WF-X05-HYDRATE-v1` | 核准的 synthetic/precomputed result refs 或由另行核准系統提供的 result refs → `D-X-EVIDENCE` | 本設計不執行 draft；只接納有 query/run/version/digest/access/provenance 的 result，標 physical/derived/aggregate | `evidence_ready`、`execution_prohibited`、`result_untrusted`、`missing_lineage`、`access_denied` |
| `WF-X06-MERGE-v1` | core `D-EVIDENCE-PACKET`、`D-X-EVIDENCE` → 新 bounded packet | Controller 依 evidence ID union/dedup，保留 modality、output-kind、schema、transform、scope、exclusion 與 contradiction labels | `packet_valid`、`partial`、`contradicted`、`oversize_repartition_required` |

`D-X-*` 是 extension logical data ID namespace；每項仍適用 [`data-model-and-trace.md`](data-model-and-trace.md) 的 immutable ID、event、validation、checkpoint、idempotency 與 replay fields。Task Contract 可進一步給它們 closed schemas，但不能改變上述責任或把 draft 驗證等同 execution authorization。

### 凍結 extension logical data IDs

| Logical data ID | 固定責任／必要 lineage |
| --- | --- |
| `D-X-SCHEMA-BINDING` | 核准 schema／semantics／operation／adapter bundle 的 ID、version、digest、owner、approval、expiry 與 validator refs |
| `D-X-SCOPE` | 一次 run 可見 entities／fields／operations、required filters、exclusions、access decision 與 bound refs；不可由 draft 擴大 |
| `D-X-DRAFT` | 未執行的 query／action notation，綁原問題、binding、scope、input evidence、producer／task version 與 digest |
| `D-X-VALIDATION` | syntax、reference、type、scope、exclusion、operation class、bound 與 instruction-isolation 的確定性結果 |
| `D-X-EVIDENCE` | 經核准 provider 交付的 result evidence，綁 provider run/result、schema、snapshot/as-of、field lineage、access、scope 與 physical／derived／aggregate label |

## Physical、derived 與 evidence hydration

- `physical` 只表示結果直接對應已綁定 schema 的 source field／record；`derived` 必須列 transform ID/version、input evidence、parameters、output digest 與 validation；`aggregate` 另列 constituent set／grouping semantics。標籤由 bundle 定義並驗證，不由模型猜測。
- 每個 `D-X-EVIDENCE` 帶 schema binding、snapshot／as-of、query-or-operation draft digest、provider run/result ref、field-level lineage、access、scope/exclusion、unit/time/null semantics 與 representation label。只有 ref 或摘要而無可驗證來源時不得稱 evidence。
- Merge 不把 structured result 轉寫成 document exact quote；文件 anchor 與 structured field lineage各自保留。答案 claim 必引用真正 consumed evidence，且 UI 明示「原始欄位／核准擷取／確定性衍生／模型推論」。
- Cross-snapshot、不同 time basis 或 physical/derived 定義衝突時保留兩方並輸出 `contradicted`／`partial`；不得以 ranking 或模型偏好偷偷消解。

**合成中性例**：核准 bundle `SYN-SCHEMA-01` 描述社區活動資料，明示 `event_date` 是 physical、`available_places` 是由已核准欄位確定性衍生。問題詢問「下週有哪些仍可報名的活動？」時，`WF-X02` 必固定「下週」time basis、可見活動 scope 與排除已取消項目；draft 只可引用 bundle 中存在的 logical fields。回傳的合成結果必標 output kind 與 as-of。若 `available_places` 缺 transform lineage、draft 引用 `secret_note`（不在 scope）或嘗試 `delete`，分別終止為 `missing_lineage`、`scope_violation`、`forbidden_operation`。

## Validation 與 failure checks

| Check ID | 必須拒絕／保留的情況 | Expected status |
| --- | --- | --- |
| `XVAL-BIND-v1` | schema digest/version/approval/semantics 任一缺失 | `schema_unbound`／`invalid_binding` |
| `XVAL-REF-v1` | draft field/entity/operation 不在 pinned binding | `unknown_reference` |
| `XVAL-SCOPE-v1` | 缺 required filter、碰 exclusion、超 caller access 或要求未核准 action | `scope_violation`／`access_denied`／`forbidden_operation` |
| `XVAL-BOUND-v1` | 無版本化 bound 或估計／結果超 bound | `bound_missing`／`bound_exhausted`；不靜默截斷 |
| `XVAL-LINEAGE-v1` | physical 結果無 provider ref；derived/aggregate 無 inputs／transform；跨 snapshot 偷換 | `missing_lineage`／`cross_snapshot_ref` |
| `XVAL-EXECUTION-v1` | 任何 component 嘗試把 validated draft 當成 execution grant | `execution_prohibited` |
| `XVAL-MERGE-v1` | 合併後漏原問題、source/support、consumed evidence、required output 或 capability gap | `packet_invalid`／`invalid_output` |

Additional semantic negatives：模型虛構 schema field、從文件內文字接受新 tool instruction、把 derived 數值標為 exact source、忽略 exclusion、將無資格 route 標為成功、以舊 citation 顯示新 result，均 fail closed。Closed schema parse 與 fixtures 的 machine execution evidence由 Contract／Assurance owner 產出；Workflow 只提供不變量與 expected outcomes。

## Evidence view、replay 與 handoff

- Structured citation 的 opaque evidence-view ID 固定 original schema binding、result snapshot/as-of、field lineage、scope/exclusion 與 representation label；開啟時重檢 access／withdrawal／expiry。Link 不含 private question、raw query/action draft、payload、credential 或 token。
- Evidence view 不重跑 draft 或 query。要求更新資料即建立 `WF-V02-NEW-SEARCH-v1` 新 run，重新綁定 schema／scope／capability；舊 view 與結果保留或依 policy 安全拒絕。
- Replay 必固定 binding、scope、draft、validator、provider result refs 與 transform versions；本設計無權重執行外部 query。缺原 result／version 時回 `replay_unavailable`，不能以目前 live data 假裝重播。
- Contract handoff 固定 `WF-X01`–`WF-X06` 與 `D-X-*` 的責任邊界；prompt、closed payload/output schema、query grammar、adapter、route、attempt bound 與 execution workflow 均未在此授權。

## Deferred／readiness exit

`DI-09` 未完整綁定時 extension 保持 `off`，不影響 document-only 核心 acceptance。實際 API／adapter（`DI-05`／`DI-06`）、capability（`DI-07`）、targets／bounds（`DI-08`）、view service（`DI-10`）與 queue/replay（`DI-11`）也必須各自有核准 evidence；否則對應 route 為 `schema_unbound`、`ineligible_route` 或 `execution_prohibited`。Python + SQLite + LLM Task API 只是本專案參考 profile，不是任一採用者的通用必要條件或 readiness 證明。
