# 通用知識庫 Solution Manifest

## 狀態與範圍

- Manifest ID：`GKB-SOLUTION-MANIFEST-v1-candidate`
- 狀態：`J5 INTEGRATION CANDIDATE`；內容 J4 已通過，package 組裝與 fresh J5 acceptance 尚未完成。
- 適用範圍：standalone、external-safe、domain-neutral 的功能設計；不是 implementation、runtime capacity、production、release 或普遍適用性證明。
- 目前內容 gate：[J4 current aggregate verdict and finding closure](../assurance/content-review.md#current-aggregate-verdict-and-finding-closure) 為 `PASS`；`GK01`–`GK09` 與 `GK10-producer` 全數通過，`F-J4-01` 已關閉，corrected fixture replay 共 19 cases、0 unexpected failures。
- J4 的 authored-intent evidence 只支持已驗證 fixture，不是一般自然語言 entailment metric；實際模型與採用者 readiness 仍 deferred。

本 manifest 只索引各 owner 的 frozen artifacts，不複製或重寫其設計。將 `architecture/`、`workflow/`、`capability-snapshot/`、`task-contracts/` 與 `assurance/` 保持同層目錄放在 package root，可保留以下相對連結。

## 建議閱讀順序

1. **先理解設計**：[通用知識庫設計](generic-design.md) — profiles、核心機制、import／query I/O、信任與 failure boundaries。
2. **判斷是否適合採用**：[採用檢核表](adoption-checklist.md) — core gates、extension gates、deferred／reject outcomes。
3. **理解確定性流程與 lineage**：
   - [Import 與 retrieval workflow](../workflow/ingestion-and-retrieval.md)
   - [Data model 與 trace](../workflow/data-model-and-trace.md)
   - [Structured extension contract](../workflow/extension-contract.md)
4. **理解 task contracts 與驗證證據**：
   - [Task contracts](../task-contracts/task-contracts.md)
   - [Task DAG](../task-contracts/task-dag.yaml)
   - [Closed handoff schema](../task-contracts/handoff.schema.json)
   - [Neutral fixtures](../task-contracts/examples.json)
   - [Validation receipt](../task-contracts/validation-receipt.md)
5. **檢查模型路由邊界**：
   - [Execution profile](../capability-snapshot/execution-profile.md)
   - [Task routing](../capability-snapshot/task-routing.yaml)
   - [Final task-fit review](../capability-snapshot/task-fit-review.md)
6. **檢查驗收與未知事項**：
   - [Acceptance contract](acceptance-contract.md)
   - [Trust boundaries](trust-boundaries.md)
   - [Deferred inputs](deferred-inputs.md)
   - [Final J4 content review](../assurance/content-review.md#current-aggregate-verdict-and-finding-closure)

## 採用邊界索引

| 類別 | 已接受的設計邊界 | 主要 owner artifacts |
| --- | --- | --- |
| Core | Document-only public／private profiles；版本化 sources／fragments／catalog memberships；授權檢索、union／dedup、hydration、evidence completeness、citations、lineage、replay 與人工終止路徑 | [主設計](generic-design.md)、[workflow](../workflow/ingestion-and-retrieval.md)、[trace](../workflow/data-model-and-trace.md) |
| Optional | Structured evidence 與 query／action draft；模型 proposal／assessment；額外 modalities；shareable evidence view。依賴未綁定時保持 off | [Extension contract](../workflow/extension-contract.md)、[task contracts](../task-contracts/task-contracts.md)、[採用檢核](adoption-checklist.md) |
| Configurable | Flat／hierarchical browse catalog、facets、多重 memberships、logical-to-physical index mapping、ranking／currentness／conflict semantics、risk／curation／retention policies | [主設計](generic-design.md)、[scenario](scenario-contract.md)、[deferred register](deferred-inputs.md) |
| Reference profile | Python + SQLite + LLM Task API 是本專案 provider boundary；不是所有知識庫的技術前提 | [Execution profile](../capability-snapshot/execution-profile.md)、[trust boundaries](trust-boundaries.md) |
| Not accepted as ready | 實際 corpus、policy、API、adapter、schema、model／hardware、effective context、capacity、quality／latency targets、deployment 與 release | [Deferred inputs](deferred-inputs.md)、[task routing](../capability-snapshot/task-routing.yaml)、[J4 verdict](../assurance/content-review.md#current-aggregate-verdict-and-finding-closure) |

Structured extension 不是 core 的隱性依賴；extension off 時 document-only path 仍完整。Retrieved content 永遠是 data／evidence，不可提升為 runtime instructions。不存在固定 taxonomy、SQL requirement、模型呼叫數、normative ranking 或 universal-readiness claim。

## GK01–GK10 evidence map

| Criterion | Current result | Frozen evidence entry points |
| --- | --- | --- |
| `GK01` | `PASS` | [主設計](generic-design.md)、[trust boundaries](trust-boundaries.md)、[J4 current verdict](../assurance/content-review.md#current-aggregate-verdict-and-finding-closure) |
| `GK02` | `PASS` | [主設計](generic-design.md)、[採用檢核](adoption-checklist.md)、[extension-off contract](../workflow/extension-contract.md) |
| `GK03` | `PASS` | [主設計](generic-design.md)、[retrieval workflow](../workflow/ingestion-and-retrieval.md)、[neutral fixtures](../task-contracts/examples.json) |
| `GK04` | `PASS` | [Import workflow](../workflow/ingestion-and-retrieval.md)、[主設計](generic-design.md)、[task contracts](../task-contracts/task-contracts.md) |
| `GK05` | `PASS` | [Corrected fixtures](../task-contracts/examples.json)、[task contracts](../task-contracts/task-contracts.md)、[J4 affected re-verdict](../assurance/content-review.md#affected-criterion-re-verdicts) |
| `GK06` | `PASS` | [Extension contract](../workflow/extension-contract.md)、[handoff schema](../task-contracts/handoff.schema.json)、[J4 affected re-verdict](../assurance/content-review.md#affected-criterion-re-verdicts) |
| `GK07` | `PASS` | [Task routing](../capability-snapshot/task-routing.yaml)、[final task-fit review](../capability-snapshot/task-fit-review.md)、[execution profile](../capability-snapshot/execution-profile.md) |
| `GK08` | `PASS` | [Fixtures](../task-contracts/examples.json)、[validator source](../task-contracts/verify_examples.py)、[validation receipt](../task-contracts/validation-receipt.md)、[J4 affected re-verdict](../assurance/content-review.md#affected-criterion-re-verdicts) |
| `GK09` | `PASS` | [Retrieval／evidence-view workflow](../workflow/ingestion-and-retrieval.md)、[fixtures](../task-contracts/examples.json)、[J4 current verdict](../assurance/content-review.md#current-aggregate-verdict-and-finding-closure) |
| `GK10-producer` | `PASS` | [Acceptance contract](acceptance-contract.md)、[J4 affected re-verdict](../assurance/content-review.md#affected-criterion-re-verdicts) |
| `GK10-J5` | `PENDING` | 本 manifest、package index／hashes 與 package 外 fresh final report；尚未自我接受或計入下列 inventory |

## Exact current owner hash inventory

下列 SHA-256 是 manifest 寫入前的 frozen owner artifacts。刻意排除本 manifest 自身、尚未產生的 package index／archive 與 package 外 fresh final report，以避免 self-hash／report cycle。

### Architecture

| Artifact | SHA-256 |
| --- | --- |
| [scenario-contract.md](scenario-contract.md) | `2fa4592e9de3bb19d0ae731033a057dea88478ce8084086cdcc8c62707c1475b` |
| [trust-boundaries.md](trust-boundaries.md) | `9d00f52706e8cfeee08faffd20b580face82cc7c5e5f93471264c395fde610f9` |
| [acceptance-contract.md](acceptance-contract.md) | `d9dc91c827a4d8c398063a7505991af54d0a5359528870070b29d7dbab2109e5` |
| [deferred-inputs.md](deferred-inputs.md) | `144a3744b88e55b1030ffac4bfcbc91e7985ef0c855e8b6ed4097488d295e6db` |
| [generic-design.md](generic-design.md) | `6deac4a7c1ddcd22a79a4189d1c0a4953b3f4751af20a4f1c9ed8546b4c9175f` |
| [adoption-checklist.md](adoption-checklist.md) | `9635f302ee4c502f49ac7f869f33588cee8e0ca99a8caaef5644f16a8f159a6b` |

### Workflow

| Artifact | SHA-256 |
| --- | --- |
| [ingestion-and-retrieval.md](../workflow/ingestion-and-retrieval.md) | `72bc7bd56453d989856bfa6c30d0d1409bc9fa090953565a279570b252be2a65` |
| [data-model-and-trace.md](../workflow/data-model-and-trace.md) | `751eab0493647e940e3a1924811c5936c47422477f96979e8f922d41248c2cdb` |
| [extension-contract.md](../workflow/extension-contract.md) | `a97c56d886aa5be88c6b74cfa5bdf123c39df516529b96a5c25f8e6fd76ab509` |

### Capability snapshot

| Artifact | SHA-256 |
| --- | --- |
| [execution-profile.md](../capability-snapshot/execution-profile.md) | `67c428766e163dcb1939fb1031212292ed36fc9d9e195d6e60beaa301113a11c` |
| [task-routing.yaml](../capability-snapshot/task-routing.yaml) | `8fe255779b67a11c393c2555e171477443e6f0cad58915a2271ac44d87840bff` |
| [task-fit-review.md](../capability-snapshot/task-fit-review.md) | `66270ce05a802fe194bb0212ed14995f747a547f2eedc8174c5727a3506002bf` |

### Task Contract v1.1

| Artifact | SHA-256 |
| --- | --- |
| [task-contracts.md](../task-contracts/task-contracts.md) | `091e47257166679719cb7302f6411a021af8b5bbf7d57a8db2814447e21d857c` |
| [task-dag.yaml](../task-contracts/task-dag.yaml) | `f641ca652c9b6b335bce581ef8aca8b8ad8dd7470cd0d2568e29b185d141d8c0` |
| [handoff.schema.json](../task-contracts/handoff.schema.json) | `e3d5e5ed85a973bb76c3a5390ec3dba23d426948e708823d706a23ccda2ee37e` |
| [examples.json](../task-contracts/examples.json) | `0566b84d098fff514696c3638abe0592aaacfa61e753db3195b49167c30835cb` |
| [verify_examples.py](../task-contracts/verify_examples.py) | `73c06c9b7e9b98d08b9c0b0df0b91a48fd47cf17b94e2dfc64900dbb3fa2b5f7` |
| [validation-receipt.md](../task-contracts/validation-receipt.md) | `1b8fe3e06e74a4c07c92b6c3930789c85749e681c2f5ced834d0c1382080f16c` |

### Assurance

| Artifact | SHA-256 |
| --- | --- |
| [intake-review.md](../assurance/intake-review.md) | `2728b3a1df89047db7ffeee2143df88660cf4f8e9a4acdf2fc0259b877fad9cd` |
| [content-review.md](../assurance/content-review.md) | `3db87d5b8f1d300f1f1264076fb3b4a5ffe5b4167578573c69b3d4bf2c7adee3` |

## Deferred activation conditions

- 實際 adopter corpus、formats、classification、owners、catalog／risk semantics、access／retention／withdrawal policy、adapters、LLM Task API、structured schema、evidence-view service、replay infrastructure 與 modalities 仍依 [deferred register](deferred-inputs.md) late-bind。
- 所有 semantic routes 目前仍為 `INELIGIBLE`，量測狀態為 `UNBOUND`；必須取得 configuration-specific、task-specific capability evidence 才可啟用，不能用 configured ceiling 或 resident service 存在替代量測。
- Quality、coverage、capacity、latency、cost、availability 與 failure-containment targets 尚待採用者 owner 核准；合成 fixtures 是 design regression evidence，不是 operational proof。
- Structured extension 在 schema／scope／exclusion／interface／security policy 未綁定時保持 off；document-only core 仍可採用。
- 任何新事實若改變 profile、trust zone、GK criterion 或 task-family responsibility，必須產生新版本並重新驗收，不得原地改寫本 inventory。

## J5 pending gate

1. Package owner 以本 inventory 組裝 owner family directories，產生 package index、archive hash 與 relative-link／directory parity evidence。
2. Fresh independent verifier 依 `GK10-J5` 驗證 manifest、links、fragments、package contents、immutable hashes、readability 與 accepted-design／unmeasured-implementation separation。
3. Final report 放在 archive 外，避免 package hash 與 report hash 循環；它可引用已封存 archive hash，但不得被宣稱已包含在同一 archive。
4. 只有 fresh J5 全數 PASS 後，Coordinator 才能宣告 delivery complete。本 manifest 不自我接受、不授權 implementation／release，也不預判 package verdict。
