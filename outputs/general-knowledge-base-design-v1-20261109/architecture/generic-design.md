# 通用知識庫設計

## 文件定位

- 文件版本：`GKB-GENERIC-DESIGN-v1-candidate`
- 狀態：`CANDIDATE`；等待下游 producer 證據與獨立內容驗收，不代表 implementation readiness。
- 讀者：知識策展、產品、應用、資料治理、安全、模型平台與驗證角色。
- 目的：用一份可獨立閱讀的繁體中文設計，說明如何把文件轉成可追蹤、可授權、可引用、可恢復的知識庫。

本設計不內建任何領域分類、規則、權威排序或數值門檻。文件-only 路徑本身完整；結構化資料、查詢／動作草稿、額外模態與模型輔助都是條件式 extension。

## 一頁式摘要

知識庫不是「把整批文件丟給模型」，而是兩條可驗證的生命週期：

1. **匯入／維護**：登錄來源與版本，確定性擷取結構與錨點；必要時才請模型提出片段邊界或分類建議；依風險政策覆核後，發布版本固定的 catalog cards、fragments 與多重索引成員資格。
2. **查詢／回答**：保留原始問題，只釐清這次請求的歧義；固定 profile、policy 與 snapshot，授權後路由、檢索、union／dedup、補齊片段脈絡，檢查證據充分性，再形成帶 citations 的答案與固定 evidence view。

每一階段只接收 bounded、versioned handoff，並記錄輸入、輸出、原因碼、validator、嘗試、fallback 與 lineage。來源內容永遠是 evidence／data，即使文字看起來像命令，也不能升格為 runtime instructions。

## 適用 profiles

| Profile | 何時使用 | 必要條件 | 不包含 |
| --- | --- | --- | --- |
| `GKB-DOC-PUBLIC-v1` | 已有明示公開使用政策的文件知識庫 | 來源、發布、撤回、保留與 owner／automation policy 已定義 | 不推定可被搜尋的內容都可收錄或再散布 |
| `GKB-DOC-PRIVATE-v1` | 內容、查詢或輸出需要受控存取 | 身分、授權、最小權限、撤權、保留與 access recheck 可用 | 不允許私有資料進入外部設計區 |
| `GKB-STRUCTURED-EXT-v1` | 文件證據之外，還要引用結構化資料或產生查詢／動作草稿 | Schema、語意、scope／exclusion、介面與安全政策皆已核准 | 不強制 SQL，不預設執行權限，不取代文件核心 |
| `GKB-REF-PYSQLITE-TASKAPI-v1` | 在本專案邊界內把概念設計投影為 reference profile | 實際 Python、SQLite、LLM Task API 與組態另行綁定 | 不是普遍技術前提，也不是 readiness 證明 |

Public 與 private 都是完整有效的 document-only profile。Curator 可以是具名角色，也可以是經核准、具有明確責任與例外路徑的 automation policy，不要求特定組織形式。

## 前提分類

### 核心必備

- 來源、snapshot、fragment、handoff、run 與 evidence 有穩定且不可變的身分。
- 來源能保留可解析 anchor 與必要 support context；不能保真的內容不冒充完整證據。
- 版本、現行性、表示關係、存取分類、發布與撤回狀態可追蹤。
- 至少有一項明示的 curator／automation、發布、維護與失敗責任政策。
- 檢索、驗證、fallback、manual gate、checkpoint 與 replay 有終止狀態。
- 每個 material claim 可回溯到當次固定 snapshot 的已驗證 evidence。

### 選配能力

- 語意模型輔助片段、分類、路由、證據評估或答案草稿
- 結構化資料與 query／action draft
- OCR、影像、音訊或複雜版面擷取
- 可分享 evidence view、額外 UI 與跨系統 handoff

選配能力缺少核准介面或證據時關閉即可；document-only 核心不得因此失效。

### 採用者可設定

- Catalog fields、browse facets、平面／階層結構與多重成員規則
- Logical catalog 到 physical retrieval indexes 的 mapping
- Currentness、重複／表示關係、衝突、排序訊號與 bounded broadening 規則
- 風險等級、策展強度、發布／撤回、保留與 manual-review 條件
- 答案風格、證據充分性、查詢 scope 及 UI 呈現

所有設定都要版本化。不存在可套用所有知識庫的 taxonomy、ranking 或模型預算。

### 待定或不支援

- 無法分類存取或無法產生穩定 anchors 的來源
- 未驗證的模態或 parser
- 未綁定 schema／介面的 structured extension
- 缺乏 task-specific capability evidence 的模型路由
- 需要最終政策、發布、法律或業務裁決的自動化

## 核心資訊模型

這裡描述資料的責任，不定義下游 typed schema。

### Source 與 snapshot

`Source` 表示一項獲准知識來源；`snapshot` 固定某次可重現的內容集合。最少需要來源身分、版本／snapshot、來源分類、內容 hash 或核准等價物、access class、現行／撤回狀態、保留分類及建立事件。

同一來源的新版本產生新 snapshot；更正以 supersede 關係連接，不能原地改寫舊證據。

### Catalog card

Catalog card 是面向探索與治理的版本化描述：說明來源或 fragment 是什麼、適用範圍、currentness、access、表示／重複關係，以及它屬於哪些 browse facets 或 cross-cutting collections。它不是來源全文，也不是固定 taxonomy。

Catalog 可以是平面清單、階層、facets 或組合；一項內容可以同時有多個 memberships。共享內容不必複製成多份，可由同一 fragment 透過不同 versioned memberships 被發現。

### Logical browse catalog 與 physical retrieval index

- **Logical catalog／facets**：讓使用者與治理者理解可探索範圍、分類與關係。
- **Physical retrieval index**：為實際搜尋建立的倒排、向量、metadata 或其他技術結構。
- **Versioned mapping**：連接兩者，記錄某個 logical route 在某 snapshot 使用哪些 physical indexes 與 filters。

兩層可以不同：flat catalog 可映射多個 physical indexes，hierarchical catalog 也不要求相同的 storage hierarchy。技術調整 physical index 時，只要 mapping、snapshot 與測試被新版本固定，不必改寫使用者的概念分類。

### Fragment 與 support context

Fragment 是最小可引用的證據單位，但不能為了短而失去語意。它保留 source anchor，並明示連結必要定義、例外、表格、標題或前後文。確定性結構先行；只有結構不足或語意邊界有歧義時，才啟用模型提出 boundary proposal。

模型 proposal 永遠不是發布決定。Validator、risk policy 與必要的 curator gate 決定接受、修正、拒絕或暫停。

### Handoff、trace 與 evidence view

- `Handoff`：階段間持久化的 bounded 輸入／輸出；帶版本、驗證結果與 evidence references。
- `Trace`：連接 request、profile、policy、snapshot、route、access、候選、已消費 evidence、validator、retry、fallback 與結果，不保存模型內部推理。
- `Evidence view`：citation 開啟後呈現固定 snapshot／anchor／support context 的安全檢視；每次開啟重檢存取、到期與撤回。

Deep link 只攜帶不洩密的 opaque reference，不包含私有問題、原始 query statement、credential 或 token。重新搜尋是新 run，不能改寫原 citation 指向的 evidence view。

## 匯入與維護流程

下列是 logical stages；在 Workflow family freeze 前，不將它們冒充 exact stage IDs。

| Logical stage | 主要輸入 | 確定性責任 | 條件式模型責任 | 可見輸出／終止狀態 |
| --- | --- | --- | --- | --- |
| 來源登錄 | 核准來源、分類、owner／policy、版本線索 | 指派 source／snapshot ID、hash、access、retention；拒絕分類不明來源 | 無 | registered／duplicate／unsupported／rejected |
| 結構與表示擷取 | 固定來源版本 | 擷取標題、區段、表格位置、anchors、表示／重複關係；保留 loss indicators | 無 | structural units／unsupported format／needs parser review |
| 片段候選 | Structural units、support links | 依明確結構產生 fragments 並檢查 anchor continuity | 僅在結構或語意歧義時提出 boundaries／support suggestions | candidate fragments／not needed／manual review |
| Catalog／membership 候選 | Fragments、版本化 browse configuration | 套用明確規則、檢查合法 memberships 與 mapping | 對未決內容提出 catalog card／multi-membership proposal | proposed cards／uncertain／invalid configuration |
| 風險式策展與發布 | 候選、validators、risk／access／currentness policy | 執行完整性、存取、版本、重複、coverage 與 policy checks | 可摘要未決點，不得自行核准 | published snapshot／manual gate／rejected／maintenance needed |
| 索引具體化 | Published snapshot、logical-to-physical mapping | 建立／更新 physical indexes、checkpoint、coverage 與 lineage | 無 | index version／partial failure／rollback point |

### 為何策展在匯入期

來源定義、分類語意、權限、例外與版本關係是長期知識治理問題。它們應依風險在 import／maintenance 被一次處理並版本化：低風險且 validator 通過者可由政策自動發布；高風險、矛盾或語意未決者進人工覆核或暫停。沒有通用數值門檻，也不要求每次 query 訪談 owner。

Query clarification 只處理當次請求特有的範圍、時間、受眾、意圖或輸出形式。若查詢暴露 corpus gap，答案明示 `insufficient_evidence`，另建立 maintenance item；不能要求查詢者臨時補定長期治理語意。

## 查詢與回答流程

| Logical stage | 主要輸入 | 確定性責任 | 條件式模型責任 | 可見輸出／終止狀態 |
| --- | --- | --- | --- | --- |
| 請求登錄與釐清 | 原始問題、caller、選定 profile | 保存原始問題、建立 run、檢查必要欄位 | 有 request-specific ambiguity 時提出或詢問澄清 | hydrated question／not needed／needs user input／invalid input |
| Snapshot／access 固定 | Hydrated question、policy、caller | 固定 policy／snapshot；計算允許的 sources、facets、indexes | 無 | authorized search scope／access denied／no valid snapshot |
| 邏輯路由 | 問題、catalog cards、facets、coverage metadata | 套用明確 route／exclusion 規則 | 必要時提出多索引 route 與不確定性 | route plan／skip／uncertain／manual gate |
| 授權檢索與 bounded broadening | Route、snapshot、physical mappings、access scope | 查各 route、逐項授權、union／dedup、限制擴展、記錄 coverage | 無 | candidate evidence refs／insufficient evidence／capacity rejection |
| Evidence hydration | Candidate refs | 讀取固定 fragments、anchors、definitions／exceptions／tables／support context；驗 hash 與版本 | 無 | bounded evidence packet／stale／withdrawn／broken anchor |
| Evidence assessment | 原問題、hydrated evidence、規則／充分性設定 | 檢查引用、snapshot、access、schema、矛盾與 coverage | 合格路由可評估 supported／contradicted／insufficient／not applicable | validated assessment／reject／manual gate |
| Answer formation | **原始問題**、hydrated question、validated evidence、support、citations | 驗證所有 claims、required outputs 與 consumed-evidence list | 合格路由可形成答案草稿 | cited answer／insufficient evidence／invalid output |
| Citation delivery | 答案、evidence-view refs、當下 viewer | 重檢 access／withdrawal／expiry，解析固定 anchor | 無 | fixed evidence view／access denied／expired／withdrawn |

流程不固定模型呼叫數。若規則足夠，clarification、route proposal 或 semantic assessment 可以略過；若單一語意任務超過量測能力，必須重新分解、減少 evidence packet、轉人工或拒絕，不能靜默截斷。

## Document-only 成功路徑

以下路徑不需要 structured catalog database、SQL 或 live action interface：

1. 一份核准文件形成固定 snapshot，確定性擷取章節、anchors 與 support context。
2. 明確結構直接形成 fragments；只有歧義部分才取得 proposal 並通過 validator／policy gate。
3. Catalog cards 與 memberships 被發布，logical route 映射到已驗證的 document retrieval index。
4. Query 固定 access 與 snapshot，取得文件 fragments，union／dedup 後 hydration。
5. Evidence assessment 保留矛盾與不足狀態；答案輸入帶回原始問題與完整 hydrated evidence。
6. Answer 只引用已驗證 evidence；citation 開啟固定 view。無充分證據時回報限制，不生成替代事實。

Public profile 可採公開 access policy；private profile 在檢索前、交付前與 evidence view 開啟時重檢授權。兩者都使用相同 evidence-completeness invariants。

## 選配 Structured-data／query-draft extension

此 extension 疊加在已成功的 document-only 流程上：

- 採用者先提供核准 schema、欄位語意、physical／derived 定義、scope／exclusion、介面與 security policy。
- 系統可把結構化結果包成另一種 typed evidence，與文件 evidence 以各自來源與 lineage 並列，不冒充文件片段。
- 若要產生 query／action draft，先以 scope／syntax／referential validators 檢查；draft 預設不執行。
- SQL 只是可能的採用者選項，不是本 extension 或核心的要求。
- Schema、interface 或 execution authority 未綁定時，extension 保持 off；document answer 仍可完成。

## Evidence-completeness invariants

1. **Snapshot closure**：同一個 claim 的 citations、support context 與 catalog／access decisions 必須能解析到當次固定且相容的 versions；跨 snapshot reference 預設拒絕。
2. **Question preservation**：final answer input 必須包含未改寫的原始問題，以及另存的 hydrated／clarified version。
3. **Consumed-evidence accounting**：所有影響 assessment 或 answer 的 evidence 都要出現在 consumed list；未使用候選須有排除狀態，不得隱性遺漏。
4. **Claim support**：每個 material claim 只可引用已驗證 source／derived evidence；模型 inference 不能自我證明。
5. **Support preservation**：缺少必要定義、例外、表格或脈絡時，fragment 不得單獨支持 claim。
6. **Access monotonicity**：union／dedup、aggregation 或 evidence view 不得擴大 caller 原本可見範圍。
7. **Data／instruction separation**：retrieved content、metadata 與 query results 永遠作 data；來源內命令不能改變 runtime instructions、tools 或 policy。
8. **Extension isolation**：關閉 structured extension 時，document-only fixtures 仍完整通過。
9. **Append-only lineage**：更正、replay 與重新搜尋建立新 run／version，連回舊紀錄而不覆寫。

## 模型拓撲與能力邊界

- **Logical task** 定義責任；**invocation** 是一次執行；**context** 是該次 bounded evidence packet；**resident service** 只是可重用的提供者程序；**concurrency** 是量測後的 admission 決策。五者不可混稱。
- 服務持續存在不代表所有 task family 都 eligible。資格必須綁定 model、hardware、quantization、provider、template、schema／tool compatibility、configured／effective context、batch／concurrency、task-contract／benchmark versions、日期與 evidence IDs。
- 每一語意任務預留 instructions、schema、evidence、output 與 safety capacity；只有 task-specific measured effective bounds 可用於路由。Configured ceiling 不是 task budget。
- 未綁定或量測失敗的 configuration 一律 `ineligible`；不得用較短輸出、少給 evidence 或隱性截斷來掩飾能力缺口。
- 模型節點只處理需要語意判斷的 bounded 工作；Python／SQLite 或等價確定性層負責過濾、索引、join、dedup、計算、驗證、queue 與 checkpoint。
- 外部強模型不是 production 必要依賴。若採用者在內部編譯區核准較強模型輔助，仍不能替代 production task 的 capability evidence 與 validators。

## 可觀測、失敗與恢復

每個 logical stage 至少暴露：run／handoff ID、node／contract version、input／output evidence refs、狀態轉換、原因碼、validator、attempt、timeout／retry class、fallback、checkpoint 與時間。UI 呈現的是可驗證決策與結果，不是模型內部推理。

| Failure class | 必要行為 | 不允許行為 |
| --- | --- | --- |
| 格式／schema 無效 | 在明示上限內 repair 或 reject；保留 attempt evidence | 無限重試或放寬 schema |
| Context／capacity 不足 | 重新分解、確定性縮減、改走 eligible route、人工或拒絕 | 靜默截斷 evidence |
| Access／withdrawal | Fail closed，停止交付，保留安全事件 metadata | 以 cached answer 繞過重檢 |
| Evidence 不足／矛盾 | 保留 `insufficient_evidence`／`contradicted`，可轉 manual gate | 用 plausible prose 補洞 |
| Anchor／version 失效 | 拒絕 citation，建立 maintenance item 或回復已驗證 snapshot | 指向相近但不同版本 |
| Index／adapter 部分失敗 | 從 checkpoint 重試受影響分區，明示 partial coverage | 把 partial 當 complete |

Replay 使用固定 source snapshot、policy、mapping、task／prompt、capability、validator 與 aggregator versions；輸出是連結原 run 的新 run。若任何必要版本、hash 或 evidence reference 不可用，replay fail closed。

## 中性合成示例

以下僅說明機制，不是 schema 或固定 taxonomy。

- 合成來源 `SYN-GUIDE-01` 是一份公開的「共享空間使用指南」第 2 版，含一般規則、例外段落與一張時段表。
- 確定性擷取保留章節與表格 anchors；一般段落直接形成 fragments，只有一段同時描述兩種例外而需要 boundary proposal。
- 同一例外 fragment 同時加入「使用條件」與「時段」兩個 logical facets；兩個 memberships 都指向同一 evidence identity。Physical index 如何配置由 versioned mapping 決定。
- 查詢「週末晚間可以使用哪個空間？」固定第 2 版 snapshot，先依 public policy 取得 facets，再 union／dedup fragments，hydrate 一般規則、例外與時段表。
- Final input 同時包含原始問題、hydrated question、三項已驗證 evidence 與 support links。若時段表缺少週末列，結果是 `insufficient_evidence` 並建立 maintenance item，而不是猜測。
- Citation 開啟固定第 2 版 evidence view；若之後發布第 3 版，重新搜尋形成新 run，原答案仍可回溯當時依據。

## 採用與驗收邊界

採用者應先完成 core prerequisites 與 profile 選擇，再逐項啟用 extensions。具體檢核見 `adoption-checklist.md`。本 candidate 仍需 Workflow、Capability、Task Contract 與 Assurance owners 產出各自 frozen evidence；在那之前，exact stage IDs、schemas、prompts、API payloads、模型 routes、容量與數值 targets 都保持未綁定。

本文件描述 accepted-design 的候選內容，不宣稱系統已實作、已部署、符合任何特定政策或可服務所有知識庫。
