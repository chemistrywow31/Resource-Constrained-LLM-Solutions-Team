# 通用知識庫 Deferred Inputs Register

## 文件狀態

- 凍結版本：`GKB-DEFERRED-v1`
- 狀態：`FROZEN — J1 PASS`；獨立唯讀 intake check：`assurance/intake-review.md`；受閱報告 SHA-256 `79ac11f7ceee4f1fa3f430b8cb53313f1ac05406cd9ae187e41818f932558e97`，append-only closeout 後 SHA-256 `2728b3a1df89047db7ffeee2143df88660cf4f8e9a4acdf2fc0259b877fad9cd`。
- 原則：下列 unknown 不得被推論、預設或寫成既成介面。通用概念設計可在明示限制下繼續；任何實際採用或 readiness claim 必須等受影響項目綁定、驗證並版本固定。

| Dependency ID | Missing fact | Why it matters | Affected decision／artifact | Required provider | Safe placeholder | Trigger to resume／terminate |
| --- | --- | --- | --- | --- | --- | --- |
| `DI-01` | 實際語料、來源分類、格式、語言、規模、更新方式與允許用途 | 決定 parser、錨點保真、snapshot、更新與保留設計 | Profile selection、import workflow、capacity／fixture coverage | 採用者 data／content owner | 只支援已核准且可穩定錨定的文件；其餘 `unsupported` | 提供經分類的 source inventory 與合成／核准 fixture；未通過者維持不支援 |
| `DI-02` | Public／private policy、identity、authorization、redaction、retention、withdrawal 與實際 owners | 改變可跨邊界 artifact 與 evidence view 行為 | Trust profile、access checks、publication／handoff | 採用者 security、governance、content owners | 同時保留 public／private profiles；unknown 內容 fail closed | 核准 policy bundle、owner assignment 與 access negative tests 到位 |
| `DI-03` | 採用者的 catalog fields、平面／階層 browse structures、facets、多重成員、logical-to-physical index mapping、currentness、衝突與 ranking semantics | 決定探索、檢索與聚合語意，但不應成為通用固定 taxonomy 或 physical index topology | Catalog／multi-index configuration、routing、dedup／coverage | 採用者 knowledge governance owner | 版本化 configuration gap；不提供預設權威排序或 index 結構 | 核准 semantics／mapping bundle 與代表性 retrieval tests 到位 |
| `DI-04` | Import risk tiers、策展強度、發布／撤回、抽樣、自動化與人工覆核政策 | 決定 proposal 可否發布及何時需要訪談／人工決策 | Import curation、maintenance queue、human gates | 採用者 risk／content governance owner | 所有未決或高風險 proposal 不發布；無固定數值門檻 | 核准 policy 與每個 terminal state；否則維持 manual／reject |
| `DI-05` | 實際 source／search／content adapters 與片段／錨點／表格／支援脈絡能力 | 決定能否 hydrated retrieval、deep link 與可靠 citation | Workflow interfaces、fragment contract、evidence view | 採用者 application／data owner | Requirement／adapter gap only；不發明 endpoint、payload 或 table | 核准 interface spec + conformance fixtures + failure semantics 到位 |
| `DI-06` | LLM Task API 的實際 endpoint、request／response、schema／tool compatibility、auth、timeout、error、idempotency 與 audit semantics | 決定 task invocation 與錯誤處理；目前不能寫執行合約 | Task contracts、provider adapter、replay | 採用者 platform／API owner | 抽象 Task API boundary；所有實際 calls 未綁定 | 核准 API spec、adapter evidence 與 contract tests 到位 |
| `DI-07` | Model、hardware、provider、quantization、template、configured／effective context、batch／concurrency、task benchmark 與日期 | 決定每個 task family 的 eligibility、budget 與 admission | Capability snapshot、routing、node decomposition | 採用者 model／infrastructure owner | 每個 unbound task-family route = `ineligible`；不使用 configured ceiling 代替量測 | Version-pinned capability records 與 task-specific PASS／rejection evidence 到位 |
| `DI-08` | Quality、coverage、capacity、latency、cost、availability 與 failure-containment targets | 決定可接受門檻、fallback 與 workload envelope | Acceptance thresholds、routing／admission、evaluation | 採用者 product、risk、operations owners | `DEFERRED`；只驗證功能狀態與 fail-closed，不發明數值 | Owner 核准 observable targets、measurement method 與 evaluator |
| `DI-09` | 選配 structured-data schema、欄位語意、physical／derived 定義、查詢語言、scope／exclusion、sandbox 與 execution authority | 決定 extension 能否產生或執行 query／action draft | `GKB-STRUCTURED-EXT-v1`、`GKB-EXT-QUERY-DRAFT-v1` | 採用者 data、security、application owners | Extension off；文件核心完整；草稿不執行 | 核准 schema／semantics／interface 與 syntax／scope／security tests；執行權另簽 |
| `DI-10` | Evidence-view／UI service、URL／opaque ID contract、TTL、withdrawal、sharing、access recheck 與 abuse controls | 決定引用如何安全開啟及撤回 | Deep-link、fixed evidence view、UI observability | 採用者 UI、security、content owners | Citation 使用抽象 evidence-view ID；不產生 tokenized URL | 核准 service contract 與 access／expiry／withdrawal／leakage tests 到位 |
| `DI-11` | Queue、checkpoint、event store、idempotency、retention、replay 與 disaster-recovery policy | 決定恢復、重播與 append-only lineage 的實際持久化 | Workflow state machine、trace、replay | 採用者 platform／operations owner | 抽象 immutable event／checkpoint requirement；不發明 schema | 核准 interface、state transitions、retention 與 replay conformance evidence 到位 |
| `DI-12` | OCR、影像、音訊、複雜版面或其他模態是否在 scope，以及擷取品質／錨點測試 | 未驗證擷取會破壞證據完整性 | Supported modalities、import adapters、fixture matrix | 採用者 content／accessibility owner | 非純文字或未驗證格式 = `unsupported`／人工處理 | 每一模態的核准 fixture、保真度目標與 failure tests 到位 |
| `DI-13` | Portable package 的最終檔案清單、immutable naming／hash convention 與交付媒介 | 影響 J5 package 組裝，但不改變知識庫核心機制 | Manifest、package index、fresh integrated acceptance | Coordinator／指定 package owner | Architecture 只連結 frozen owner artifacts，不預先複製內容 | Producers freeze 且 package contract 核准；fresh verifier 驗證 hashes／links |

## 依賴與設計重開規則

- 新輸入只更新受影響 dependency；不得靜默改寫已接受的版本或 lineage。
- 若新事實改變 profile、信任區、GK criterion 或 task-family 責任，必須重開 Architecture 與獨立驗收，而不是只更新 adapter。
- 若新事實只綁定已宣告介面，原 owner 產出新版本並執行相應 conformance／negative tests。
- 任一 required provider 無法提供核准事實時，受影響功能保持 `unsupported`、`ineligible`、`manual` 或 `rejected`，不得降級為猜測。

## J1 completeness cross-check

- Trust／profile：`DI-01`、`DI-02`
- Domain semantics／import policy：`DI-03`、`DI-04`
- Interfaces／provider：`DI-05`、`DI-06`
- Capability／targets：`DI-07`、`DI-08`
- Optional structured extension：`DI-09`
- Evidence view／recovery／modalities：`DI-10`、`DI-11`、`DI-12`
- Final delivery：`DI-13`

此清單使 unknown 可被追蹤，但不構成 implementation readiness。獨立 intake reviewer 必須確認沒有會改變 scope、trust、acceptance 或 macro architecture 的 unknown 遺漏，才可凍結 J1。
