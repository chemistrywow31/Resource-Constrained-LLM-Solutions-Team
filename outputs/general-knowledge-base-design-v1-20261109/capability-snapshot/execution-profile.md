# 通用知識庫能力執行剖面

## 狀態與結論

- Snapshot ID：`GKB-CAPABILITY-PROFILE-v1`
- 狀態：`FROZEN — DESIGN-FIT INPUT`；這不是 implementation readiness 或 runtime capacity 證明。
- 證據狀態：實際模型、artifact、硬體、provider、quantization、template、schema/tool compatibility、configured/effective context、batch、concurrency、timeout、retry、quality、latency、throughput、memory、benchmark 與日期均為 `UNBOUND`。
- 結論：所有需要語意模型的 route 均為 `INELIGIBLE`。確定性與人工 route 不受模型能力資格判定，但仍須通過各自的介面、授權、typed contract、validator 與 owner 閘門。

## 可移植前提與參考 profile

可移植的最低前提是：不可變且版本固定的來源／證據身分、可靠錨點、存取檢查、typed handoff、確定性縮減、封閉驗證、lineage、checkpoint、可終止 fallback，以及具名人工閘門。文件-only public 或 private profile 不需要結構化資料 extension；關閉 extension 不得破壞文件核心設計。

`Python + SQLite + LLM Task API` 只是本專案的參考實作 profile：Python／等價工具可做確定性擷取與驗證，SQLite／等價儲存可保存版本與交接，LLM Task API 是語意任務的 provider boundary。三者的實際版本、介面與容量都尚未綁定；它們不是所有知識庫的通用前提。設計不得直接呼叫、設定或管理模型伺服器。

## 拓撲語意

| 概念 | 本剖面的固定語意 |
| --- | --- |
| Logical task | 一個版本化、可測試的責任；不等於一次模型呼叫。 |
| Invocation | 為一個已 admission 的工作項執行該 task；可以是零次、一次或依分解結果多次，不固定總數。 |
| Isolated context | 每次語意 invocation 只接收該 contract 的最小證據包、instructions、schema 與 reserves；不得繼承其他 invocation 的隱藏狀態。 |
| Resident service | 可長駐或重用的 provider 實例；存在或已載入不代表任何 task eligible。 |
| Concurrency | 同時在途 invocation 數；必須由同一 configuration、task family、packet band 與壓力量測決定，不等於 logical task 數或 agent 數。 |

同一 resident service 只有在其精確 configuration 對每個被服務 task family 都有相符證據時，才可序列重用；每次仍建立隔離 context 並保留獨立 lineage。並行、batch 或跨 task reuse 不得由參數量、configured ceiling、服務可用性或另一 task 的成功推定。

## 八個 prospective task families

| Task family | 語意模型何時可能需要 | 非模型路徑與當前處置 |
| --- | --- | --- |
| `GKB-IMPORT-STRUCTURE-v1` | 不需要；責任是確定性結構、錨點、表示與版本擷取。 | 通過格式、來源身分、access 與 anchor-fidelity checks 後可走確定性路徑；否則 `unsupported_format` 或人工處理。 |
| `GKB-IMPORT-BOUNDARY-PROPOSAL-v1` | 只有確定性結構留下邊界／支援脈絡歧義時。 | 無歧義為 `not_needed`；目前模型 route `INELIGIBLE`，改走 curator review 或阻止 publication。 |
| `GKB-IMPORT-MEMBERSHIP-PROPOSAL-v1` | 需要提出 catalog card／多索引 membership 時。 | 人工 proposal 不受模型資格限制，但須先綁定 catalog semantics、policy 與 publication gate；模型 route 目前 `INELIGIBLE`。 |
| `GKB-QUERY-CLARIFICATION-v1` | 只有 request-specific ambiguity 無法由規則或互動處理時。 | 無歧義為 `not_needed`；規則／使用者互動可回 `needs_user_input`。模型 route 目前 `INELIGIBLE`。 |
| `GKB-QUERY-ROUTE-PROPOSAL-v1` | 需要語意提出索引路由或 bounded broadening 時。 | 採用者若有版本固定的 explicit route policy，可經 deterministic validation；否則人工選路或拒絕。模型 route 目前 `INELIGIBLE`。 |
| `GKB-QUERY-EVIDENCE-ASSESSMENT-v1` | 封閉 validator 無法判定支持、矛盾、缺口或充分性時。 | 只有 contract 明示可決定的檢查才可確定性執行；其他結果為 `insufficient_evidence`、contradiction 或人工閘門。模型 route 目前 `INELIGIBLE`。 |
| `GKB-QUERY-ANSWER-DRAFT-v1` | 依原問題與 hydrated evidence 形成引用草稿時。 | 無合格模型不得自動草擬；可轉人工 functional review 或安全拒絕，且不得改用未核准外部強模型。 |
| `GKB-EXT-QUERY-DRAFT-v1` | extension 啟用且需由語意任務產生 query／action draft 時。 | 預設 extension off；啟用前須綁定 schema、欄位語意、query language、scope／exclusion、sandbox 與 authority。任何 draft 預設不執行；模型 route 目前 `INELIGIBLE`。 |

這八個 family 固定責任，不固定節點數、invocation 數或呼叫拓撲。條件不成立時應顯示 `not_needed`／extension off，而不是為了維持固定 call count 啟動模型。

## 下游 bounded contract 的必要 budget 欄位

每個可能使用模型的 task contract 必須先提供下列版本固定欄位，才能產生可驗收的 capability record：

1. task family／contract、prompt、closed output schema、validator、rule／policy bundle 與 fixture／benchmark versions；
2. 精確 model artifact、hardware、provider/API、quantization、template、schema/tool compatibility 與 serving configuration；
3. configured ceiling，以及在宣告的 batch／concurrency／KV 壓力下量測的 effective task context；
4. instructions、schema、evidence-input allowance、output reserve、safety reserve 與並行壓力條件；
5. input/output packet bands、timeout、retry class／limit、batch、concurrency、latency、throughput、memory 與 failure curve；
6. approved benchmark run ID、日期、sample count、metrics、thresholds、failure categories 與 external-safe evidence reference。

必須證明 `instructions + schema + evidence allowance + output reserve + safety reserve <= measured effective task context under the declared concurrency condition`。本 snapshot 不填任何假數字；所有 numeric fields 維持 `UNBOUND`。超出已量測 envelope 時只能重新確定性縮減／分解、排隊、轉人工或拒絕，不得靜默截斷證據。

## Admission、失敗與 fallback

- 語意 admission 需要 exact configuration record 與同 task／contract／schema／prompt／risk class 的 benchmark PASS；任一項缺失或 mismatch 即 `INELIGIBLE`。
- 在沒有 timeout、retry、batch 或 concurrency bounds 時，不得 admission 語意 invocation；不得用無界重試補救格式、品質或 context failure。
- 確定性路徑只處理其 typed contract 已授權的解析、過濾、union／dedup、access、schema 與 invariant checks；它不能冒充語意充分性或答案判斷。
- 每階段須保存輸入／輸出 evidence IDs、route decision、validator、attempt、failure class 與 terminal state；來源內容永遠是 data／evidence，不得提升為 instructions。
- capability 缺口必須出現在 handoff、fixture 與 UI-observable status；不得用看似合理的模型文字、hidden memory 或省略 consumed evidence 掩飾。
- 容量耗盡時只有已核准 queue policy 才可排隊；否則拒絕或人工處理。不可靜默切到未量測配置或外部強模型。

## 版本與 drift trigger

model artifact、hardware、provider、quantization、template、configured/effective context、schema/tool compatibility、serving、batch/concurrency、task contract、prompt、schema、benchmark、targets 或 observed failures 任一變更，都必須建立新的 configuration/evidence version 並重新判定受影響 task family。既有決定保留供 replay；不得就地改寫。

## Freeze evidence 與自我檢查

- Basis：`GKB-SCENARIO-v1` `2fa4592e9de3bb19d0ae731033a057dea88478ce8084086cdcc8c62707c1475b`；`GKB-TRUST-v1` `9d00f52706e8cfeee08faffd20b580face82cc7c5e5f93471264c395fde610f9`；`GKB-ACCEPTANCE-v1` `d9dc91c827a4d8c398063a7505991af54d0a5359528870070b29d7dbab2109e5`；`GKB-DEFERRED-v1` `144a3744b88e55b1030ffac4bfcbc91e7985ef0c855e8b6ed4097488d295e6db`；J1 independent review `2728b3a1df89047db7ffeee2143df88660cf4f8e9a4acdf2fc0259b877fad9cd`。
- Strongest counterexample checked：把可長駐服務或較大模型誤當成可跨 task 重用的能力證明。此剖面要求每個 family 的 matching evidence、隔離 context 與 measured capacity，因此拒絕該推論。
- Completeness boundary：本剖面提供 GK02／GK05／GK06／GK07／GK08 的 design-fit inputs；實際 contract、schema、targets、API、configuration 與 benchmark 尚未綁定，不能宣稱可執行。
