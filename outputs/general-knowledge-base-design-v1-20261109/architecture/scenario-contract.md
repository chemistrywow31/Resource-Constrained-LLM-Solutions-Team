# 通用知識庫情境契約

## 文件狀態

- Engagement ID：`general-knowledge-base-design-v1`
- 穩定任務路徑：`general-knowledge-base-design-v1/intake-solution-architecture`
- 凍結版本：`GKB-SCENARIO-v1`
- 狀態：`FROZEN — J1 PASS`；獨立唯讀 intake check：`assurance/intake-review.md`；受閱報告 SHA-256 `79ac11f7ceee4f1fa3f430b8cb53313f1ac05406cd9ae187e41818f932558e97`，append-only closeout 後 SHA-256 `2728b3a1df89047db7ffeee2143df88660cf4f8e9a4acdf2fc0259b877fad9cd`。

## J1 preflight

### Knowns

- 目標是產出可獨立閱讀、領域中立的繁體中文知識庫功能設計。
- 核心路徑必須在只有文件、沒有結構化資料庫或查詢語言時成立。
- 必須保留版本化多索引、片段、交接、追蹤與深連結機制，並區分概念需求與本專案參考技術設定。
- 所有範例只能使用明示為合成且中性的內容；本工作只做設計，不執行或部署系統。

### Unknowns

- 採用者的語料、格式、分類、存取政策、領域語意、維護責任與風險容忍度。
- 實際 API、介面卡、資料形狀、硬體、模型組態、有效上下文、吞吐與品質目標。
- 選配結構化資料的 schema、查詢語言、執行權限與安全邊界。

### Approach

- 以核心、選配、可設定與不支援／待定四類前提表達適用性。
- 先凍結邏輯 profile 與 prospective task-family ID；實際節點分解、prompt、schema、路由與模型資格由下游證據決定。
- 將無法安全假設的事實登錄為 deferred input，未綁定路徑一律不得宣稱可上線。

### Risks

- 把某一採用者的分類、排序、查詢或治理習慣誤寫成通則。
- 只更換名詞卻保留隱含領域假設。
- 把選配的結構化資料、SQL、固定模型呼叫數或單一技術棧誤寫成核心前提。
- 把 configured ceiling、介面存在或模型可用性誤當成量測後的任務能力。

## 目標與使用者

### 功能目標

設計一個可移植的知識庫生命週期：將核准來源匯入為有版本、有錨點、有多重索引關係的可檢索片段；在查詢時以最小充分證據包完成授權檢索、證據檢查與答案形成；全程保留可驗證交接、來源追蹤、失敗狀態、恢復與固定證據檢視。

### 預期使用者／消費者

- 知識策展與維護角色
- 存取政策與資料治理角色
- 應用、檢索與整合設計角色
- 功能驗證與風險審查角色
- 經授權的知識查詢者

上述皆為角色而非個人身分；採用者必須在內部指定實際 owner。

## 適用性與前提

### 最低核心前提

1. 來源可被賦予穩定來源 ID、版本／快照 ID、內容雜湊或核准等價物，以及保留分類。
2. 可保存可解析的來源錨點與必要支援脈絡；無法保真擷取的內容不得冒充完整證據。
3. 每個來源、片段、索引成員資格與輸出都可標示存取狀態、版本／現行狀態與來源類型。
4. 至少有一個明示的發布、撤回與維護責任政策；owner 可是具名角色或經核准的自動化政策。
5. 檢索、去重、驗證、失敗與人工閘門具有可終止狀態，且不依賴模型隱藏記憶。
6. 系統能持久化版本化交接與 lineage，並以新 run 保留重播結果而非覆寫歷史。

### 選配前提

- 私有內容：需要身分、授權、最小權限、撤權與每次交付前的存取重檢。
- 結構化資料／查詢草稿：需要核准 schema、欄位語意、可用查詢介面、範圍與排除規則；執行權限另行核准，非草稿功能的前提。
- OCR、音訊、影像或其他模態：需要可量測的擷取與錨點保真度；未驗證前列為不支援。
- 可分享的固定證據檢視：需要安全的檢視服務、存取重檢、到期／撤回與不洩漏 token 的連結機制。
- 語意模型節點：需要 task-specific capability evidence、封閉輸出驗證與明確 fallback；沒有合格路由時核心確定性流程仍須安全拒絕或轉人工。

### 採用者可設定語意

- 分類面向、平面或階層式 browse catalog、層級深度、多重成員資格與跨面向探索規則
- 面向使用者的邏輯 catalog／facets 與背後 physical retrieval indexes 的映射；兩者不得混稱或被迫採相同結構
- 來源現行性、相互關係、重複／表示版本與衝突處理方式
- 權威性或排序訊號、擴展界限、證據充分性及答案風格
- 風險分級、策展強度、發布閘門、保留期與人工覆核條件

這些是版本化設定，不是固定 taxonomy、普遍權威排序或本設計內建事實。

### 不支援／待定

- 無法產生穩定錨點或無法判斷存取分類的來源
- 未核准的私有內容匯出、跨區共享或模型處理
- 未量測模型組態上的語意任務、容量、延遲或並行保證
- 未綁定 schema／介面的結構化查詢與任何未核准的動作執行
- 需要法律、政策、發布或最終業務裁決的使用情境

## 凍結的邏輯 profiles

| Profile ID | 核心內容 | 成立條件 | 非主張 |
| --- | --- | --- | --- |
| `GKB-DOC-PUBLIC-v1` | 公開政策下的文件匯入、檢索、回答與固定證據檢視 | 來源可公開使用且發布／撤回政策明示 | 不代表所有網路內容均可收錄或再散布 |
| `GKB-DOC-PRIVATE-v1` | 具身分與授權的文件匯入、檢索、回答與證據交付 | 採用者提供存取控制、保留與撤權介面 | 不允許私有內容進入外部設計區 |
| `GKB-STRUCTURED-EXT-v1` | 疊加於任一文件 profile 的結構化證據與查詢／動作草稿 | schema、語意、介面與安全政策已核准 | 不要求 SQL；不含預設執行權限 |
| `GKB-REF-PYSQLITE-TASKAPI-v1` | 本專案的 Python + SQLite + LLM Task API 參考實作邊界 | 實際介面與組態另行綁定並驗證 | 不是所有知識庫的概念前提或通用就緒證明 |

## 凍結的 prospective task families

| Task family ID | 邏輯責任 | 允許的實作類別 |
| --- | --- | --- |
| `GKB-IMPORT-STRUCTURE-v1` | 確定性擷取結構、錨點、表示與版本關係 | Python／等價確定性處理 |
| `GKB-IMPORT-BOUNDARY-PROPOSAL-v1` | 結構不足或語意邊界有歧義時，提出片段界線與支援脈絡建議 | 選擇性 LLM proposal + validator／人工閘門；不是每份來源必跑 |
| `GKB-IMPORT-MEMBERSHIP-PROPOSAL-v1` | 提出 catalog card 與多索引成員資格建議 | LLM proposal + policy validation |
| `GKB-QUERY-CLARIFICATION-v1` | 只釐清當次請求的範圍、時間、受眾或輸出需要 | 規則、互動或 bounded semantic task |
| `GKB-QUERY-ROUTE-PROPOSAL-v1` | 提出索引路由、跨面向探索與 bounded broadening 建議 | LLM proposal + deterministic authorization/retrieval |
| `GKB-QUERY-EVIDENCE-ASSESSMENT-v1` | 檢查候選證據的支持、矛盾、缺口與充分性 | Validator／bounded semantic task |
| `GKB-QUERY-ANSWER-DRAFT-v1` | 依原始問題與 hydrated evidence 形成可引用草稿 | Bounded semantic task + output validator |
| `GKB-EXT-QUERY-DRAFT-v1` | 依核准 schema 形成結構化查詢／動作草稿 | 選配 task + syntax／scope validator；預設不執行 |

這些 ID 固定責任名稱與版本邊界，不固定 taxonomy、節點數、模型呼叫數、prompt、schema、排序或並行度。下游可依量測證據分解、合併或略過 invocation，但須保留責任、可見狀態與 lineage。

## 核心機制範圍

1. **版本化 catalog 與多索引**：catalog card 記錄來源／片段身分、版本、現行性、存取分類、表示與多重成員資格。面向 browse 的 catalog／facets 可為平面或階層；physical retrieval indexes 可依技術需求另行設計，兩者以版本化 mapping 連接而非等同。
2. **片段與支援脈絡**：片段保存來源錨點，並明示連結必要定義、例外、表格或前後文。先使用確定性結構；只有結構或語意邊界有歧義時才啟用 LLM proposal，且不得取代結構驗證或發布決策。
3. **版本固定檢索**：先決定授權範圍與索引路由，再在固定 snapshot 中檢索；路由區域的候選以穩定身分 union／dedup，必要時 bounded broadening，無結果或不確定可明示略過、拒絕或轉人工。
4. **持久化交接**：各階段只消費 typed、versioned、可驗證 handoff；最終草稿輸入必須帶回原始問題與 hydrated、清楚標示的證據及支援脈絡。
5. **完整追蹤**：trace 串連請求、profile／設定版本、snapshot、路由、授權決策、候選、已消費證據、validator、重試、fallback 與輸出；不儲存模型內部推理。
6. **固定證據深連結**：引用指向固定 evidence view、錨點與脈絡，開啟時重檢存取與撤回狀態；不得包含私有查詢、原始查詢語句、憑證或 token。重新搜尋是新 run，不得改寫原引用。

被檢索的文件、metadata 與片段在任何階段都只能作 evidence／data；即使內容長得像命令，也不得提升為 runtime、system、tool 或 policy instructions。

## 中性 stage I/O 骨架

| Stage | 最小輸入 | 可見輸出／狀態 |
| --- | --- | --- |
| Import structure | 核准來源 `SYN-DOC-01`、source version、access class | 結構、錨點、表示、hash；或 `unsupported_format` |
| Import proposal（條件式） | 結構片段與歧義標記 | 邊界／membership proposal、confidence class、review need；或 `not_needed` |
| Publication | 已驗證片段、版本化分類／access／risk policy | published snapshot membership；或 `manual_review`／`rejected` |
| Query clarification（條件式） | 原始問題與 request-specific ambiguity | hydrated question；或 `not_needed`／`needs_user_input` |
| Authorized retrieval | hydrated question、profile／snapshot／route、caller access | union／dedup 後 evidence IDs、coverage／uncertainty；或 `insufficient_evidence`／`access_denied` |
| Evidence assessment／answer | 原始問題、hydrated evidence、support context、citations | typed assessment、cited draft、consumed-evidence list；或 contradiction／manual gate |
| Evidence view | citation、viewer identity、current access／withdrawal state | 固定 snapshot／anchor view；或 expired／withdrawn／access denied |

此表只固定責任與 observable states；完整 typed schemas、prompt 與節點 DAG 留給各下游 owner。

## 匯入策展與查詢釐清的分工

- 來源定義、分類語意、例外、版本關係、權限與高風險發布歧義，在匯入／維護期依風險政策交由策展者、領域 owner 或經核准自動化處理。
- 低風險且 validator 通過的項目可依採用者政策自動發布；高風險、互相矛盾或語意未決者須暫停發布或人工覆核。沒有固定數值門檻。
- 查詢期只釐清該次請求的範圍、時間、受眾、意圖或輸出形式；不得把語料治理缺口轉嫁給每位查詢者。
- 查詢暴露的知識缺口回到維護佇列並建立新版本，不在當次回答中用合理猜測補齊。

## 技術與資源邊界

### 可移植概念層

任何實作技術均須提供等價的不可變身分、版本固定、授權過濾、確定性縮減、bounded semantic tasks、封閉驗證、交接持久化、lineage、checkpoint、fallback 與人工閘門。這些是功能需求，不指定資料庫或模型產品。

### 本專案參考 profile

- Python：版本與限制 `UNKNOWN`；負責確定性擷取、過濾、封裝與驗證。
- SQLite：版本、擴充、資料量與並行限制 `UNKNOWN`；負責本地版本化索引、交接、事件與 checkpoint。
- LLM Task API：實際 endpoint、payload、驗證與錯誤語意 `UNKNOWN`；只作 provider boundary，不直接控制模型伺服器。
- Configured context ceiling：`UNKNOWN`。
- Measured effective capacity：`NOT_YET_MEASURED`；所有 task-family／組態路由在取得 task-specific evidence 前皆為 `ineligible`。
- 外部強模型不是 production 必要依賴；任何內部編譯輔助也須在採用者控制區內另行核准。

## In scope

- 上述 profiles、task-family 責任與核心機制的功能設計
- 文件匯入／查詢階段、可見 I/O、失敗、重試、fallback、replay 與人工閘門
- 選配結構化資料／查詢草稿 extension contract
- 採用前提、風險式策展、觀測、證據完整性與 portable handoff

## Out of scope

- 固定分類法、部門結構、普遍權威排序、數值門檻或固定模型呼叫拓撲
- 生產程式、資料庫、API、介面卡、憑證、部署、營運或資料遷移
- 未核准查詢／動作的自動執行與任何最終政策、發布或業務決策
- 任何「所有知識庫可原樣採用」或未量測的 readiness、品質、容量、延遲宣稱

## 預期 solution artifacts

- 本 Architecture family 的 intake 契約、主要通用設計、採用檢核表與最終 manifest
- 後續 owner 分別產出的 capability snapshot、workflow、task contracts 與 assurance artifacts
- 便攜套件由指定的套件 owner 組裝；本文件不預先定義其實作內容

## J1 freeze evidence

本凍結版本已提供下游可引用的 profile／task-family ID、概念責任、信任邊界前提與 deferred facts。獨立 intake reviewer 已逐項驗證 scope、trust、acceptance 與 deferred completeness；後續語意變更須產生新版本並重新驗收，不得就地改寫本 J1 baseline。
