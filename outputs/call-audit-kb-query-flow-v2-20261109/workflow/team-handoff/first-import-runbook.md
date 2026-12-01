# Call Audit 知識庫第一批匯入執行手冊

- Stable task: `call-audit-kb-handoff-research/design-evidence-workflow`
- State: `PRODUCER_FROZEN_TEAM_HANDOFF_2026-11-06`
- Product direction: 共用搜尋入口；文件證據與 CAIS 報表證據分開呈現。
- Boundary: 本手冊是可攜式 team handoff，不是目前應用程式的 CLI、API、migration、資料表或部署指令。

## 交付基線

實作團隊收到五個原始檔與兩份 delivery manifest：

- [source-manifest.json](source-manifest.json)：五個實體來源的完整 SHA-256、bytes、角色、index policy 與本次 snapshot 對帳基線。
- [member-manifest.jsonl](member-manifest.jsonl)：兩個 corpus ZIP 的 190 個實體 member、178 個 content identity、完整 hash、來源 namespace、重複關係、來源角色與匯入意圖。
- [import-receipt-requirements.md](import-receipt-requirements.md)：團隊必須回傳的對帳、失敗、啟用與回滾證據。

所有基線數字只適用 manifest 中的完整 source hash。任何來源 hash 改變都代表新 snapshot，必須另建 manifest 與 receipt；不得把 190、178、269 或 525 寫成永久 production gate。

## 角色與責任

| Owner | 第一批動作 | 必交輸出 |
| --- | --- | --- |
| Import lead | 登記 batch/run，鎖定 manifest 版本，協調各 gate | batch summary、stage receipts、未決項與最終 handoff index |
| Source registrar | 接收五檔、計算 bytes/hash、以安全方式列 ZIP members | source receipt、member reconciliation、source mismatch list |
| Security/ACL owner | 綁定 library/member 可見範圍；核定 restricted evidence store | namespace/member ACL mapping、deny tests、raw SQL/常數 containment 決定 |
| Document extraction owner | 對 190 corpus members 做格式抽取、anchor、table/image/OCR coverage | extraction ledger、anchor ledger、format failure/review lists |
| Content owner | 依角色裁定 current/superseded/reference/example/curation | currentness/authority decision ledger、eligible activation scope |
| CAIS structure owner | 匯入 report metadata；對 Base/Data 做有界結構候選；保留 Criteria 狀態 | report/program receipt、structure candidate ledger、parse/review lists |
| Assurance owner | 獨立重算單位、hash、狀態、失敗與 scope | import acceptance report、criterion evidence、未過 gate |
| Product/release owner | 只對通過 ACL/currentness/coverage/quality 的 scope 作啟用決定 | activation receipt、rollback target、go/no-go owner decision |

實際人名與系統位置由團隊綁定；任一 owner 未指定時，對應 scope 維持 `blocked`，不以其他角色代簽。

## Gate 0 接收與預檢

1. 將五個原始檔放入公司核准的 immutable staging；不要改名、解壓覆寫原檔或執行其中程式、SQL、DOCM macro。
2. 逐檔重算 bytes 與完整 SHA-256，對 [source manifest](source-manifest.json)。實際值先記 `NOT_RUN/null`，跑完才填；未執行不能填 0。
3. Hash/bytes 完全相同才套用本次基線。若不符，標 `blocked/source_snapshot_mismatch`，保留新檔但另開 snapshot；不得沿用舊 member 清冊或舊三筆截斷結論。
4. 安全列出 ZIP member，拒絕 path traversal、symlink、加密或不可讀 entry；三個 ZIP 的 packaging integrity 需各自留證。
5. `CAIS交接包-2026-11-06.zip` 只作 legacy reference。其 132 members 不進文件知識、一般全文索引或回答 evidence。

Gate 0 輸出：source receipt、五檔 hash evidence、archive safety report，以及 mismatch/blocked list。

## Gate 1 Corpus member 與 content 對帳

1. 對兩個 corpus ZIP 逐 member 核對 portable `ZIP name::member path`、bytes、完整 member hash、格式與 manifest member ID。
2. 預期 snapshot 是 190 個 physical members、178 個 byte content identities、12 組 exact duplicate pairs。三個數要分開回報。
3. 可按 content hash 只做一次 extraction，但每個 physical member 都要保留獨立的 namespace、path、role、ACL/currentness、receipt state 與引用位置。
4. Content dedup 不得擴張權限：使用者只能看到其 authorized member locator；另一 library 的相同 bytes 不會自動增加可見性。
5. Byte-identical 不代表 semantic-current 或同一 logical version；similar PDF/DOCX/TXT representation 也不能只靠 hash 自動合併。

Gate 1 輸出：190-row member receipt、178-content dedup map、duplicate refs、unmatched/extra/missing list。

## Gate 2 依來源角色進 staging

不要把 190 members 全部當成同等權威的 answer evidence。`member-manifest.jsonl` 的 `index_policy` 是第一輪 staging 意圖：

- `candidate_*_evidence_*`：可抽取與建 anchor；通過 ACL/currentness/authority 後才可列入可回答 scope。
- `reference_only_*`：放獨立 reference/history/template scope，不作現行規範權威。
- `example_only_*`：只作案例或測試參考，答案必須標 example。
- `curation_only_*`：只供 taxonomy/topic curation，不進 answer evidence。
- `alternate_representation_*`：連回權威 representation，不成為第二份獨立權威。
- `blocked_pending_*`：可做 metadata 與 review extraction，不得 activation。

Content owner 必須在 receipt 中保留 source role、裁定 owner、裁定依據與狀態；未知 currentness/ACL 的 member 維持 `blocked`。

## Gate 3 文件抽取與 anchor

| 格式 | 第一批必要證據 | 不可推論 |
| --- | --- | --- |
| PDF | physical page count、逐頁文字狀態、page anchor、table/image/sparse-page review state | `pdftotext` 非空不等於版面/OCR/表格完整 |
| DOCX/DOCM | paragraph/table/cell/media coverage、stable paragraph/table anchor；DOCM 只靜態讀取 | 不執行 VBA；文字可讀不等於 table/media 語意完整 |
| legacy DOC | extractor/version、文字與 reading-order review、page/table anchor capability | textutil 成功不等於頁碼、文字框、表格、順序正確 |
| TXT | encoding detection、line anchor、representation relation | 文字版不自動等於權威原檔 |
| XLSX | sheet/cell/range anchor、formula string/embedded-object coverage | 不執行公式；不把 cached/display value 當重新計算結果 |

每個 member 都要進入 `pending/ready/failed/blocked/skipped` 之一，並附 failure/review list reference。29 個尚未目視檢查的 unique sparse PDF pages、legacy DOC layout、Word table/media、XLSX rendering/formula semantics 都必須維持 review/coverage 狀態；不得用全檔文字非空掩蓋。

Gate 3 輸出：per-member extraction state、anchor/coverage ledger、OCR/manual review queue、format-specific exceptions。

## Gate 4 CAIS report 與 restricted evidence

1. Workbook baseline：269 reports、269 Base sections、256 Data sections，Base+Data 共 525 program units；224 個 Criteria_Command 有內容。這些是不同單位，receipt 不得合併。
2. 第一批可 staging/index：report identity、名稱／用途／Criteria_Desc 等已核准描述 metadata，以及 Base/Data presence/locator/status。相似名稱不可自行合併。
3. Base/Data raw SQL、literal/constants 放受控 source/restricted evidence boundary；一般 serving knowledge 只接收通過 validator 的結構候選、cell locator、digest reference、parser/rule/version/status。沒有 containment policy 前，不把 full SQL 或常數放進可搜尋內容。
4. `Criteria_Command` 本批只做 224-present coverage 與 cell locator；完整 parsing 預設 deferred。不得從 placeholder 猜主要時間欄位。`Criteria_Desc` 與 `Criteria_Command` 要分帳。
5. `report_km.txt` 作 versioned rule/description reference，不當成一般文件庫權威全文。
6. 既有 diagnostic probe 的 496 query AST、27 Base errors、2 short exclusions只是 research evidence。它們不是 validated import rows、structure accuracy 或 activation eligibility；本批不得以 496 作成功分母。
7. Join 只標 observed syntax；不得升格為 primary/business key、cardinality 或 grain。任何 derived frequency/normalization 都必須可回報表、program section、cell 與 transform version。

Gate 4 輸出：269-report receipt、525 Base/Data section receipt、224 Criteria-present coverage、restricted-evidence decision、structure candidate/failure/review lists。

## Gate 5 Receipt reconciliation

Import lead 依 [receipt requirements](import-receipt-requirements.md) 對帳。所有實際計數初始為 `NOT_RUN/null`；完成一階段後才填觀察值。每個 failed/blocked/skipped count 必須能下鑽到 item list，不能只留總數。

必要分母至少包含：5 source files、190 corpus members、178 content identities、132 legacy-reference members、269 reports、269 Base、256 Data、525 Base+Data、224 Criteria-present，以及實際產生的 document/page/section/chunk/structure candidates。`chunk`、`candidate` 和 `activated evidence` 都是不同單位。

## Gate 6 Import acceptance 與 activation

Import acceptance 只表示來源、抽取、狀態與 lineage 可對帳；不等於可供使用者搜尋。Activation 必須另有 receipt，逐 scope 列出：

- eligible source/member/content/report/program 範圍；
- ACL/currentness/coverage/quality gate 與 evidence；
- exclusion、blocked/review queues；
- retrieval/index/normalizer/parser/rule 版本；
- product/release owner 決定與 rollback target。

Partial activation 只能明列 eligible scope，例如「特定 current document members」或「CAIS report description metadata」；不得以部分成功宣告全庫 ready。Document evidence 與 CAIS evidence 即使同時 activation，查詢結果仍分開呈現。

## Gate 7 Replay、變更與回滾

- Idempotency requirement：同 source/member content identity、role/ACL/currentness decision、extractor/normalizer/parser/rule version與 work-item boundary 的重跑，不得多出第二份 committed result。
- 任一 source hash、member set、role/currentness、extractor/parser/rule/index policy 改變，都產生新 run/snapshot；保留 parent run、差異與比較，不原地覆蓋。
- 失敗重跑只針對明確 work item；不得為一筆失敗重做無關 corpus。
- Activation rollback 指回先前 accepted active snapshot；第一批若沒有 prior snapshot，rollback 結果是 `no_active_snapshot`，不是回到未驗 staging。
- Rollback 不刪 staging/evidence；標 superseded/inactive，保留 lineage 與 audit receipt。

## 停止條件

以下任一情況停止受影響 scope：source/member hash 不符、archive unsafe、macro/SQL 被要求執行、ACL/currentness 未綁卻準備 activation、restricted SQL/literal 進 serving content、receipt 用 0 代表未執行、缺 item-level failure list、計數單位混用、diagnostic AST 被當 validated import、未知 app interface 被假設成既有事實。

## 團隊回傳包

實作團隊回傳一個 link-based index，至少連結：source receipt、member/content reconciliation、role/currentness/ACL decisions、extraction/anchor coverage、CAIS report/program receipt、failure/review lists、import acceptance、activation receipt、rollback/replay evidence。回傳摘要只引用這些 artifacts，不複製 raw document、SQL body、literal 或 credentials。
