# Call Audit 知識庫後續研究與實作規劃

- Engagement: `call-audit-kb-handoff-research`
- Status: `FROZEN_RESEARCH_ACCEPTED` (research-only; no J2–J6 or production-readiness claim)
- Scope: source-grounded continuation research / functional implementation planning；不是 production implementation 或 J2–J6 readiness claim。
- Product direction: **已確認**「共用搜尋，文件與報表證據分開呈現」。詳細 UX、API 與 rollout 節奏仍晚綁。

## 一、建議方向

後續不是把所有檔案塞入單一向量索引，而是建立一個共同的來源／出處底座，之上保留兩種不同的知識：

1. **文件知識**：回答法遵／電腦稽核文件問題，逐項回到原檔、版本、頁／段／表格；對版本不明、圖片未涵蓋、互相矛盾或證據不足時明確拒答或送人工。
2. **報表結構知識**：回答 CAIS 報表用途、使用 table/field/alias、SQL 實際出現的 join／條件與替代關係；不查業務資料列、不執行 SQL、不把 observed join 升格成 key/cardinality。
3. **共同搜尋結果**：同一問題可以各自取得文件證據與報表結構證據，但答案必須分欄呈現來源類型、版本、證據狀態與 coverage；兩種知識間的關聯只可標「人工維護」或「有依據的候選」，不能冒充來源事實。

這個切法延續已接受的 document-KB 設計原則（hierarchical navigation + SQLite/FTS baseline、citation/currentness/ACL/abstention），但不繼承其 operational PASS。舊 baseline 明定 query effectiveness `NOT_RUN`、routing `INELIGIBLE`、production `DEFERRED_NO_GO`；本次新增 XLSX、DOC、DOCM、TXT 與 CAIS SQL 結構，必須重做對應 evidence。

## 二、使用者可見的核心情境

| Query class | 使用者要得到什麼 | 系統必須顯示 | Fail-closed 行為 |
| --- | --- | --- | --- |
| 文件查詢 | 某查核主題的規範、步驟、適用範圍與目前版本 | 原 ZIP、member path、logical document/version、頁／段／表格 locator、currentness/coverage | 來源過期或衝突、圖片／表格未處理、無足夠段落時不補猜 |
| CAIS 報表用途 | 某報表的名稱、用途、條件描述及 Base/Data 是否齊備 | report snapshot、sheet/cell locator、說明檔規則 locator、program-section status | 不把相似名稱合併；空或短 cell 顯示狀態、不靜默排除 |
| CAIS SQL 結構 | 某報表引用哪些 table/field/alias、SQL 寫了哪些 join／filter | program section、dialect hint、parser/version/status、受控 source-digest reference/cell locator、OBSERVED/derived/inferred state | parse 失敗或 parser disagreement 進 review；不執行 SQL、不判 key/grain |
| Table/field 反查 | 某 table/field 被哪些報表引用、有哪些 alias／替代關係 | derived frequency、來源 report/program/cell、normalization rule/version | 未驗 normalization 不覆蓋原名；頻率與關係可重算 |
| 跨域查詢 | 某查核主題有哪些文件依據，以及可能相關的 CAIS 報表結構 | 文件證據與 CAIS 證據分開、cross-link type/owner/evidence | 沒有明確 link 時只提供兩組候選，不宣稱業務關聯 |
| 稽核追溯 | 某答案／結構為何出現、何時變更、目前是否有效 | source identity/digest reference、extract/parse/rule/model/human lineage、supersession、run ID | 缺 lineage 或 ACL/currentness 未通過時不發出 material claim；不向未授權使用者顯示私有 duplicate location 或受控 digest |

## 三、功能分區

### A. 共用來源與生命週期控制

- 原 ZIP identity、archive member identity、content hash、logical document、version/supersession 分開保存；member count 與 unique-content count 不混用。相同 content hash 可以避免重複抽取，但每個 member/library 的 provenance 與 ACL 必須保留；查詢不得因另一個 library 有相同 bytes 就擴張權限，也不得顯示無權 member 的位置。
- 每次 ingest 固定 source snapshot、extractor/normalizer/parser/rule version、coverage、failure、ACL scope，支援 idempotent replay 與新舊差異。
- 對 PDF/DOCX/DOCM/DOC/TXT/XLSX 分別記文字、表格、圖片、頁面／段落／cell 及 macro coverage；「抽到文字」不等於視覺版面已驗證。
- currentness 至少區分 `latest_received`、`independently_verified`、`superseded/withdrawn`、`conflict`、`unknown`。未有 authority mapping 時不以檔名日期猜現行版。
- ACL 必須在 evidence fetch/model input 前完成；未知 scope 直接 deny。

### B. 文件知識

- 保存 document/section/chunk hierarchy、標題／目錄／表格上下文、原始 anchor 與 immutable quote slice；圖片或掃描內容另記 handled state。
- Retrieval 先做 deterministic exact identifier/approved phrase、Unicode/character-aware lexical route與 hierarchical navigation；向量路由只作後續同 snapshot challenger，不預設必需。
- SQLite FTS5 官方文件指出 trigram tokenizer 的 MATCH pattern 少於 3 個 Unicode characters 不會產生結果，因此二字詞、短代碼、欄位名與專有詞要有 exact/character 2-gram 或受控 dictionary 路徑，不能只用 trigram MATCH。[SQLite FTS5](https://www.sqlite.org/fts5.html)
- 回答只能使用 ACL/current/coverage 通過的 evidence；quote 和位置由 deterministic source slice 產生，模型不自行製造 offset。
- 顯示來源矛盾、未涵蓋 asset、currentness basis 與 answerability；沒有足夠證據時回 `insufficient_evidence`，而非一般知識補答。

### C. CAIS 報表結構知識

- 報表 identity 與用途由 `Report_Code`、`Report_Name`、`Use_Desc`、`Criteria_Desc` 等來源欄位及說明規則共同形成；相似名稱不自行合併。
- `Base_Command` + `Data_Command` 視為一個 report program 的兩個 section；各自有 cell locator、hash、presence、dialect hint、parse status 與 coverage，再聚合 report-level status。
- `Criteria_Command` 與 `Criteria_Desc` 不混為一談。預設先把 `Criteria_Desc` 與其他已核准的描述型 metadata 做成可查 evidence；「主要時間篩選欄位」只有在獨立、已核准的描述型 metadata 明寫時才可呈現，否則維持 unknown/deferred。不得從尚未解析的 `Criteria_Command`、`Date_1` 類 placeholder 或欄名猜測。是否把 Criteria SQL 納入完整 parser scope，列為產品選擇。
- 對 O1–O7 的延續：report master、report-table usage、derived table frequency、field alias、observed join conditions、file/month/system replacement、cell-level evidence state。頻率與替代關係是可重算 derived/rule result，不是原始 source fact。
- dialect 必須 per cell 或 per program 指定/推定並保留依據；本次來源 metadata 大多標 Teradata，但 token presence 顯示 mixed-syntax 風險。SQLGlot 官方文件也提醒 parser 具 lenient behavior，parse success 不等於 SQL 有效；dialect 必須明示。[SQLGlot](https://sqlglot.com/)
- 結構抽取只產生 table/column/alias/join/filter/statement/parse-failure 等 bounded facts；literal/constants、完整 SQL 及敏感內容的保存／遮罩另需 policy。architecture artifact 不存 raw SQL。
- 原名、normalized name、rule version 與 evidence state 並存；observed join 永遠不直接轉成 key、cardinality 或 business grain。
- 超長、escape-heavy、過短、empty、mixed dialect、unsupported statement、parser disagreement 都進 review strata；沒有 source-grounded 理由就不排除。

第一輪 deterministic syntax probe 已完成並由 Workflow owner 凍結：[SQL 靜態解析可行性研究](../workflow/sql-feasibility.md)。它對帳全部 525 個 Base/Data work items，顯示 source-string preparation 與 dialect 假設會實質改變 parser 結果；但 AST 產生不證明 table/field/alias/join 抽取正確，也不證明 SQL 可執行。下一步已從「能否切出有界 work item」推進為 source-locator golden fixtures：驗證 source order、`SELECT *`、CTE/derived table、temp/output relation、alias scope、subquery、UNION、join span 與 dialect-specific syntax。

### D. 共同搜尋與證據呈現

- Query router 先判斷 document / CAIS / combined intent；文件與報表結構各用自己的候選與驗證規則，最後才組成共同搜尋結果。
- 每個 material claim 附 `knowledge_type + source/version + locator + evidence state + coverage/currentness`；跨知識關聯加 link type 與 owner。
- CAIS 正式結構預設維持 deterministic extraction + versioned rule inference；回答介面分出「來源直接寫明」、「程式確定性抽取」、「規則衍生」、「人工確認」。模型產生跨知識 link 只能作**新、可選、待驗的研究候選**，不能放進正式 CAIS 結構或顯示成 verified，也不改變 production 不依賴外部強模型的邊界。
- 提供 why-this-result、source version 切換、舊版比較、parse/extraction limitation、人工回報／修正入口。

### E. 品質、營運與更新

- Coverage dashboard：archive member、unique content、logical document/version、頁／段／asset/cell、parse success/failure/review counts 分開。
- Failure queues：格式抽取、OCR/asset、version conflict、ACL/currentness、SQL parse、citation/entailment、cross-link review 分流。
- Append-only lineage + replay：來源、extractor/parser/rule、taxonomy/index、prompt/schema/model/validator 任何一項變更都產生新 run，不改寫舊證據。
- Evaluation 分開量：source coverage、retrieval recall、answer usefulness、citation/entailment、unsupported claim/abstention、CAIS structure accuracy、parser coverage/disagreement、ACL/currentness、capacity/recovery。沒有核准 golden set 與 threshold 時只報研究結果，不報 GO。

## 四、功能—來源追溯

| Material feature | Source grounding | 分類 |
| --- | --- | --- |
| 只存 CAIS 結構、不存資料列值 | `CAIS交接包-2026-11-06.zip::交接文件.md` (`69ac8386…`) L14–19；`files/cais-kb-rules.md` (`71b9c8c5…`) L3–13 | retained product decision |
| Base+Data 組成 report program | `report_km.txt` (`142194...`) L1 | source fact |
| 名稱／用途合看三欄 | `report_km.txt` L2 | source fact |
| observed join 不等於 key/grain | `report_km.txt` L28、L38、L76–77；scope v0.4.4 L105–137 | retained boundary |
| O1–O7 結構輸出 | `report_km.txt` L23–35；交接 L16–19 | retained objective, schema still to freeze |
| version/provenance/state | scope v0.4.4 L162–203；prior accepted document-KB lineage contract | retained principle, current schema late-bound |
| 文件 citation/currentness/coverage/abstention | prior `dept-knowledge-wiki-gemma4-12b-v0.1` accepted design contract | approved design baseline, operational evidence not inherited |
| DOC/DOCM/TXT/XLSX support | current two corpus archives and CAIS workbook | newly observed source need |
| short-Chinese retrieval path | SQLite FTS5 trigram behavior + corpus/query hypothesis | research requirement |
| per-unit dialect and parse failure state | current workbook metadata/token profiling + parser official caveat | newly observed source need |
| shared search with separate evidence | 使用者 2026-11-06 明確選定「共用搜尋，文件與報表證據分開呈現」 | confirmed product direction；UX/API details deferred |

## 五、可執行研究與工程順序

| Phase | 工作包 | 主要輸出 | Exit evidence | 不在此 phase 宣稱 |
| --- | --- | --- | --- | --- |
| R0 Source contract | 固定 5 個 source identity；建立 member/content/logical-version/ACL/currentness 契約；決定 Criteria 初始範圍 | source registry contract、version/supersession rules、coverage vocabulary | 132 個 handoff members 與 192 個 prospective-KB units（190 corpus members + XLSX/TXT）分帳可定位，unknowns/duplicates/failures 可見 | production source currentness、ACL ready |
| R1 Extraction benchmark | 對 PDF/DOCX/DOCM/DOC/TXT/XLSX 做代表性文字／表格／圖片／anchor 測試；比較安全 parser/OCR/manual fallback | format capability matrix、fixtures、failure strata、manual review estimate | member與unique-content對帳；每格式至少有代表性驗證；無 silent omission | 整體視覺完整、OCR 100% |
| R2 Dual evidence prototypes | 文件知識建 section/chunk/citation prototype；報表結構知識對 525 Base/Data units 建 bounded parse/structure prototype | two isolated evidence stores/ledgers、parser disagreement/failure report、O1–O7 draft mapping | 每筆可回 source locator；raw SQL/value 不進研究 artifact；old snapshot claims not reused | semantic correctness、release schema |
| R3 Retrieval and shared result | 建 exact/short-term/hierarchical/FTS challenger；定 document/CAIS/combined query contract；cross-link 只用 curated/rule-inferred state，model candidate 只進 optional review queue | same-snapshot retrieval comparison、shared result contract、failure taxonomy | gold-source recall/abstention/citation 可評估；兩種知識的 provenance 不被合併 | 向量 DB 選型、model eligibility |
| R4 Golden evaluation | 由公司 owner 凍結 query classes、gold sources、expected facts、prohibited claims、review rubric、thresholds；跑 defect pilot 再 blind set | versioned golden manifest/results、slice analysis、corrective backlog | query usefulness與安全 gate 有獨立證據；threshold 在 results 前鎖定 | production GO by design team |
| R5 Integration/capacity/release plan | 綁 current call-audit UI/API、LLM Task API、ACL、hardware/model config、staffing、retention；做 capacity/recovery/security tests | version-pinned interface/capability/workflow/task/assurance bundles | exact config route/capacity/ACL/replay accepted；named owner records go/no-go | 由本研究團隊部署或營運 |

依賴順序：R0 是共同前提；R1 後可平行做文件與 CAIS 的 R2；兩邊都能產生 resolvable evidence 後才做 R3；R4 不能被 schema/parser PASS 取代；R5 才綁 production interfaces。

## 六、下一輪具體 backlog

1. **Source/lifecycle spike**：把兩個 ZIP 的 member、content hash、logical-doc/version、format、extraction/asset coverage 寫成可重跑 ledger；由 content owner 標 current/superseded/duplicate/unknown。
2. **Document extraction spike**：每種格式挑有代表性的正文、目錄、表格、圖片／掃描、legacy encoding 個案；比較 parser output 與人工視覺 sampling，建立可引用 anchor 規則。
3. **CAIS semantic extraction fixtures（syntax spike 已完成）**：以 frozen [Workflow syntax evidence](../workflow/sql-feasibility.md) 為起點，人工標註 version-pinned source-locator fixtures；量測 table/column/alias/join/parameter/source-span 的 exact match、漏抽與誤抽。Base failures、short sources、Data dialect disagreement 都保留 terminal/review state，不用 silent regex fallback 假裝成功。
4. **Evidence-state contract**：凍結 source fact / deterministic derived / rule inferred / human verified，以及 unknown/conflict/rejected；CAIS 正式抽取以 deterministic + rule inference 為預設。若研究 model candidate，只能放在可選、隔離、待人工驗證的 cross-link queue，不可自動升格。
5. **Retrieval bake-off**：以相同 snapshot 與 query set 比 exact/approved alias、short-character route、SQLite FTS/hierarchy；vector candidate 只有在 gap evidence 支持時加入，先不選定資料庫。
6. **Golden-set workshop**：蒐集文件、CAIS、反查、跨域、無答案、版本衝突、圖片依賴、parse failure、ACL denied 等 query classes；由業務 owner 定 expected facts/prohibited claims 與 reviewer。
7. **Integration discovery**：只讀盤點 current call-audit user workflow、API/handoff、身份與 ACL source；未知介面留 adapter gap，不從舊交接猜 schema。

## 七、來源 coverage

完整證據在 [來源清冊](source-review/corpus-inventory.md)、[抽取覆蓋](source-review/extraction-coverage.md) 與 [來源角色](source-review/source-role-findings.md)。重點如下：

- 190 個實體 member 全數對帳：法遵 82（PDF 78、XLSX 3、DOCX 1）；電腦稽核 108（PDF 50、DOC 27、DOCX 15、DOCM 1、TXT 9、XLSX 6）。178 個 distinct byte hashes、12 組 exact duplicate pairs；byte uniqueness 不代表 semantic uniqueness。
- PDF 128/128 可抽文字，共 5,149 個 physical pages（含 duplicate members）與 4,398,898 字元；0 file failure、0 whole-file empty。62 個 physical pages（32 個 unique-byte pages）少於 20 字元，集中在 3 個 member，已有原 ZIP/member/full-hash/page locator。獨立 bounded render spot-check 檢視 3 個代表頁：CIS Controls PDF p11 是只有單一標題的章節分隔頁；安全基準 PDF p4 是章節分隔頁，p30 除頁碼外空白，未見這三頁的 OCR failure 證據；相同 hash 的 duplicate 不另渲染。這只證明「低字數是 review signal，不是自動 OCR-required verdict」，不得外推到其餘 29 個 unique sparse pages 或整個 corpus。
- 17 個 OOXML Word 靜態可讀，共 494,367 字元、428 tables、7,787 cells、140 media。DOCM 被 python-docx 因 content type 拒絕，但 static XML/textutil 可復原文字；VBA 僅確認存在、未執行。
- 27/27 legacy DOC 由 textutil 抽得 725,088 字元，9/9 TXT 以 UTF-8 抽得 560,761 字元；都非空。這不證明 DOC 的表格、頁碼、文字框或閱讀順序正確。
- 9/9 XLSX 結構可讀：34 sheets、3,192 nonempty cells、508 formula strings、1 embedded image。公式未執行、版面未渲染。
- 代表性正文／目錄檢視證實 corpus 混合內規／程序、外部法規／框架、主管機關重點與歷史缺失、稽核手冊／計畫／草稿案例、調閱清單、表單／風險評估、控制清單／curation map、替代 PDF/DOCX/TXT/JSON-like representations。這些角色必須分開，不能全部作同等權威的 answer evidence。

因此本輪可以說「所有 member 已有格式與 extraction accounting、代表性內容角色已核對，並對 3 個 low-text pages 做 bounded visual spot-check」；不能說「每一頁視覺完整閱讀」或「所有表格／圖片／公式語意已驗證」。

## 八、真正需要確認的產品選擇

這些都不阻擋當前研究；若沒有回覆，採安全預設繼續。

1. **Criteria_Command 初始範圍**：建議預設先索引 `Criteria_Desc` 與其他已核准的描述型 metadata；主要時間篩選資訊只有獨立 metadata 明寫時才顯示，否則 unknown。`Criteria_Command` 保留 source locator/coverage，待 Base/Data parser 證據與 containment policy 成熟後再納入完整結構抽取；不從 placeholder 猜測。若一開始就解析，coverage、literal containment 與測試量都會增加。
2. **Retrieval infrastructure**：建議預設 SQLite-first（exact/short-character/FTS/hierarchy），向量 DB 僅在同 snapshot golden comparison 證明有 material gain 時採用。這是研究預設，不是已選定 solution。

不需要重問：是否可讀五個檔案、是否有個資疑慮、P13 舊行政題目、舊團隊聯絡方式；使用者已授權本次分析，後三類也不是本輪產品決策。

## 九、已知缺口與 readiness 邊界

- 來源版本／撤回 authority、ACL、refresh/retention、curator/reviewer staffing 未提供。
- current call-audit application/API、LLM Task API、真實 model configuration、hardware/capacity 都未知；不發明 endpoint/schema/benchmark。
- 文件 extraction accounting 與 duplicate mapping 已凍結；除上述 3-page spot-check 外，其餘低文字／影像頁、legacy DOC 版面、Word table/media 與 XLSX rendering/公式語意仍未視覺驗證。CAIS syntax parse matrix 已凍結，但 semantic structure accuracy 尚未測。
- golden set、rubric、numeric thresholds、business decision owner 未凍結；query effectiveness 是 `NOT_RUN`。
- 本研究完成的標準是：source coverage/accounting 清楚、authority/snapshot 不混淆、使用情境與功能可追溯、工程分期可執行、缺口和預設可見。它不等於 implementation ready 或 production GO。

Research-only independent acceptance: [research-acceptance.md](../assurance/research-acceptance.md) — `PASS`; operational status remains `NOT_RUN / INELIGIBLE / DEFERRED_NO_GO`.
