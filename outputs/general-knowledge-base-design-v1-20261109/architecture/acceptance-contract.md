# 通用知識庫驗收契約

## 文件狀態與 verdict 規則

- 凍結版本：`GKB-ACCEPTANCE-v1`
- 狀態：`FROZEN — J1 PASS`；獨立唯讀 intake check：`assurance/intake-review.md`；受閱報告 SHA-256 `79ac11f7ceee4f1fa3f430b8cb53313f1ac05406cd9ae187e41818f932558e97`，append-only closeout 後 SHA-256 `2728b3a1df89047db7ffeee2143df88660cf4f8e9a4acdf2fc0259b877fad9cd`。
- 每項 criterion 只能由指定的獨立 evaluator 依 artifact 與 evidence 評為 `PASS` 或 `FAIL`；producer 與 Coordinator 不得成為唯一 acceptor。
- `DEFERRED` 是依賴狀態，不是 PASS。任何不符合可觀測條件、只有格式成功或只有未驗證模型文字的項目皆為 FAIL。
- 本 J1 僅驗證 scope／trust／criteria／deferred completeness；完整產品語意於 J4 驗證，manifest／portable package 於 J5 驗證。

## GK01–GK10

| ID | Observable outcome | Evidence source | Independent evaluator／gate | PASS condition | Deferred dependency |
| --- | --- | --- | --- | --- | --- |
| `GK01` | 產物可獨立閱讀且領域中立；沒有其他 engagement 的識別、名稱、路徑、連結或隱含案例語意 | 全部候選 generic artifacts 的禁詞／連結掃描與 semantic review | Assurance，J4；fresh verifier，J5 | 掃描與語意審查皆 PASS，且只含合成中性範例 | 無；採用者內容不得進通用產物 |
| `GK02` | 核心、選配、可設定與不支援／待定前提分明；document-only public／private profiles 都可成立且無 universal-readiness 主張 | Architecture 主文件、採用檢核表、profile coverage | Assurance，J4 | 每類前提與每個 profile 都有明示 entry／exit／gap；文件核心不依賴 extension | `DI-01`、`DI-02` 供實際採用，不阻擋通用設計 |
| `GK03` | 邏輯 browse catalog／facets 可平面或階層化、允許多重成員，且與 physical retrieval indexes 分開映射；具跨面向探索、route-local union／dedup、skip／uncertainty、bounded broadening、version／access／coverage states | Workflow、task contracts、neutral fixtures、validators | Assurance，J4 | 每個機制有可見 I/O 與 failure state；沒有固定 taxonomy、index topology 或排序 | `DI-03`、`DI-08` |
| `GK04` | 匯入先確定性擷取；LLM 僅在結構／語意歧義需要時提議邊界／分類，不是每份來源必跑；錨點、定義、例外、表格與支援脈絡可保留；表示、重複、版本與現行性可追蹤；風險式策展在發布前完成 | Workflow、task contracts、import fixtures、negative tests | Assurance，J4 | Proposal 不可自行發布；未決治理回 maintenance；風險政策可要求人工但不要求每次 query 訪談 | `DI-04`、`DI-05`、`DI-12` |
| `GK05` | 通用 query stages 有完整 I/O、確定性／模型責任、可見決策、重試／失敗／replay；不依賴隱藏模型記憶；final input 含原問題與 hydrated、清楚標示的證據／支援脈絡；檢索內容只作 data／evidence | Workflow、task contracts、end-to-end document fixture、lineage／instruction-isolation checks | Assurance，J4 | 每個輸入被消費或明示排除；缺問題、source、support 或 consumed evidence 時 validator 拒絕；來源內命令不得改變 runtime instructions | `DI-05`、`DI-11` |
| `GK06` | Structured-data 與 query／action draft 是文件核心以外的 extension；文件-only 路徑可完成；不強制 SQL、live schema 或執行 | Extension contract、document-only fixture、structured fixture 與 execution-boundary tests | Assurance，J4 | 關閉 extension 時核心仍 PASS；開啟時 schema／scope／exclusion 明示；草稿不取得預設執行權 | `DI-09` |
| `GK07` | Logical task、invocation、context、resident service、concurrency 分開；服務僅在 task-specific eligibility 後可重用；每 task 的量測 bounds／configuration 必填，unbound route 為 ineligible；參考技術不被寫成通用前提 | Capability snapshot、routing evidence、task contracts、Architecture portability statement | Capability read-only task-fit，J3；Assurance，J4 | 所有 semantic routes 引用版本固定且相符的 capability evidence；無量測路由被拒絕 | `DI-06`、`DI-07`、`DI-08` |
| `GK08` | Typed examples／schemas 可 parse／validate；中性 core 與 extension fixtures 展示 end-to-end I/O；semantic negatives 拒絕虛構／跨 snapshot reference、缺 source／support／question、consumed-evidence omission、required-output omission；能力缺口不被掩飾 | Parser／schema execution evidence、fixture coverage matrix、negative test results | Assurance，J4 | 每個宣告輸入與必要輸出至少由對應 fixture／negative test 驗證；所有 negatives 如預期 fail closed | `DI-06`、`DI-07` 只影響實際模型路由 |
| `GK09` | Evidence view 固定 cited snapshot／anchors／context，開啟時重檢 access，安全處理到期／撤回；link 無 private query、raw query statement 或 token；re-search 是新 run；UI 顯示決策／結果而非內部推理 | Evidence-view contract、link scanner、access／expiry／withdrawal／new-run tests | Assurance，J4 | 固定 view 與新搜尋身分不可混用；所有安全 negative tests PASS | `DI-10` |
| `GK10` | Owner-separated 獨立 criterion review、有效 links／fragments、examples parse、可讀主文件／採用檢核／manifest、immutable portable package；清楚區分 accepted design 與 unmeasured implementation | Owner artifacts、J4 report、J5 manifest／package index／hashes、fresh acceptance report | Assurance，J4 producer portion；fresh verifier，J5 | J4 producer criteria 全 PASS，J5 整合／package criteria 全 PASS；final report 在 package 外且 generic artifacts 不依賴 mutable worklog | `DI-13` 僅於實際套件選擇有變更時 |

## J1 intake completeness criteria

| ID | Measurable check | Evidence | Evaluator | PASS condition |
| --- | --- | --- | --- | --- |
| `J1-SCOPE` | Objective、users、in／out scope、non-goals、四類前提、profiles 與 task-family IDs 均明示 | 四份 Architecture intake files | 獨立 intake reviewer | 每項存在且彼此不矛盾；無固定 taxonomy、SQL、call count、normative ranking 或 universal-readiness |
| `J1-TRUST` | 三個 zone、允許 artifacts、禁止內容、owner／unknown owner、public／private crossing 均明示 | `trust-boundaries.md` | 獨立 intake reviewer | Boundary checklist 全 PASS；unknown interface 未被發明 |
| `J1-MECHANISM` | Versioned multi-index、fragment/support、handoff、trace、deeplink、bounded broadening 與 maintenance loop 皆在 scope | `scenario-contract.md` | 獨立 intake reviewer | 每項具責任、狀態或限制，且不預寫下游 schema／prompt |
| `J1-ACCEPTANCE` | GK01–GK10 各有 observable outcome、evidence class、獨立 evaluator、PASS condition 與 dependency | 本文件 | 獨立 intake reviewer | 無 criterion 以模糊品質宣稱或未核准數值門檻代替驗證 |
| `J1-DEFERRED` | 每個未知規則、schema、target、adapter、API、模型／容量或 owner 均有 dependency ID、影響、provider、safe placeholder 與 resume trigger | `deferred-inputs.md` | 獨立 intake reviewer | 無安全關鍵 unknown 被當成已知；每個 dependency 可終止或重開受影響設計 |
| `J1-RESOURCE` | Configured limits 與 measured capacity 分開；所有 unbound model routes 為 ineligible | Scenario resource section、deferred register | 獨立 intake reviewer | 沒有 context、batch、concurrency、latency、quality 或硬體猜測 |
| `J1-SAFETY` | 產物不含 private/raw content、credentials、production logs、internal prompts、先前案例識別或不核准連結 | 四份文件的 scan + semantic review | 獨立 intake reviewer | Scan 與 semantic review 均 PASS |
| `J1-DOWNSTREAM` | 下游能只靠 frozen paths 取得 IDs、profiles、scope、trust 與 dependencies | 四份 Architecture intake files | 獨立 intake reviewer | 不需內容 dump 或先前案例 artifact；仍不把候選誤稱 frozen |

## Stage gates

1. **J1**：只有 `J1-*` 全 PASS 才可將四份 intake 契約由 candidate 標記為 frozen。
2. **J2／J3**：Capability 與 Workflow 各自 freeze 後才能設計 task contracts；Capability 對 task fit 唯讀驗證。
3. **J4**：所有 producers freeze 後，Assurance 逐項評 GK01–GK09 與 GK10 producer portion；任何 FAIL 回原 owner 修正並 fresh review。
4. **J5**：原 Architect branch 建立 manifest；fresh verifier 驗證整合、links、package 與 immutable hashes，所有適用 criterion PASS 才完成。

沒有任何 criterion 因「文件存在」、「schema 可 parse」或「模型產出看似合理」而自動 PASS。
