# 抽取覆蓋與限制

完整 190 個 member 的 ZIP path、格式、bytes、SHA16、重複群組與來源角色見 [來源語料清冊](corpus-inventory.md)。本檔只保留格式層對帳、例外與代表性定位，避免重複逐檔清冊。

## 驗證方法

- 所有操作均為 read-only；未執行 SQL、Word 巨集、VBA、Excel 公式或來源內程式。
- PDF：`pdfinfo` 對頁數、`pdftotext -enc UTF-8` 對逐頁文字、pypdf `/Resources` 對直接 `/Image` 參照。直接影像參照不是版面或 OCR 正確性證明。
- DOCX/DOCM：直接讀取 OOXML `word/document.xml`；DOCX 另以 python-docx 對照。DOCM 因 macro-enabled content type 被 python-docx 拒絕，改由靜態 OOXML 與 `textutil` 成功復原；VBA 只確認封裝存在，未執行。
- DOC：macOS `textutil -convert txt -stdout`。行號是抽取表示的定位，不是原 Word 頁碼。
- XLSX：openpyxl 僅讀結構、儲存格存在性、公式字串與 worksheet 維度；未計算公式或渲染。
- TXT：UTF-8/UTF-8-SIG 解碼與行數對帳。

## 格式層總量

| 格式 | 實體檔 | 覆蓋結果 | 失敗／空檔 | 已知限制 |
| --- | ---: | --- | --- | --- |
| PDF | 128 | 5,149 實體頁、4,398,898 抽取字元；128/128 檔有文字 | 0 檔失敗、0 檔整體為空；62 實體頁少於 20 字元 | 頁數包含完全相同 member 的重複頁；未做全頁視覺驗證 |
| PDF image refs | 78 檔 | 1,439 頁含 4,706 個直接 `/Image` 參照 | resource scan 0 error | 直接參照不含所有 Form XObject 內嵌影像，也不證明 OCR／視覺完整 |
| DOCX | 16 | 16/16 OOXML 與 python-docx 可讀 | 0 | 未渲染；不保證文字框、欄位、表格版面或閱讀順序 |
| DOCM | 1 | 靜態 XML 與 textutil 可讀；1,531 段、10 表／1,350 cells、73 media | python-docx 拒絕 1 檔但已 recovery | VBA 封裝存在但未執行；未渲染 |
| OOXML Word 合計 | 17 | 494,367 字元、428 tables、7,787 cells、140 media | 0 個 XML 結構失敗 | 未發現 comment 或 tracked-change part；不等於視覺完整 |
| DOC | 27 | 27/27 textutil 成功，725,088 字元 | 0 | 無可靠原段落、頁碼、表格與文字框定位 |
| XLSX | 9 | 34 sheets、3,192 非空 cells、508 公式字串、1 圖片 | 0 | 未計算公式；openpyxl 警告一項 data-validation extension 不支援 |
| TXT | 9 | 9/9 UTF-8、560,761 字元、7,922 行 | 0 | 純文字不保留版面與生成 lineage |

## PDF 低文字頁例外

`少於 20 字元` 是 page-sparse 訊號，不代表整檔為空。

| ZIP::member | SHA-256 | 低文字頁（1-based；括號為字元數） |
| --- | --- | --- |
| `知識庫-電腦稽核.zip::知識庫/ISACA白皮書/CIS Critical Security Controls Version 8.pdf` | `9406769682fa6e8ba19c7b7828778268970089d7b21e046c69e42aa201107b13` | p11 (8), p71 (8) |
| `知識庫-電腦稽核.zip::知識庫/外部法規/金融機構資訊系統安全基準1001205.pdf` | `e016a2376a2539df080b9cfa071b421dbf24033d7dff2a725b09d7ae3d58a5ef` | p4 (10), p12 (3), p30 (6), p32 (6), p85 (17), p101 (0), p103 (0), p121 (0), p122 (15), p123 (3), p142 (6), p148 (6), p157 (6), p173 (6), p179 (6), p180 (6), p182 (6), p194 (6), p195 (6), p197 (6), p251 (7), p268 (7), p276 (7), p282 (7), p310 (19), p311 (7), p508 (19), p509 (7), p608 (7), p609 (7) |
| `知識庫-電腦稽核.zip::知識庫/防火牆 & 供應鏈風險/防火牆/外規/金融機構資訊系統安全基準1001205.pdf` | `e016a2376a2539df080b9cfa071b421dbf24033d7dff2a725b09d7ae3d58a5ef` | 同上；完全相同副本 |

物理計數 62 頁＝CIS 2 頁＋安全基準 30 頁×2 個 member；唯一位元內容下為 32 頁。這不能推論語意唯一性。

### 根節點提供的 bounded visual spot-check

- CIS p11：觀察為 chapter-divider。
- 安全基準 p4：觀察為 chapter-divider。
- 安全基準 p30：觀察為除頁碼外空白。
- 第二份安全基準 member 與第一份 SHA-256 完全相同，未重複 render。

以上只涵蓋三頁；尚未檢視的低文字頁為 CIS p71 加安全基準其餘 28 頁，共 29 個唯一內容頁。這三頁觀察不外推到尚未檢視頁，也不外推到 5,149 個實體頁整體或 OCR／版面完整性。

## 代表性 Word 定位

`OOXML paragraphs/tables` 是 `word/document.xml` 的結構序位；legacy DOC 的 `text lines` 是 textutil 衍生定位。

| 類型 | ZIP::member | SHA16 | 代表定位 | 狀態 |
| --- | --- | --- | --- | --- |
| 法遵 DOCX | `知識庫-法遵.zip::知識庫/115年度金融檢查重點.docx` | `40d01449a393ed07` | paragraphs 1-59 | OOXML/python-docx 可讀 |
| 大型框架 DOCX | `知識庫-電腦稽核.zip::知識庫/ISACA白皮書/CIS多版本/CIS Critical Security Controls Version 8.docx` | `2779138ca0ee9b63` | paragraphs 1-6141；tables 1-344 | 39 media；未渲染 |
| 內部程序 DOCX | `知識庫-電腦稽核.zip::知識庫/內部規範/ISGPR0006-資訊系統發展管理程序 Information System Development Management Procedure.docx` | `41cb637653ebafcc` | paragraphs 1-1018；tables 1-6 | OOXML/python-docx 可讀 |
| 草稿案例 DOCX | `知識庫-電腦稽核.zip::知識庫/查核報告/2025XXXX_內部稽核報告_2025-XXXX_附錄II_檢查意見明細(草稿) (去識別化)12_22 D2_J2.docx` | `4e76079e55550719` | paragraphs 1-712；tables 1-7 | 來源角色仍是草稿案例 |
| 查核計畫 DOCX | `知識庫-電腦稽核.zip::知識庫/查核計畫/2025_個金資訊一部_一般查核計畫_0520D 2025-05-21-2025-06-10.docx` | `f767f1862779f697` | paragraphs 1-508；tables 1-6 | 來源角色仍是計畫範例 |
| Macro-enabled form | `知識庫-電腦稽核.zip::知識庫/防火牆 & 供應鏈風險/供應鏈/內規/ISGFR0317-委外及受託廠商存取風險評估表 Outsourcing and Vendor Access Risk Assessment Form.docm` | `667b52cc01ab238b` | paragraphs 1-1531；tables 1-10 | python-docx reject；static XML/textutil recovered；VBA 未執行 |
| Legacy DOC 內規 | `知識庫-電腦稽核.zip::知識庫/內部規範/ISGDP0008-資訊系統開發安全設計準則 Information System Design Development Security Standard.doc` | `7af8b043254431b3` | text lines 1-600 | textutil 成功；有完全相同副本 |
| Legacy DOC 稽核手冊 | `知識庫-電腦稽核.zip::知識庫/稽核手冊/BA2049_內部稽核查核抽樣程序書_1.6版.doc` | `347948a071b4a098` | text lines 1-174 | textutil 成功；版面未驗 |
| Legacy DOC 防火牆規範 | `知識庫-電腦稽核.zip::知識庫/防火牆 & 供應鏈風險/防火牆/內規/ISGWI0014-防火牆管理規範 Firewall Management Instructions (1).doc` | `265cf59bcdc35ea0` | text lines 1-1257 | textutil 成功；版面未驗 |

## 代表性 XLSX 定位

range 是 worksheet 儲存範圍，不代表每格皆有值；公式只讀取字串。

| 來源角色 | ZIP::member | SHA16 | 代表 sheet/range | 結構觀察 |
| --- | --- | --- | --- | --- |
| 法遵問卷 | `知識庫-法遵.zip::知識庫/0630 AML上傳/個金/E-546進階審查(EDD)問卷表(個人).xlsx` | `0837bd57a50bebfe` | `自然人(Individual)` A1:I36 | 60 非空 cells，無公式 |
| Intake 控制清單 | `知識庫-電腦稽核.zip::知識庫/IT查核相關_切片需要清單.xlsx` | `2c89deb876be9d23` | `SWIFT` A1:A4；`外規` A1:A20；`內規清單` A1:A111 | 僅供來源選擇／導航 |
| 調閱範本 | `知識庫-電腦稽核.zip::知識庫/調閱資料清單/2025_個金資訊一部_一般_調閱資料.xlsx` | `e38ad27772db1884` | `調閱資料` A1:F31 | 66 非空 cells，無公式 |
| 供應商評估表 | `知識庫-電腦稽核.zip::知識庫/防火牆 & 供應鏈風險/供應鏈/內規/ISGFR0352-資通供應商服務資訊安全評估表 Information Communication Supplier Service Information Security Assessment Form.xlsx` | `4a9a3ab5ea8d5985` | `風險評估` A1:N105；`各單位檢核表` A1:M129 | 全 workbook 共 508 公式、1 圖片；未計算 |
| 人工主題地圖 | `知識庫-電腦稽核.zip::知識庫/防火牆 & 供應鏈風險/防火牆 & 供應鏈風險(資料整理).xlsx` | `e669f4d25b9b60c2` | 六 sheets；例如 `防火牆(查核題目及查核報告等)` A1:E8 | 導航用，不作答案證據 |

## 代表性 TXT 定位

| 來源角色 | ZIP::member | SHA16 | 行定位 | 狀態 |
| --- | --- | --- | --- | --- |
| 框架替代文字 | `知識庫-電腦稽核.zip::知識庫/ISACA白皮書/CIS多版本/CIS Critical Security Controls Version 8.txt` | `b116b81bf825d51f` | lines 1-4378 | 與 PDF 高相似，生成 lineage 未確認 |
| JSON-like 替代表示 | `知識庫-電腦稽核.zip::知識庫/ISACA白皮書/CIS多版本/cis_controls_v8_fulljson.txt` | `43451d9963b73cb8` | lines 1-2004 | 結構表示，不取代原框架引用 |
| 查核計畫範例 | `知識庫-電腦稽核.zip::知識庫/查核計畫/2025_單位一_一般查核計畫_2025-05-20.txt` | `f5ec9634fa59c54a` | lines 1-288 | 範例，不升格為規範 |
| 外規替代文字 | `知識庫-電腦稽核.zip::知識庫/防火牆 & 供應鏈風險/供應鏈/外規/金融機構資通系統與服務供應鏈風險管理規範_20250930.txt` | `d7e65ee45f4b88f5` | lines 1-57 | 與 PDF 高相似，生成 lineage 未確認 |

## 尚需的視覺／原生應用驗證

- CIS p71 與安全基準其餘低文字頁仍需 bounded render/OCR 判定；目前只核對上述三頁。
- table-heavy DOCX/DOCM、27 個 legacy DOC 與 9 個 XLSX 仍需代表性原生／渲染檢查；結構可抽不等於版面完整。
- DOCM 的視覺檢查必須禁止巨集自動執行；VBA 不屬於知識庫內容。
- 在來源 owner 決定 canonical version 與 currentness 前，抽取成功不得升格為可發布或現行有效。
