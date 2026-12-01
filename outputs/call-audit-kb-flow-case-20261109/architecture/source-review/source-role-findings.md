# 來源角色與功能發現

## 研究結論

這 190 個 member 不是單一同質「文件庫」。來源至少分成七種角色：規範／程序、外部法規／框架、主管機關重點、歷史缺失、稽核方法與計畫、表單／調閱範本、控制清單／主題地圖。若全部用同一種切片、排序與回答語氣，容易把範例、草稿、待上傳檔或表單誤當現行規範。

來源內容已由標題、目錄／結構及代表性正文抽取核對；以下只記抽象類別與定位，不複製規則或資料值。完整 member/hash 對照在 [來源語料清冊](corpus-inventory.md)，格式覆蓋在 [抽取覆蓋與限制](extraction-coverage.md)。

## 代表性內容類別與定位

| 類別 | 代表來源定位 | 已觀察用途 | 建議來源角色 |
| --- | --- | --- | --- |
| 法遵內部作業規範 | `知識庫-法遵.zip::知識庫/0630 AML上傳/個金/0101開戶_115.07.06 (1).pdf`, SHA16 `c3c60f3c815e247e`, p1-p174 | 長篇作業規範，具有同題名不同日期版本 | `normative_internal`，必須有 effective/superseded 狀態 |
| 法遵外部法規 | `知識庫-法遵.zip::知識庫/洗錢防制法-全國法規資料庫.pdf`, SHA16 `ed02da95152ffc37`, p1-p13 | 外部法律來源 | `normative_external`；客觀最新性仍需權威來源核對 |
| 法遵檢查缺失 | `知識庫-法遵.zip::知識庫/檢查局113年度上半年防制洗錢及打擊資恐主要查核缺失.pdf`, SHA16 `418cdcf197f744d7`, p1-p12 | 歷史檢查觀察，可支援風險與查核題設計 | `finding_reference`；不得當一般性義務本身 |
| 法遵表單／問卷 | `知識庫-法遵.zip::知識庫/0630 AML上傳/個金/E-546進階審查(EDD)問卷表(個人).xlsx`, SHA16 `0837bd57a50bebfe`, sheet `自然人(Individual)` A1:I36 | 結構化問卷，合併儲存格多 | `form_template`；保留 row/column/merge 結構，不當成敘事文件 |
| 外部控制框架 | `知識庫-電腦稽核.zip::知識庫/ISACA白皮書/SWIFT/SWIFT Customer Security Controls Framework_2026.pdf`, SHA16 `020a851d14f2b19d`, p1-p136 | 國際控制框架／評估參考 | `external_framework`；與內規分開顯示權威層級 |
| IT 內部程序 | `知識庫-電腦稽核.zip::知識庫/內部規範/ISGPR0006-資訊系統發展管理程序 Information System Development Management Procedure.docx`, SHA16 `41cb637653ebafcc`, OOXML paragraphs 1-1018、tables 1-6 | 中英混合、表格化內部程序 | `normative_internal`；需要 paragraph/table anchor |
| IT 外部規範 | `知識庫-電腦稽核.zip::知識庫/外部法規/金融機構辦理電子銀行業務安全控管作業基準_1140318.pdf`, SHA16 `a9440c03bd087538`, p1-p32 | 外部作業基準；另有完全相同 PDF 副本與高相似 TXT 表示 | `normative_external`＋representation lineage |
| 歷史檢查意見 | `知識庫-電腦稽核.zip::知識庫/常見檢查意見/主管機關公開/109年上半年本國銀行主要檢查缺失.pdf`, SHA16 `439e9b101ed47aef`, p1-p20 | 年期序列的公開缺失 | `finding_reference`；適合趨勢／案例查詢，不等於當期規範 |
| 查核計畫範例 | `知識庫-電腦稽核.zip::知識庫/查核計畫/2025_個金資訊一部_一般查核計畫_0520D 2025-05-21-2025-06-10.docx`, SHA16 `f767f1862779f697`, OOXML paragraphs 1-508、tables 1-6 | 查核範圍、程序與時程範例 | `audit_plan_example`；不得自動套為新案計畫 |
| 去識別草稿報告 | `知識庫-電腦稽核.zip::知識庫/查核報告/2025XXXX_內部稽核報告_2025-XXXX_附錄II_檢查意見明細(草稿) (去識別化)12_22 D2_J2.docx`, SHA16 `4e76079e55550719`, OOXML tables 1-7（paragraphs 1-712） | 表格型草稿案例 | `draft_finding_example`；預設不得提升為正式結論 |
| 調閱資料範本 | `知識庫-電腦稽核.zip::知識庫/調閱資料清單/2025_個金資訊一部_一般_調閱資料.xlsx`, SHA16 `e38ad27772db1884`, sheet `調閱資料` A1:F31 | 查核資料需求範本 | `evidence_request_template`；與知識證據分開 |
| 供應商風險表 | `知識庫-電腦稽核.zip::知識庫/防火牆 & 供應鏈風險/供應鏈/內規/ISGFR0352-資通供應商服務資訊安全評估表 Information Communication Supplier Service Information Security Assessment Form.xlsx`, SHA16 `4a9a3ab5ea8d5985`, sheets `風險評估` A1:N105、`各單位檢核表` A1:M129 | 多 sheet、508 個公式中的主要來源，另含定義／矩陣 | `scoring_form_template`；公式不可在入庫時執行或視為事實 |
| 切片控制清單 | `知識庫-電腦稽核.zip::知識庫/IT查核相關_切片需要清單.xlsx`, SHA16 `2c89deb876be9d23`, sheets `SWIFT` A1:A4、`外規` A1:A20、`內規清單` A1:A111 | 來源選擇／切片需求清單 | `ingest_control_manifest`；不可作使用者答案證據 |
| 主題整理工作簿 | `知識庫-電腦稽核.zip::知識庫/防火牆 & 供應鏈風險/防火牆 & 供應鏈風險(資料整理).xlsx`, SHA16 `e669f4d25b9b60c2`, 六個 sheets（例如 `防火牆(查核題目及查核報告等)` A1:E8） | 主題與來源的人工整理 | `curation_map`；可供導航，但每一主張仍回原來源 |

## 來源組成差異

- 法遵庫以 PDF 為主（78/82），同時混有內規、外規、檢查缺失與三份問卷表。核心難題是版本／生效狀態與表單結構，不是純文字抽取。
- 電腦稽核庫格式更異質，包含 50 PDF、27 legacy DOC、15 DOCX、1 DOCM、9 TXT、6 XLSX。它還混合規範、框架、查核方法、計畫、草稿報告、調閱表及人工整理清單。
- 12 組 member 是完全相同內容副本，但另有 PDF/DOCX/TXT/JSON-like TXT 的高相似替代表示，以及同題名不同雜湊版本。位元去重、representation linkage 與版本裁定是三件不同的事。
- 主管機關缺失與內部草稿能協助產生查核假設或題目，但不能直接取代規範依據；控制清單／整理工作簿可作 ingest/導航證據，不能作答案證據。

## 對知識庫功能的直接影響

1. 每個來源 occurrence 與 canonical content 分開：同內容可出現在多個資料夾，查詢需保留所有出處但避免重複計分。
2. 強制 `source_role` 與 `authority_class`：至少區分內規、外規、框架、歷史缺失、草稿案例、計畫、範本、控制清單。
3. 建立版本生命週期：`candidate/effective/superseded/pending/unknown` 必須由 owner 或權威事件決定；檔名日期只作觀察值。
4. 對 PDF、Word、XLSX 使用不同 anchor：PDF page、OOXML paragraph/table、worksheet/range；使用者引用仍須回原檔可驗位置。
5. 表單／工作簿保留 merged cell、公式字串、sheet 與 row/column 結構；公式輸出不是已驗證知識。
6. 把稽核鏈建成可追溯關係：規範／框架 → 查核目標 → 計畫／程序 → 調閱需求 → 歷史缺失／草稿案例。每一跳須保留來源角色，不能由模型憑相似度直接升格。
7. 對影像密集、低文字頁與 legacy DOC 設定可見 coverage 狀態；抽取不完整時不得回覆成完整證據。
8. 控制清單與 curation map 只影響入庫／導航，不得進入最終 evidence set；草稿與範例需在回答中明示狀態。

## 仍需 owner 決定

- 誰負責裁定同題名版本的現行／失效／待發布狀態，以及該狀態多久重驗一次。
- 去識別草稿報告、查核計畫與調閱清單是否可出現在一般使用者搜尋，或僅供查核設計工作區使用。
- PDF 的 TXT/DOCX 替代表示可否作 canonical retrieval text；若可，必須保存生成／比對 lineage 並以原 PDF 作引用來源。
- DOCM 是否只擷取可見表單文字並排除 VBA；本次研究建議如此，未取得產品 owner 的正式決定。

## 最強反例與限制

- `128/128 PDF 有文字` 不代表每頁完整；三個實體 member 共 62 個低文字頁尚未視覺檢查。
- legacy DOC 的成功純文字轉換不保證表格、頁碼、文字框與欄位順序正確。
- 178 個 SHA-256 不同內容只是位元層計數，PDF/TXT 等可在語意上近似或等價。
- 本分析沒有權威版本清單、ACL、使用者角色、查詢 golden set 或目前 call-audit 應用介面，因此不能形成 production readiness 或效果判定。
