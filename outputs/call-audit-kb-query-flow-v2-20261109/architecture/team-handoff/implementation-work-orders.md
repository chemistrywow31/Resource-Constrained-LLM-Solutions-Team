# Call Audit 知識庫實作工作單

- 狀態：`PRODUCER_FROZEN_TEAM_HANDOFF_2026-11-06`
- 規則：依序過 gate；owner 是角色，不假設人名。任何真實介面以 WO-00 發現結果為準。

| ID | 工作／依賴 | 主責角色 | 具體輸出 | Done criteria / 核准 |
| --- | --- | --- | --- | --- |
| WO-00 | **現況發現與映射**；依賴本交接包 | Call Audit Tech Lead；App/Data、Security/ACL、LLM Platform、Operations owner 協作 | `current-state-map`：使用者流程、資料流、schema、ACL、搜尋、LLM Task API、部署／rollback；`proposed-mapping`；有 owner/impact/next evidence 的 `gap-register` | 每個 required interface 有實證 locator 或明標 UNKNOWN；零 invented endpoint/CLI/migration/table；技術與資安 owner 接受 mapping，否則不開 WO-02 |
| WO-01 | **來源收件與登記**；依賴四個 originals、reference ZIP、兩份 manifests | Data Steward / Import Operator；Content owner 見證 | package receipt、五檔 hash 結果、190-member reconciliation、角色／可索引旗標、拒收／quarantine 清單 | 四個 knowledge sources 與 reference-only ZIP 分區；hash/count 對帳；reference ZIP `indexable=false`；新 snapshot 差異可見而非硬套 baseline |
| WO-02 | **隔離 import staging**；依賴 WO-00 mapping、WO-01 receipt、first-import runbook | Data/Platform Engineer | idempotent run、source/member/item receipts、checkpoint、retry/reject/quarantine state、staging-to-active promotion contract | 重跑不重複接受；receipt/extracted/validated/searchable/active 分開；失敗有 terminal state；active 保持不變；Operations 接受 recovery/rollback 設計 |
| WO-03 | **文件 ingestion 與 anchors**；依賴 WO-02 | Document Engineer；Content Curator | PDF page、OOXML paragraph/table、DOC derived-line、TXT line、XLSX sheet/range anchors；asset/visual/currentness/authority states；occurrence-to-content mapping | 190 members 全數有 accepted/rejected/quarantined 狀態；178-byte baseline 可對帳但 ACL/occurrence 不合併；quote 可回原 member locator；未驗圖片／版面不可作完整證據；Content owner 核 source role/currentness |
| WO-04 | **CAIS deterministic 結構 ingestion**；依賴 WO-02、Workflow syntax evidence | CAIS/Data Engineer；CAIS Content owner | report metadata、Base/Data section、table/field/alias、observed join/filter、rule provenance、parse/review state；semantic fixture report | current snapshot 269 reports/525 units 全對帳或解釋差異；serving structural KB 不存資料列／raw SQL，原件只留受限 source/evidence 區供稽核；short/error/mixed dialect 不靜默成功；不繼承舊排除列；Criteria 未核範圍維持 unknown；Content owner 接受 fixtures |
| WO-05 | **共用搜尋與分證據 UI**；依賴 WO-03/04 validated staging、WO-00 interface mapping | App/Search Engineer；UX/Product owner | document/CAIS/combined routing；ACL-first fetch；文件證據區、報表結構區、source/version/coverage/evidence-state 顯示；abstain/review path | 同一 query 可分開呈現兩類證據；跨類 link 有 curated/rule-inferred 狀態；無權 duplicate 不洩漏；無證據不補猜；Product/Security 通過 demo |
| WO-06 | **查詢與結構評測**；依賴 WO-05、已凍結 golden contract | QA/Assurance；Business reviewer 獨立評分 | versioned golden manifest、文件／CAIS／跨域／無答案／版本衝突／ACL slices；retrieval、citation、usefulness、abstention、structure exact-match 結果 | threshold 在結果前核准；source snapshot、code/config/model/validator/reviewer 全 pin；任何 mandatory FAIL 維持 NO_GO；獨立 reviewer 簽核，不以 parse/schema PASS 代替 utility |
| WO-07 | **啟用、監控與 rollback**；依賴 WO-06 PASS、ACL/capacity/recovery evidence | Product decision owner；Security、Operations、Content owners | release manifest、staging→active approval、current-version pointer、monitor/alert、rollback rehearsal、retention/deletion record | 四方具名核准；rollback 實演且不改寫舊 evidence；active snapshot 可定位；失敗可退回上一 accepted version；GO/NO-GO 由公司 owner 決定 |

## 每張工作單的回傳格式

1. `STATUS`: DONE / DONE_WITH_CONCERNS / BLOCKED。
2. `INPUT IDENTITIES`: package/source/config hashes 與版本。
3. `OUTPUTS`: 可攜相對路徑，不貼 raw source body。
4. `EVIDENCE`: done criterion → evidence locator → evaluator。
5. `GAPS/RISKS`: owner、影響、安全 placeholder、解除條件。
6. `NEXT GATE`: 可否開下一單；不可用「大致完成」取代明確狀態。

## Approval separation

- 技術 owner 接受 mapping／可重跑性；Content owner 接受 source role/currentness 與 CAIS fixtures。
- Security owner 接受 ACL、資料分區與 leakage probes；Business reviewer 接受 query usefulness。
- Operations owner 接受 recovery/rollback；Product decision owner 才能 activation。實作者不能成為唯一驗收者。
