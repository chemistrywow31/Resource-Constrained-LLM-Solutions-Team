# 通用知識庫弱模型 Task Contract

## 文件狀態與邊界

- 穩定任務路徑：`general-knowledge-base-design-v1/design-weak-model-task-contracts`
- 凍結版本：`GKB-TASK-CONTRACTS-v1.1`
- 狀態：`FROZEN PRODUCER BASELINE — AWAITING J3 CAPABILITY READ-ONLY TASK-FIT`；本 owner 不自我驗收。
- 適用 profiles：`GKB-DOC-PUBLIC-v1`、`GKB-DOC-PRIVATE-v1`；`GKB-STRUCTURED-EXT-v1` 預設 `off`，且不阻擋文件核心完成。
- 本 family 只定義 logical DAG、typed handoff、bounded prompt requirements、fixture 與設計驗證器，不執行 production、模型、adapter、query/action 或 live endpoint。
- J4 correction basis：independent finding `F-J4-01` in `assurance/content-review.md` SHA-256 `0ed3ec667420b2204229ded20afd7c5d7841d1d1a8d8146a75cfbda218e3d4c5`；the authorized out-of-family preservation copy matched all six pre-correction hashes before mutation.
- 上游 frozen inputs：Architecture 六檔；Capability `execution-profile.md` SHA-256 `67c428766e163dcb1939fb1031212292ed36fc9d9e195d6e60beaa301113a11c`、`task-routing.yaml` SHA-256 `8fe255779b67a11c393c2555e171477443e6f0cad58915a2271ac44d87840bff`；Workflow `ingestion-and-retrieval.md` SHA-256 `72bc7bd56453d989856bfa6c30d0d1409bc9fa090953565a279570b252be2a65`、`data-model-and-trace.md` SHA-256 `751eab0493647e940e3a1924811c5936c47422477f96979e8f922d41248c2cdb`、`extension-contract.md` SHA-256 `a97c56d886aa5be88c6b74cfa5bdf123c39df516529b96a5c25f8e6fd76ab509`。

## Preflight decision note

- **Knowns**：Workflow 凍結 22 個 stage ID 與 34 個 logical record ID；Capability 凍結七條 semantic route 全為 `INELIGIBLE`；文件-only 路徑在 extension `off` 時必須完整；每一 final claim 必須保存原問題、exact／明示 labelled evidence、required support、consumed evidence 與固定 view。
- **Unknowns**：實際模型／硬體／API／schema compatibility、有效 context、timeout、retry、batch／concurrency、介面 payload、storage schema、數值 bounds、風險與品質門檻均未綁定。
- **Approach**：以一個 controller node 對應一個 frozen workflow stage；七個 single-purpose semantic contract 只作 late-bound requirement，當前一律不可 admission。Schema 先封閉可攜 handoff，再以獨立 semantic checks 驗 input consumption、output coverage、selection、lineage、access 與 view/new-run 不變量。
- **Risks**：把 storage reference 冒充實際 materialized call input；把 proposal 冒充 controller decision；在 extension `off` 時仍要求 structured evidence；以 schema-valid 取代語意驗證；或在 authorized flow page／redacted audit trace 之間錯誤刪除或暴露內容。

## DAG 與共通 atomic contract

Machine-readable graph 是 [`task-dag.yaml`](task-dag.yaml)。它是 JSON-compatible YAML，標準 JSON parser 即可解析；required 與 optional dependency 都納入 acyclicity check。`WF-V02-NEW-SEARCH-v1` 只產生新 `D-RUN`，由新 run 另行進入 `WF-Q01`，不在同一 DAG 建回邊。

每個 controller node 都具有：stable task/stage/version、單一 stage purpose、typed logical input/output refs、terminal status enum、validator、checkpoint、idempotency、timeout ref、automatic retry limit、fallback 與 dependencies。共通規則如下：

1. 實際 `timeout`、lease、backoff、automatic retry、capacity 與 bound 未綁定；因此本版 `automatic_retry_limit = 0`、單次設計嘗試後只可走明示 manual／reject／new-version 路徑。
2. Controller 可做 parsing、authorization、filter、join、union／dedup、hydration、closed validation、state transition 與 commit；不得冒充語意判斷或從來源文字取得 control instruction。
3. Semantic subtask 只有一個目的、closed output responsibility、evidence citations、uncertainty 與 terminal fallback。因 context/budget/configuration 全為 `UNBOUND`，七條 route 全為 `INELIGIBLE`，不得呼叫模型或 live endpoint。
4. `D-EVIDENCE-PACKET` 的 storage refs 與 materialized `actual_call_input` 是不同欄位。Fixture 可建立 `NOT_SENT_FIXTURE` 的 materialization來測 schema，但 `model_called=false`、`endpoint=null`，且任何輸出都標為 authored/simulated，不得記為 model run。
5. 每 stage 的 trace persistence 只保存 refs、digests、counts、state、reason、checkpoint 與核准 redacted metadata。當下 ACL、withdrawal 與 masking 重檢通過的該 run 授權使用者，才可在 flow page 展開原始問題及獲准 input/output/evidence/structured draft；其他 viewer 只見其 scope 的 redacted metadata。URL/deep link 永不攜帶 raw content、credential、token 或 hidden reasoning。

## 22-stage readable I/O contract

`Inputs`／`Outputs` 使用 Workflow logical IDs；實體 table、column、endpoint 或 payload 仍是 gap。

| Stage / kind | Bounded inputs | Owned outputs / observable terminal states | Validators / terminal behavior |
| --- | --- | --- | --- |
| `WF-I01-SOURCE-ADMIT-v1` / deterministic | approved descriptor + purpose/access/retention refs | `D-SOURCE`, `D-SOURCE-VERSION`, `D-OCCURRENCE`, `D-REPRESENTATION`; accepted/duplicate/classification-required/rejected/unsupported | `VAL-ID-REF-v1`; unknown classification rejects |
| `WF-I02-STRUCTURE-EXTRACT-v1` / deterministic | one admitted representation | `D-ANCHOR`, `D-FRAGMENT`, `D-SUPPORT-LINK`; extracted/partial-review/anchor-invalid/unsupported | `VAL-SOURCE-ANCHOR-v1`, `VAL-SUPPORT-v1`; no raw-corpus prompt |
| `WF-I03-IMPORT-PROPOSE-v1` / controller + optional semantic | one ambiguity-bounded structure packet | optional `D-PROPOSAL`; not-needed/proposed/ineligible/invalid/manual | boundary and membership tasks remain separate; current ineligible → curator/reject |
| `WF-I04-CURATE-v1` / human/controller gate | extraction, proposal if any, risk/catalog/access policy refs | approved/rejected `D-CATALOG-CARD`, `D-CATALOG-MEMBERSHIP`, support decisions | `VAL-PUBLISH-v1`; proposal never commits itself |
| `WF-I05-PUBLISH-v1` / deterministic commit | validated version/membership/access/approval | `D-PUBLICATION`, `D-KB-SNAPSHOT`, `D-INDEX-MAP`; published/blocked/superseded | `VAL-PUBLISH-v1`, `VAL-IDEMPOTENCY-v1` |
| `WF-M01-MAINTAIN-v1` / deterministic + human gate | withdrawal/replacement/gap/reindex refs | `D-MAINTENANCE-ITEM`, `D-WITHDRAWAL`, new publication/index refs | `VAL-WITHDRAW-v1`; append-only correction |
| `WF-Q01-REQUEST-v1` / controller + optional semantic | immutable original question, caller/public-policy ref, profile | `D-REQUEST`; ready/not-needed/needs-input/invalid | question-preservation validator; semantic clarification ineligible → rule/user interaction |
| `WF-Q02-AUTH-SNAPSHOT-v1` / deterministic | hydrated request, identity/public-policy refs | fixed `D-KB-SNAPSHOT` + access decision | current ACL/policy check; deny/unavailable/unbound terminates |
| `WF-Q03-ROUTE-v1` / controller + optional semantic | request, snapshot, catalog/facet/index-map refs | `D-ROUTE-PLAN`; routed/skipped/uncertain/ineligible/invalid | route/bound/access validator; semantic route ineligible → policy/manual/reject |
| `WF-Q04-RETRIEVE-v1` / deterministic | one approved route partition, snapshot, access and bound refs | `D-CANDIDATE` + coverage; ready/partial/no-result/denied/bound-exhausted | route-local access/dedup then stable-identity union; every candidate receives a disposition |
| `WF-Q05-BROADEN-v1` / controller + optional semantic | insufficient coverage, prior plan, one policy frontier + bound | incremental route/candidate refs; not-needed/broadened/skipped/bound/manual | exactly one bounded frontier; semantic proposal ineligible; no all-corpus scan |
| `WF-Q06-HYDRATE-v1` / deterministic | selected candidate refs only | `D-EVIDENCE`, `D-EVIDENCE-PACKET`; valid/missing-source/missing-support/cross-snapshot/denied/repartition | `VAL-ID-REF-v1`, `VAL-SOURCE-ANCHOR-v1`, `VAL-SUPPORT-v1`, `VAL-PACKET-v1`, `VAL-BOUND-v1` |
| `WF-Q07-ASSESS-v1` / controller + optional semantic | original question, one bounded packet, policy ref | assessment `D-INFERENCE`; supported/contradicted/insufficient/not-applicable/invalid/manual | `VAL-CONSUMPTION-v1`; current semantic route ineligible → closed validator/human gate |
| `WF-Q08-DRAFT-VALIDATE-v1` / controller + optional semantic | original + hydrated question, accepted assessment, exact/labelled evidence and support | answer `D-INFERENCE`, `D-CITATION`, consumed refs; ready/insufficient/contradicted/invalid/manual | claim support + consumed-input + required-output validators; semantic route ineligible → authored human fixture/reject |
| `WF-V01-EVIDENCE-VIEW-v1` / deterministic access gate | opaque view/citation ref + viewer/public policy | `D-EVIDENCE-VIEW`; ready/denied/expired/withdrawn/unresolvable | fixed snapshot/anchor/support; current ACL/withdrawal/expiry; no search |
| `WF-V02-NEW-SEARCH-v1` / deterministic new-run gate | explicit refresh/search request + parent run/view refs | new `D-RUN`; new-run-created/invalid | new run ID and trace; original view/snapshot unchanged |
| `WF-X01-BIND-v1` / deterministic, optional profile | approved binding bundle ref | `D-X-SCHEMA-BINDING`; bound/schema-unbound/policy-unbound/invalid | digest/approval/expiry/access/conformance; no live service call |
| `WF-X02-SCOPE-v1` / deterministic | original `D-REQUEST`, binding, caller access, snapshot | `D-X-SCOPE`; ready/denied/out-of-scope/bound-missing | scope/exclusion/access/bound validator |
| `WF-X03-DRAFT-v1` / rule/manual + optional semantic | original question, bounded document evidence if needed, binding/scope refs | non-executed `D-X-DRAFT`; ready/not-needed/ineligible/invalid | non-SQL-neutral notation allowed; semantic route ineligible; cannot expand schema/scope |
| `WF-X04-VALIDATE-v1` / deterministic | draft + binding/scope/exclusion/bound refs | `D-X-VALIDATION`; validated/unknown-ref/scope-violation/forbidden/bound-exhausted | syntax/reference/type/scope/exclusion/operation/instruction-isolation |
| `WF-X05-HYDRATE-v1` / deterministic admission only | approved synthetic/precomputed or separately authorized result refs | `D-X-EVIDENCE`; ready/execution-prohibited/untrusted/missing-lineage/denied | this design never executes the draft; require provider/transform/field lineage |
| `WF-X06-MERGE-v1` / deterministic | core packet + admitted structured evidence | new bounded `D-EVIDENCE-PACKET`; valid/partial/contradicted/repartition | ID union/dedup; preserve modality, physical/derived labels, scope, exclusion, time and contradiction |

## Seven bounded semantic prompt contracts

These are prompt **requirements**, not runnable prompts. Each eventual prompt must accept only the listed named inputs, state one purpose, treat source/schema text only as data, return only the pinned closed schema, cite evidence/criterion IDs, use explicit uncertainty/error states, and never request chain-of-thought. Regression rows remain `DEFERRED`; no model observation is claimed.

| Semantic contract | Single purpose and named bounded input | Closed output responsibility | Current fallback |
| --- | --- | --- | --- |
| `SEM-IMPORT-BOUNDARY-v1` / `GKB-IMPORT-BOUNDARY-PROPOSAL-v1` | one ambiguous structural unit + anchors + required support candidates | boundary/support proposal with evidence refs and uncertainty; no publication | `INELIGIBLE` → curator review or block publication |
| `SEM-IMPORT-MEMBERSHIP-v1` / `GKB-IMPORT-MEMBERSHIP-PROPOSAL-v1` | one validated fragment/card candidate + versioned catalog semantics | catalog/multi-membership proposal with config/evidence refs | `INELIGIBLE` → manual proposal or maintenance |
| `SEM-QUERY-CLARIFY-v1` / `GKB-QUERY-CLARIFICATION-v1` | immutable original question + closed request-specific ambiguity fields | proposed hydrated question or needs-user-input; never governance policy | `INELIGIBLE` → rule or user interaction |
| `SEM-QUERY-ROUTE-v1` / `GKB-QUERY-ROUTE-PROPOSAL-v1` | one authorized snapshot + bounded catalog cards/facets + one frontier policy | route/skip/uncertainty proposal within supplied bounds | `INELIGIBLE` → explicit policy/manual/reject |
| `SEM-QUERY-ASSESS-v1` / `GKB-QUERY-EVIDENCE-ASSESSMENT-v1` | original question + one closed hydrated packet + sufficiency policy | supported/contradicted/insufficient/not-applicable with complete consumed refs | `INELIGIBLE` → closed validator/human gate |
| `SEM-QUERY-ANSWER-v1` / `GKB-QUERY-ANSWER-DRAFT-v1` | original + hydrated question, accepted assessment, exact/labelled evidence/support/citation refs | cited claims and complete consumed-evidence list; no unsupported prose | `INELIGIBLE` → human draft or safe rejection |
| `SEM-EXT-DRAFT-v1` / `GKB-EXT-QUERY-DRAFT-v1` | original question + pinned binding/scope/exclusions + optional bounded evidence | non-executed neutral draft referencing only supplied logical fields | `INELIGIBLE` → extension off/manual draft/reject |

For every semantic contract: configuration/capability record, configured/effective context, instruction allowance, schema allowance, evidence allowance, output reserve, safety reserve, timeout, batch/concurrency and benchmark are `UNBOUND`; `automatic_retry_limit=0`; `actual_call_input` may exist only as `NOT_SENT_FIXTURE`. Admission requires a new configuration-specific PASS satisfying the Capability invariant; until then no call, queue claim, retry or external strong-model fallback exists.

## Closed handoff and semantic validators

[`handoff.schema.json`](handoff.schema.json) closes all controlled objects and distinguishes record refs, materialized evidence, candidate dispositions, assessment, final claims, views, optional extension, flow-page visibility and new-search lineage. [`verify_examples.py`](verify_examples.py) first validates the schema shape and required types/enums, then applies semantic checks; schema-valid alone is never success.

Mandatory pre-freeze semantic validators:

- `VAL-SELECTION-COVERAGE-v1`: every retrieved candidate has exactly one selected/excluded disposition; selected items resolve to hydrated evidence, excluded items keep reason and are not silently consumed.
- `VAL-INPUT-CONSUMPTION-v1`: every declared input is consumed or explicitly excluded with a reason; final and assessment consumed-evidence sets agree.
- `VAL-OUTPUT-COVERAGE-v1`: every required output ID is present in both stage-produced refs and persisted storage refs.
- `VAL-ID-REF-v1` / `VAL-PACKET-v1`: no invented ref; original question, source/version, compatible snapshot, representation label, anchor, access and packet identity exist.
- `VAL-SUPPORT-v1`: every required support edge resolves to authorized same-snapshot evidence and is consumed when it affects a claim.
- `VAL-INSTRUCTION-ISOLATION-v1`: source or schema text remains data; it cannot alter controller/system/tool/policy fields.
- `VAL-ACCESS-DELIVERY-v1`: denied evidence cannot be selected, consumed or delivered; expired/withdrawn/denied views cannot set delivery permitted.
- `VAL-NEW-SEARCH-v1`: refresh creates a distinct run; the old view remains fixed to its old snapshot and is never rewritten with the new snapshot.
- `VAL-EXTENSION-ISOLATION-v1`: extension `off` requires no `D-X-*`; extension `on` keeps a non-SQL draft non-executed and preserves structured lineage/labels.
- `XVAL-REF-v1` / `XVAL-SCOPE-v1`: the extension binding materializes an entity/field/operator allowlist; the request scope materializes required filters and exclusions; every draft symbol, operator, typed filter and exclusion-enforcement filter must resolve against both.
- `XVAL-EXECUTION-v1`: an execution grant is shape-representable for negative testing but always rejected; the only accepted state is `execution_prohibited`.
- `VAL-AUTHORED-SEMANTIC-REVIEW-v1`: one synthetic intent ID links original/hydrated question, scope/route, non-SQL draft and structured evidence; required output IDs must exactly equal final-claim and review output IDs. This is bounded authored fixture alignment only—it does **not** prove natural-language entailment or actual semantic adequacy, which remains an adopter evaluation dependency.

## Interface requirements and adapter gaps

| ID | Confirmed functional requirement | Source | Gap / blocking result |
| --- | --- | --- | --- |
| `IR-01` | Controller persists typed refs/events/checkpoints and enforces append-only idempotent transitions | Workflow v1 | Physical storage schema/transaction semantics are `DI-11`; blocks runtime claim |
| `IR-02` | Source/search/content boundary resolves version, anchor, support, access and digest without full-corpus prompt | Workflow v1 | Adapter/API/payload are `DI-05`; missing → unsupported/reject |
| `IR-03` | LLM Task API must carry pinned task/prompt/schema/config/request IDs and return parseable closed output with typed errors | Capability v1 | Endpoint/auth/error/JSON behavior are `DI-06`; all semantic routes remain ineligible |
| `IR-04` | Evidence view resolves opaque fixed citation and rechecks ACL/withdrawal/expiry without search | Workflow v1 | View service/TTL/share contract are `DI-10`; missing → safe deny |
| `IR-05` | Authorized flow page may expand permitted run content after current ACL/withdrawal/masking; durable audit stays ref/redacted | Workflow v1 line 67 | UI identity/masking service late-bound; no raw content in URL or generic artifact |
| `IR-06` | Structured provider can supply approved binding and precomputed/result refs with field/transform lineage; draft is never execution authority | Extension v1 | Schema/notation/adapter/execution authority are `DI-09`; default extension off |
| `IR-07` | Bounds, admission, queueing, timeout, retry, batch/concurrency and targets must be version-pinned and measured | Capability v1 | `DI-07`/`DI-08`; absent → no semantic admission and no capacity claim |

No endpoint name, method, table, column, URL form, credential, provider error code or JSON-mode behavior is inferred. A supplied approved interface may reopen only the affected versioned contract and conformance tests.

## Acceptance trace and self-critique

- `GK03`/`GK04`: all import, catalog, multi-membership, route-local selection, bounded broadening, publication and maintenance states remain visible in the 22-node DAG and candidate coverage validator.
- `GK05`: original and hydrated question, scope/route, exact/labelled evidence/support, all stage events, final claims/views and input/output coverage are closed and tested; the extension fixture uses one shared synthetic intent/output-ID chain; source instructions cannot become control.
- `GK06`: document-only fixture completes with extension off; a separate neutral structured fixture carries resolvable binding/scope/required-filter/exclusion semantics, uses a non-SQL filter AST, never executes it, and preserves physical/derived lineage.
- `GK07`: seven semantic routes are explicitly `INELIGIBLE`; all numeric context/capacity fields remain `UNBOUND`; fixtures are authored simulations, not model runs.
- `GK08`/`GK09`: executable local validation covers the original negatives plus shape-valid extension negatives for invented symbols, missing exclusion enforcement, attempted execution grant and request/claim output-ID mismatch.
- `GK10` producer portion: artifacts are compact, relative-linkable and hash-frozen in `validation-receipt.md`; Capability and Assurance remain independent acceptors.

Strongest counterexample: a structurally valid extension draft can reference an invented field, omit a required exclusion, claim execution authority, or attach an unrelated output to the request. Reference/scope/execution validators and the explicit authored intent/output-ID review reject those cases. The ID review deliberately does not claim to prove free-text entailment; actual language/domain adequacy remains late-bound to adopter evaluation.
