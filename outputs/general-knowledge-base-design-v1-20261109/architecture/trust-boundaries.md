# 通用知識庫信任邊界

## 文件狀態

- 凍結版本：`GKB-TRUST-v1`
- 狀態：`FROZEN — J1 PASS`；獨立唯讀 intake check：`assurance/intake-review.md`；受閱報告 SHA-256 `79ac11f7ceee4f1fa3f430b8cb53313f1ac05406cd9ae187e41818f932558e97`，append-only closeout 後 SHA-256 `2728b3a1df89047db7ffeee2143df88660cf4f8e9a4acdf2fc0259b877fad9cd`。
- 適用 profiles：`GKB-DOC-PUBLIC-v1`、`GKB-DOC-PRIVATE-v1`、選配 `GKB-STRUCTURED-EXT-v1`；`GKB-REF-PYSQLITE-TASKAPI-v1` 僅是本專案 provider profile。

## 輸入分類

| 類別 | 本 engagement 可處理方式 | 例子 |
| --- | --- | --- |
| External-safe | 可用於設計，仍應最小化引用 | 公開抽象原則、合成中性 fixture、明確核准的能力摘要 |
| Internal-only | 只能在採用者控制的內部區域編譯／執行 | 私有來源內容、實際規則、身分與存取設定、內部 schema、憑證、production telemetry |
| Unknown | 停止內容處理；先由 company owner 分類 | 分類不明的檔案、介面、log、prompt 或輸出 |

所有通用文件與測試 fixture 僅可包含 external-safe 資訊。若出現疑似 private／unknown 內容，不得引用、摘要、轉換、持久化或送入外部模型；只回報資料類別、受影響任務與需要的 owner 動作。

## 三個信任區

| Zone | Permitted inputs | Permitted outputs | Prohibited content／action | Handoff owner |
| --- | --- | --- | --- | --- |
| 外部設計區 | 抽象需求、公開或明確核准資料、合成中性 fixture、核准能力摘要 | 通用功能契約、profile／task-family ID、介面需求、驗證規格、風險與 deferred register | 私有來源／規則、真實使用者內容、內部 prompt、schema、log、憑證、production 操作 | Solution Architect；獨立 reviewer 唯讀驗收 |
| 內部編譯區 | 核准的通用契約，以及採用者私有來源、規則、targets、schema、存取政策與實際介面 | 版本固定的 catalog／索引設定、adapter mapping、task contracts、validator／policy bundle、route eligibility | 未核准匯出、把未知介面寫成既成 API、把私有設定回填到通用文件 | `UNKNOWN`；採用者須指定 compilation、governance 與 approval owners |
| 內部 production 區 | 已核准且 bounded 的來源／evidence packet、版本固定 contracts、授權與 route decisions | typed evidence、查詢結果、citations、events、checkpoints、failure／human-gate outcomes | 未授權內容、unbounded corpus prompt、直接模型伺服器控制、未核准動作執行、把 telemetry 自動送回外部區 | `UNKNOWN`；採用者須指定 runtime、data、security 與 functional-review owners |

## 邊界交接規則

### 外部設計區 → 內部編譯區

- 允許：版本化通用契約、deferred requirements、合成 fixture 與驗證條件。
- 必須檢查：文件版本、內容雜湊、適用 profile、已知限制與 acceptance scope。
- 禁止：藉「範例」夾帶採用者私有內容或把 placeholder 當作實際介面。

### 內部編譯區 → 內部 production 區

- 只允許已核准、version-pinned、可驗證的 catalog／index bundle、存取政策、task contract、validator、adapter mapping 與 eligible route。
- 交接至少帶 artifact ID／version、來源分類、核准事件、適用 snapshot、hash、owner、到期／撤回規則與驗證結果。
- 缺少必要版本、hash、授權、schema 或 eligibility 時 fail closed；不得用預設值補齊語意。

### 內部 production 區 → 查詢者／證據檢視

- 回傳前重檢當下身分、授權、來源撤回／到期與 snapshot 狀態。
- Citations 指向固定 evidence view 與來源錨點；檢視只呈現獲准片段及必要支援脈絡。
- 檢索內容永遠是 evidence／data；即使內容包含命令式文字，也不得成為 runtime、system、tool 或 policy instructions。
- Deep link 不得含私有問題、原始結構化查詢、憑證、bearer token 或可逆的敏感 payload。
- 已撤回或失去權限的內容須安全拒絕；既有引用不得觸發隱性重搜。重搜必須建立新 run 與新 trace。

### 內部區 → 外部設計區

- 預設禁止 production 資料、輸出、prompt、log 或內部規則回流。
- 只有經採用者明確核准、去識別且不含可逆內容的能力摘要或缺口分類，才可作新版本設計輸入；仍須給新的 external-safe evidence ID。

## Public 與 private profiles

### `GKB-DOC-PUBLIC-v1`

- 「public」是採用者明示且版本化的發布／使用政策，不是由來源 URL 或可被搜尋推定。
- 仍需 provenance、版權／保留政策、currentness、撤回與固定 snapshot；公開資料不等於可無限制重製。
- 可採公開查詢政策，但 owner／automation policy、發布責任與 abuse controls 必須明示。

### `GKB-DOC-PRIVATE-v1`

- 原始來源、索引 metadata、evidence packet、查詢與輸出均留在採用者控制區。
- Authorization 在檢索前、union／dedup 後的交付前及 evidence view 開啟時重檢；去重不得把高權限表示洩漏給低權限使用者。
- 私有與公開內容可在同一內部 snapshot 中引用，但每項 evidence 都保留自己的 access label；輸出採最小可見集合。

## Import curation 與 query clarification 邊界

- **Import／maintenance**：處理來源身分、版本、分類、多重成員資格、定義／例外、存取與發布語意。風險政策決定自動化、抽樣、人工覆核或訪談；高風險未決項不發布。
- **Query**：只處理當次問題的 scope、time、audience、intent 或 desired form；不得要求查詢者臨時定義長期分類、權威性、存取或版本政策。
- Query 發現語料缺口時，輸出 `insufficient_evidence`／明示限制，另建立 maintenance item；不得在同一次 run 內憑模型記憶填補。

## Provider boundary

- 本專案 production design boundary 是 Python + SQLite + LLM Task API；實際 API、資料表、adapter 與錯誤語意尚未綁定。
- 模型伺服器是 Task API 後方實作細節；本設計不直接呼叫、調整或管理其程序、context、batch 或 decoding。
- 其他技術只有在能提供相同版本、授權、bounded packet、驗證、lineage、checkpoint、fallback 與人工作業邊界時，才具概念可移植性；不因此自動取得 readiness。

## Boundary checklist（供獨立 intake check）

- [ ] 三區的允許輸入、輸出、禁項與 owner／`UNKNOWN` 均明示。
- [ ] Public 與 private 文件 profiles 都有完整且互不矛盾的安全路徑。
- [ ] Structured extension 沒有取得預設執行權限。
- [ ] 每次跨區都要求最小化、分類、approval、version／hash 與必要時的 redaction／access recheck。
- [ ] Unknown interface 保持 deferred，沒有 endpoint、payload、table 或 credential 發明。
- [ ] 外部強模型與直接模型伺服器控制均不是 production 必要路徑。
- [ ] 未決知識治理回到 import／maintenance，而 query clarification 僅處理請求特有歧義。
