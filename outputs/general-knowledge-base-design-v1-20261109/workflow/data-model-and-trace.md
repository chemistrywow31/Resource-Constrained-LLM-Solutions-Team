# 通用文件知識庫：邏輯資料、lineage 與 replay

## 契約邊界

- 凍結版本：`GKB-DATA-TRACE-v1`；狀態：`FROZEN — J2 INPUT`。
- 本文件凍結 logical data ID、身分／關聯不變量、validation、event／checkpoint／replay 要求；不建立實體 table、column、DDL、endpoint 或 closed task schema。
- 所有文字與範例皆為 external-safe 合成內容。私有 profile 的真實 payload 只留在採用者控制區；通用 artifact 僅描述 reference／classification。

## 凍結 logical data registry

每個 record 具有自己的 immutable ID、record version、creation event、classification、retention class、content digest／核准等價物與 supersession refs；ID 不可重用，歷史只追加。

| Logical data ID | 身分與必要語意 | 關鍵關聯／不變量 |
| --- | --- | --- |
| `D-SOURCE` | 採用者管理的概念來源身分 | 不以 URL、檔名或文字相似度直接當版本；owner／policy 可 late-bind |
| `D-SOURCE-VERSION` | 一次不可變內容版本／revision | 必連 source、source_version、digest、effective／currentness state、classification；修正建立新 ID |
| `D-OCCURRENCE` | 某版本經核准 adapter／位置／接納事件出現的實例 | 相同內容可有多 occurrence；去重後仍保留每個 occurrence lineage 與 access，不以位置當 source identity |
| `D-REPRESENTATION` | 同一 source version 的原始或衍生表示，如核准文字 render 或文件檔 | 記 representation kind、digest、producer／transform、fidelity validator；衍生表示不可冒充原始格式 |
| `D-ANCHOR` | representation 內可重解的定位單位 | 綁 representation/version、locator kind/value、covered-content digest；無法重解則 citation／publication 失敗 |
| `D-FRAGMENT` | 由一或多 anchor 覆蓋的最小可檢索內容單位 | 綁 source version、representation、boundary transform、content digest；不能跨 snapshot 偷換版本 |
| `D-SUPPORT-LINK` | fragment 到 definition、exception、table、caption、前後文或其他必要支援的 typed edge | 記 relation kind、from/to anchor／fragment、來源（structure 或 approved proposal）、validator；hydration 必沿 required edge 取回 |
| `D-CATALOG-CARD` | 面向 browse／routing 的版本化邏輯描述 | 可有多語／多 facet，但不可代替 source content；proposal 與 approved card 分開 |
| `D-CATALOG-MEMBERSHIP` | card／fragment 對 logical catalog node／facet 的版本化 multi-membership | 可多重、平面或階層；帶 policy/config version、approval、currentness、access |
| `D-PHYSICAL-INDEX-REF` | 可重建 physical retrieval artifact 的 opaque reference | 不是 evidence；技術、拓撲、service 皆 late-bound；withdrawal／snapshot validator 永遠優先 |
| `D-INDEX-MAP` | logical membership／route 到 physical index ref 的版本化 mapping | 需 completeness／access／snapshot parity validator；reindex 產生新 mapping version |
| `D-PROPOSAL` | 未核准的 boundary、support、membership 或 route 建議 | `proposal_kind`、input evidence、task／prompt／capability／route version、attempt、output digest、validator；不得直接 publish／authorize |
| `D-PUBLICATION` | 將 validated source／fragment／membership 納入 snapshot 的核准事件 | 綁 approval policy／event、access、validator set、index map；一個 publication 只能進入相容 snapshot |
| `D-WITHDRAWAL` | 對 source／version／fragment／publication 的 authoritative deny／expiry | 帶 scope、effective event、policy ref；在 retrieval、delivery、view 都必須檢查 |
| `D-KB-SNAPSHOT` | 可查詢知識庫的 immutable publication manifest | 綁 profile、config／catalog／index-map versions、member digests、access-policy version；新版本不覆寫舊版本 |
| `D-REQUEST` | 一次查詢的原始問題與 request-specific clarification | 綁 run、caller／public policy ref、profile、desired form；原問題不得被模型 hidden memory 取代 |
| `D-ROUTE-PLAN` | 經 controller 驗證的 route、skip、cross-cutting frontier 與 bounds | 綁 snapshot、logical config、physical mapping、reason／uncertainty；proposal 與 approved plan 分開 |
| `D-CANDIDATE` | 特定 run／snapshot／route 的 retrieval hit reference | 綁 fragment、score／order 的配置語意、occurrence、access result；route-local dedup 與 union 決定均可追溯 |
| `D-EVIDENCE` | 已授權、hydrated、可引用的 source／derived evidence item | `raw_source` 或 `derived_fact`；綁 source version、anchors、required support、representation label、transform 與 validation；不含 model inference |
| `D-EVIDENCE-PACKET` | 給單一 bounded responsibility 的最小證據集合 | 綁原問題、snapshot、route／candidate refs、evidence IDs、record／byte／budget refs、continuation、completeness／contradiction、digest、idempotency key |
| `D-INFERENCE` | semantic assessment 或答案草稿 | 必列 consumed evidence、task／prompt／rule／capability／route／validator versions、attempt、output digest；永遠標為 inference |
| `D-CITATION` | inference claim 到 evidence／anchor／support 的固定引用 | 綁 snapshot 與 opaque evidence-view ID；不得包含 private query、raw query statement、credential 或 token |
| `D-EVIDENCE-VIEW` | 某 citation 的固定呈現解析結果 | 只含當下獲准的 exact／labelled content 與 support；每次開啟重檢 access／withdrawal／expiry，不能隱性重搜 |
| `D-MAINTENANCE-ITEM` | import／query 暴露的治理、缺口、撤回或 reindex 待辦 | 綁發現 event、risk／owner ref、terminal state；後續修正建立新版本／snapshot |
| `D-RUN` | 一次 import、query、view 或 replay 的 trace root | 綁 run kind、profile、contract/config versions、parent／replay-of refs、environment ref；replay／new search 都是新 ID |
| `D-WORK-ITEM` | 可排程的 stage／partition 單位 | 綁 run、stage version、input refs、idempotency key、state、attempt、lease／bound refs；只有 declared transition |
| `D-VALIDATION` | 一次確定性 validator outcome | 綁 validator ID/version、inputs、invariant、result、failure class、evidence refs；model prose 不能取代 |
| `D-EVENT` | append-only 狀態／lineage event | 綁 event type/version/time、run/work item/stage/attempt、prior/next state、input/output refs、digest、parent refs、failure class |
| `D-CHECKPOINT` | 已 commit stage／partition 的恢復點 | 綁 idempotency key、event、input/output digests、versions、next stage；過期／不相容 checkpoint fail closed |

## Source、representation、anchor 與 hydration

身分鏈固定為 `D-SOURCE -> D-SOURCE-VERSION -> D-OCCURRENCE -> D-REPRESENTATION -> D-ANCHOR -> D-FRAGMENT`。同一版本可從不同 occurrence 接納、可有原始與衍生 representations，也可在 logical catalogs 有多 memberships；這些關係不得扁平化成一個「文件 ID」。相同內容去重只減少重複處理，不刪 occurrence／access／publication lineage。

`D-EVIDENCE` 的呈現標籤只能是：`exact_source`（內容與 covered-content digest 對應）、`labelled_extract`（如從表格擷取、須有 transform）或 `labelled_derivation`（確定性計算、須列 input evidence）。摘要、改寫或模型輸出不得標成 exact；LLM 輸出只進 `D-PROPOSAL`／`D-INFERENCE`。Required `D-SUPPORT-LINK` 未能在相同 snapshot 且授權範圍內解析時，packet 狀態必為 `missing_support` 或 `partial`，不能靜默省略。

**合成中性例**：`SYN-DOC-01` 是「社區花園參觀指南」v3；`SYN-REP-TEXT-01` 的 `SYN-A-SEC2` 記載週末導覽開始時間，`SYN-A-EXC1` 是暴雨時取消的例外，二者以 `exception_required` support link 相連。問題「週末導覽何時開始，暴雨怎麼辦？」的 packet 必帶原問題、兩個 exact anchors、各自 source/version/occurrence/representation refs 與 access result。只取時間但漏掉例外要由 completeness validator 拒絕；重新排版後即使文字相同，也以新 representation／anchors 表達並保留 supersession lineage。

## 邏輯存取形狀與參考 profile

核心只要求能依以下 key 做 bounded、snapshot-pinned 存取；不規定 storage product：

| Query shape | 必要 key／filter | Index／partition requirement（邏輯） |
| --- | --- | --- |
| Import identity／duplicate detection | source identity、source version/digest、occurrence、representation digest | 唯一性與同 digest 候選查找；collision／identity policy 由採用者綁定 |
| Anchor hydration | source version + representation + anchor | 可直接解析 covered content 與 required support；不能全 corpus scan |
| Publication／withdrawal | snapshot + publication member；target + effective state | snapshot membership 與 deny lookup 必在 delivery 前可查 |
| Catalog routing | catalog/config version + node/facet/membership + access/currentness | logical browse 與 physical mapping 分離；multi-membership 可列舉 |
| Route retrieval | snapshot + route/partition + access + cursor/bound | 每 route 可分頁／分區；排序／coverage 語意 late-bind |
| Trace／recovery | run/work item/idempotency key/event sequence/checkpoint | event append-only；相同 key 最多一個 committed output |
| Evidence view | opaque view ID + snapshot + current access/withdrawal | 固定 citation lookup；不以 view request 執行新 search |

本專案 `GKB-REF-PYSQLITE-TASKAPI-v1` 可把這些 logical record classes 映射到 SQLite，以 Python／等價 controller 建 transaction、foreign-key／uniqueness／check constraints 與 candidate indexes；但實際 table／column、SQLite version、extensions、journal mode、retention、write contention、query plan 與容量均為 deferred。採用者須用代表性核准 fixture 驗證 query plan、bound enforcement、authorization filter 與 atomic visibility；無證據不得宣稱高量或並行能力。

## Deterministic validators

| Validator ID | Invariant | Fail-closed outcome |
| --- | --- | --- |
| `VAL-ID-REF-v1` | ID 唯一；每個 ref 存在且版本／classification 相容 | `invalid_reference`／`cross_snapshot_ref` |
| `VAL-SOURCE-ANCHOR-v1` | source/version/representation digest 正確；anchor 可重解且 covered digest 相符 | `missing_source`／`unresolvable_anchor` |
| `VAL-SUPPORT-v1` | 所有 required support edge 在同 snapshot、授權範圍且已 hydrated | `missing_support`／`access_denied` |
| `VAL-PUBLISH-v1` | publication 有 approval、access、risk、membership、validator 與 snapshot/index-map consistency | `publication_blocked` |
| `VAL-WITHDRAW-v1` | effective withdrawal 阻擋 retrieval、delivery 與 view；physical stale hit 不能繞過 | `withdrawn`／`reindex_required` |
| `VAL-BOUND-v1` | route、record、byte、continuation、task-input 與 output-reserve refs 已綁且未超限 | `bound_exhausted`／`oversize_repartition_required` |
| `VAL-PACKET-v1` | 原問題、snapshot、source、anchors、required support、access、representation labels、evidence IDs、digest、completeness／contradiction 均在 | `packet_invalid` |
| `VAL-CONSUMPTION-v1` | 每個 material output claim 引用 packet evidence；consumed evidence 完整；未消費 input 有 reason | `invalid_output` |
| `VAL-INSTRUCTION-ISOLATION-v1` | source text 只作 evidence，未改變 system/tool/policy/controller fields | `unsafe_output` |
| `VAL-IDEMPOTENCY-v1` | 同版本 input + stage + partition + contract/config 的 key 至多一個 committed result | `duplicate_commit` |
| `VAL-REPLAY-v1` | 所有 pinned versions／hashes／events 可取回；deterministic output digest 相同或有明示 version delta | `replay_unavailable`／`replay_mismatch` |

`normal` fixture 應通過全部適用 validators；`missing-source` 必在 hydration 前終止；`contradictory-source` 保留兩組 evidence 與 contradiction refs，進 assessment／人工閘門，禁止 controller 任選一方。Task Contract／Assurance 應再提供 machine-parseable closed schemas 與 negative fixtures；本文件不代寫該 family 的 schema。

## Queue、transaction、checkpoint 與 replay

### Idempotency 與 commit

每個 `D-WORK-ITEM` key 由 `stage_id/version + run/profile + partition + sorted immutable input identities/digests + snapshot + transform/contract/config/validator versions` 的 canonical digest／採用者核准等價物導出。語意 stage 另納入 task、prompt、rule、capability configuration 與 route decision version。實體算法 late-bind，但 canonicalization 與 collision handling 必須版本化。

Controller 以等價 atomic boundary 完成 `validated output + D-VALIDATION + D-EVENT + D-CHECKPOINT + unique committed key`；任一部分失敗不得顯示 committed。Publication／withdrawal／index-map swap 另遵守 [`ingestion-and-retrieval.md`](ingestion-and-retrieval.md) 的可見性不變量。

### Declared state machine

`pending -> leased -> processing -> validated -> committed`；`processing` 只可轉 `retry_wait`、`manual_review`、`rejected` 或 `failed_terminal`，`retry_wait` 只在已綁定 attempt／lease／backoff policy 時回 `pending`。Lease owner／expiry、attempt limit、timeout、retry taxonomy 與 retention 由 `DI-11`／`DI-08` 提供；未綁定時不自動重試而轉人工或 terminal。每次 transition 都寫 prior/next state、attempt、owner／lease ref、failure class 與 parent event。

通用 retry eligibility 只容許 `lease_expired_before_commit` 與已由 adapter contract 明示為安全重試的 `transient_dependency`；仍須受綁定 attempt bound 限制。`invalid_input`、`unsupported`、`access_denied`、`withdrawn`、`version_unavailable`、`policy_or_schema_unbound`、`validation_failed`、`bound_unavailable`、`ineligible_route` 與 `duplicate_commit_conflict` 不得原樣自動重試，必須拒絕、人工處理或在新版本／新 run 修正。未映射的 provider error 一律 terminal／manual，不以猜測分類為 transient。

Checkpoint 最少位於：結構抽取 commit、策展決定、publication/snapshot commit、route plan commit、每個 route retrieval partition、hydrated packet、每個 accepted semantic output、final validation 與 evidence-view decision。失敗只重做受影響 work item／partition；不得重跑已 commit 的無關 work，也不得覆寫既有 output。

### Replay invariants

1. Replay 建立新 `D-RUN`，以 `replay_of` 指原 run，記 reason、environment delta 與比較結果；原輸出／events 永遠保留。
2. Deterministic replay 需固定 source snapshot、occurrences／representations、transforms、config、validators 與 contract versions；同 key 的 canonical output digest 必相同。版本改變則使用新 key 並說明 delta。
3. Semantic replay 還要固定 task／prompt／rule／capability/model configuration／route／attempt records；若服務允許 nondeterminism，以 closed-schema validity、claim/evidence set、verdict／contradiction／sufficiency 與 validator 結果比較，不虛構 byte-identical 保證。
4. 任一必要 payload、version、digest、authorization fact 或 event 缺失時回 `replay_unavailable`；不能用目前資料補寫歷史。
5. Fixed evidence view 解析既有 snapshot；new search 建新 query run。兩者不可共用 run ID 或把新結果塞回舊 citation。

## 強反例與 J2 freeze check

最強反例是「physical index 已刪除撤回內容但舊 cache 仍可用 citation 開啟」，或「相同文字被 dedup 後只保留公開 occurrence，掩蓋答案實際來自私有 representation」。本設計以 authoritative withdrawal lookup、delivery/view access recheck、occurrence-preserving lineage 及 `VAL-WITHDRAW-v1` 阻斷兩者。

J2 freeze 已涵蓋：source／occurrence／version／representation／anchor／support；logical catalog 與 physical index 分離；exact／labelled hydration；raw／derived／inference 分類；append-only lineage；bounded retrieval；idempotent queue／checkpoint；same-version replay；missing／contradictory cases。未解的 physical schema、容量、retry 數值與 service API 均維持 deferred，不影響通用 logical contract，但阻擋 implementation-readiness claim。
