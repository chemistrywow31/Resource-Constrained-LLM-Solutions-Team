# 通用知識庫採用檢核表

## 使用方式

- 文件版本：`GKB-ADOPTION-CHECKLIST-v1-candidate`
- 狀態：`CANDIDATE`；這是設計採用檢核，不是 production readiness、release 或合規核准。
- 每項填 `YES`、`NO`、`DEFERRED` 或 `N/A`，並附 owner、版本化 evidence reference 與重開條件。
- 所有標為 **Core gate** 的項目必須是 `YES`，才能進入採用者的內部編譯；`DEFERRED` 不能被當成 PASS。
- Extension 可維持 `OFF`，不阻擋完整 document-only profile。

## A. Profile 與範圍

- [ ] **Core gate** 已選 `GKB-DOC-PUBLIC-v1`、`GKB-DOC-PRIVATE-v1` 或兩者，並寫明選擇理由。
- [ ] **Core gate** Public policy 或 private identity／authorization policy 已版本化；不能只由來源位置推定公開性。
- [ ] **Core gate** 使用者、允許用途、non-goals、最終人工作業與禁止自動決策均明示。
- [ ] Curator 是具名角色或經核准 automation policy，且有例外／升級 owner；不要求特定組織形式。
- [ ] Structured-data、query／action draft、額外模態與 evidence-view sharing 各自標為 `ON`、`OFF` 或 `DEFERRED`。
- [ ] 沒有宣稱所有知識庫都能原樣採用，或把未量測實作寫成 ready。

## B. 來源、版本與 anchors

- [ ] **Core gate** 每個來源可取得穩定 source ID、snapshot／version、hash 或核准等價物、classification 與 retention class。
- [ ] **Core gate** Parser 能保存可解析 anchors，並對遺失結構、表格、定義、例外或 support context 顯示 loss state。
- [ ] **Core gate** Current、superseded、withdrawn、duplicate 與 alternative representation 關係有版本化語意。
- [ ] **Core gate** 未分類、anchor 不可靠或格式不支援的來源會 fail closed／manual gate，不冒充完整 evidence。
- [ ] OCR、影像、音訊或複雜版面只有在各自 fixture 與保真度驗證通過後才啟用。

## C. Catalog、facets 與 physical indexes

- [ ] **Core gate** Browse catalog 是 flat、hierarchical、faceted 或混合已明示，且不是固定通用 taxonomy。
- [ ] **Core gate** 一個 source／fragment 可具有多個 versioned memberships；共享內容不靠未追蹤複製實現。
- [ ] **Core gate** Logical catalog／facets 與 physical retrieval indexes 分開定義，並有 versioned mapping。
- [ ] **Core gate** Cross-cutting discovery、route-local union／dedup、skip／uncertainty、coverage 與 bounded broadening 都有可見狀態。
- [ ] Ranking／authority／currentness／conflict semantics 由採用者版本化，沒有無來源的預設規則或數值門檻。
- [ ] Physical index 改版不會靜默改寫 logical catalog、snapshot 或既有 citation。

## D. Import／maintenance governance

- [ ] **Core gate** 確定性結構擷取先於任何模型 boundary／classification proposal。
- [ ] **Core gate** LLM splitting 是 ambiguity-triggered、proposal-only；明確結構不強制呼叫模型。
- [ ] **Core gate** Proposal 經 schema、anchor、access、version、coverage 與 policy validators 後才可能發布。
- [ ] **Core gate** Risk policy 明示哪些情況自動發布、抽樣、人工覆核、訪談、拒絕或暫停；沒有假裝通用的門檻。
- [ ] **Core gate** 長期分類、定義、權限、例外與版本缺口回到 import／maintenance，不轉嫁給每次 query。
- [ ] 發布、撤回、re-index、maintenance item 與 supersede 都有 owner、checkpoint 與 lineage。

## E. Query 與 document-only 完整性

- [ ] **Core gate** 原始問題不可變保存；clarification 另存 hydrated question，只處理 request-specific ambiguity。
- [ ] **Core gate** Profile、policy、snapshot 與 caller access 在檢索前固定，授權 filter 不能由模型取代。
- [ ] **Core gate** Route 到 physical index 的 mapping 可解析，且 broadening 有界、可觀測並可停止。
- [ ] **Core gate** 檢索結果先授權，再 union／dedup，然後 hydration anchors、definitions、exceptions、tables 與 support context。
- [ ] **Core gate** Final answer input 同時含原始問題、hydrated evidence、support links、citations 與 consumed-evidence list。
- [ ] **Core gate** Document-only fixture 在 structured extension 關閉時仍能產出 cited answer 或正確的 `insufficient_evidence`。
- [ ] **Core gate** Retrieved content 永遠是 data／evidence；來源內命令不能改變 runtime、tool 或 policy instructions。

## F. Evidence、citation 與 access

- [ ] **Core gate** 每個 material claim 可解析到同一相容 snapshot 的已驗證 evidence；跨 snapshot refs 預設拒絕。
- [ ] **Core gate** 缺 source、anchor、support、question、required output 或 consumed evidence 時 validator fail closed。
- [ ] **Core gate** Access 在檢索前、交付前及 evidence view 開啟時重檢；union／dedup 不擴大可見範圍。
- [ ] Evidence view 固定 snapshot／anchor／context，並安全處理 expiry、withdrawal 與 access loss。
- [ ] Deep link 不含 private question、raw query statement、credential、token 或可逆敏感 payload。
- [ ] Re-search 建立新 run；不改寫既有 citation 或 evidence view。

## G. 模型能力與 provider boundary

- [ ] **Core gate** 沒有模型時，確定性 import、授權、檢索、驗證、失敗與人工路徑仍可安全運作。
- [ ] 每個啟用的 semantic task 都有 task-family／contract version、eligible configuration、prompt／validator version 與 evidence IDs。
- [ ] Model identity 綁定 hardware、quantization、provider、template、schema／tool compatibility、configured／effective context、batch／concurrency、benchmark 與日期。
- [ ] Task budget 為 `instructions + schema + evidence + output reserve + safety reserve`，並以 measured effective capacity 驗證；configured ceiling 不當成可用輸入額度。
- [ ] Logical task、invocation、context、resident service 與 concurrency 分開；服務可重用不等於 task eligible。
- [ ] Unbound／failed configurations 標為 `ineligible`；不得以截斷 evidence、放寬 validator 或外部強模型隱性補救。
- [ ] Reference profile 只透過 Python + SQLite + LLM Task API 邊界設計，不直接控制模型伺服器；其他實作須證明等價功能。

## H. Structured-data／query-draft extension（選配）

- [ ] Extension profile 明確為 `ON`；若不是，以下項目維持 `N/A`，document-only path 不受影響。
- [ ] 核准 schema、欄位語意、physical／derived definitions、scope／exclusion 與 access policy 已版本化。
- [ ] Adapter／query interface、錯誤語意、idempotency 與 audit requirements 已核准；沒有發明 endpoint、payload 或 table。
- [ ] Structured result 以自己的 evidence type、source reference 與 lineage 呈現，不冒充文件 fragment。
- [ ] Query／action draft 通過 syntax、scope、referential 與 security validators；預設不執行。
- [ ] Execution authority 若另行需要，有獨立 owner、sandbox、approval 與 failure containment；SQL 不是必要前提。

## I. 可觀測、恢復與終止

- [ ] **Core gate** 每 stage 可見 input／output refs、version、state、reason、validator、attempt、fallback、checkpoint 與時間。
- [ ] **Core gate** Retry 只處理宣告的 transient／format failures，次數有上限且每次有 evidence。
- [ ] **Core gate** Context overflow、capability mismatch、evidence conflict／insufficiency、access loss 與 partial index failure 各有終止路徑。
- [ ] **Core gate** Deterministic transforms 對相同版本化輸入與 idempotency key 可安全 replay。
- [ ] Replay 固定 source、policy、mapping、task／prompt、model configuration、validator 與 aggregator versions，輸出為 linked new run。
- [ ] UI 顯示可驗證的決策、coverage、failures、retries 與結果，不顯示或索取模型內部推理。

## J. 驗收 fixtures 與 negative checks

- [ ] **Core gate** 至少一個明示中性的 document-only fixture 從 import 走到 cited answer／evidence view。
- [ ] **Core gate** 每個宣告輸入被消費或明示排除，每個必要輸出由 consumer／validator 覆蓋。
- [ ] **Core gate** Negative fixtures 拒絕 invented refs、cross-snapshot refs、broken anchors、missing source／support／question、consumed-evidence omission 與 required-output omission。
- [ ] **Core gate** Instruction-isolation fixture 證明來源內命令只被當成 data。
- [ ] Public 與 private profiles 分別驗證 publication policy、access recheck、withdrawal 與最小可見集合。
- [ ] 若 structured extension 開啟，另有中性 end-to-end fixture；關閉時 core fixture 仍 PASS。
- [ ] Parser／schema execution evidence 與 semantic review 分開；parse 成功不等於語意成功。

## 採用判定

| 判定 | 條件 | 下一步 |
| --- | --- | --- |
| 可進入內部編譯 | 所有 Core gates = `YES`；選定 extensions 的相關項目也 = `YES` | 以實際規則、interfaces、schemas、targets 與 capability records 編譯新版本，接受獨立驗收 |
| Core 可採用、extension 關閉 | 所有 Core gates = `YES`，但某 extension 為 `OFF`／`DEFERRED` | 使用完整 document-only profile；不得暗示 extension 可用 |
| 需要補件 | 任何 Core gate = `DEFERRED`，且尚未跨越安全邊界 | 登錄 provider、safe placeholder、resume trigger；受影響 profile 不啟用 |
| 不可採用 | 任何 Core gate = `NO`，或需要未授權資料、未綁定介面、無終止路徑／無 evidence 的模型能力 | Fail closed；重新設計或拒絕該 profile |

完成本表只代表採用條件被明確化。實際系統仍須由各 owner 提供 frozen workflow、task contracts、capability evidence、validators、evaluation 與獨立 assurance，才能形成 implementation-ready verdict。
