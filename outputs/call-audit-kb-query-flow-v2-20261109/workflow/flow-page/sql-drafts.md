# Personal-banking AML SQL drafts — source-bounded case

## Evidence boundary

These are user-requested **DRAFT_UNBOUND previews**, not production SQL or legal/compliance determinations. No query was executed. The only workbook evidence is `TS0009-TS0009+輔助報表參數-BASE_20261008.xlsx`, sheet `TS0009 輔助報表參數`, SHA-256 `49aec21be7e774ae27ca63a432beda336c61d0604402c6ed386f733372bff7ba`. `Base_Command` cells establish source-observed lineage; `Data_Command` cells establish source-observed logical output relations and aliases. Neither proves a live schema. The three drafts are a separate alternative set and do not record a decision to abandon or rewrite `DM2024`.

## DM2024 clarification branch — not rejected

`A63=DM2024`; `B63/H63` name/use it as high-risk customer periodic-review sampling; `I63` describes annual high-risk review and event-trigger review for dormant customers. P63’s final predicate contains `管理區分 <> '1_個金'`, so the existing report is `AS_IS_SCOPE_MISMATCH` for this worked example. B63/H63/I63 do not explain that exclusion. Of 25 P63 comments, the only relevant one is a change note mentioning replacement of a 法金 RM mapping table; Q63 has no comments. That context is not a causal explanation, so rationale=`UNSTATED`.

P63 nevertheless references source-observed deposit, AML customer/history/review-case, facility, loan, customer and relationship relations; Q63 exposes current/prior risk, last/next review, dormant and business-line-related outputs. Reuse is therefore `REUSE_UNDETERMINED`, not prohibited. 個金目標已確認，不再重問 scope。FP-S04I Q1 asks the business/control owner why the predicate excludes 個金 and whether the same control has a separate 個金 rule/report; Q2 asks the data owner whether the sources cover 個金 and what codes, keys, grain, exceptions and types apply. “不知道” or silence leaves the branch unresolved. No predicate is removed or rewritten in these drafts.

## Report and field mappings

| Query | Report evidence | Source-observed base structure | Source-derived/output fields used | Known limits |
| --- | --- | --- | --- | --- |
| `Q-01` | `A240=ZZ0002`; name/purpose/criteria `B240/H240/I240`; lineage `P240`; output `Q240` | `vp_aml_mcif.NV_AML_TW_CUSTOMER b` INNER JOIN `vp_bns_mcif.bns_deposit a` on `a.customer_id=b.customer_id`; source also references card/customer/relationship/branch data | output relation `ZZ0002`; segment alias `[RB-個金 CB-法金 CCR-卡戶]` derives from `b.Customer_Segment_1_Code`; `[AML客戶ID]←b.customer_id`, `[存款帳號]←a.account_nbr`, `[帳號開戶日]←a.acct_open_date`, `[AML關戶日期]←b.closed_date`, `[AML客戶層狀態]←b.Customer_Status_Code`, `[AML客戶風險等級]←b.risk_ranking_code`, `[久未KYC]←b.dormant_flag`, `[下次審查日]←b.Next_Reviewed_Date`, two RMS update aliases from `b.as_of_date/a.as_of_date` | P240 observes deposit `acct_status_code='00'`, AML `customer_status_code='C'` and non-null close date; I240 describes active/unclosed deposit vs closed AML layer. Meanings are not live-validated. One customer may have multiple accounts/cards/relations; `[久未KYC]` is an alias over `dormant_flag`, not proof of overdue KYC. |
| `Q-02` | `A242=ZZ0004`; `B242/H242/I242`; lineage `P242`; output `Q242` | physical sources include `vp_aml_mcif.NV_AML_TW_CUSTOMER` and `vp_aml_mcif.AML_TW_SAR_Case`; derived customer set `A` LEFT JOIN derived SAR set `B` on `customer_id` **and** `country_code`; branch snapshot lookup is separate | output relation `ZZ0004`; `[客戶群]←Customer_Segment_1_Code`, `[客戶ID]←customer_ID`, `[AML客戶風險等級]←risk_ranking_code`, `[SAR出表總次數]←Nbrcount2`, `[SAR編號]←Group_Reference_Nbr`, `[SAR申報]←Sar_Status_Code` through a derived label, SAR create/start/end dates, last/next review dates | P242 observes active-customer code, risk/industry alternatives and SAR status/null logic. SAR status label or case existence is not proof of a filed report. Customer-to-case is potentially one-to-many; country-code nullability and key uniqueness are unverified. |
| `Q-03` | `A244=ZZ0006`; `B244/H244/I244`; lineage `P244`; output `Q244` | sources include `AML_TW_SAR_Case SR`, `AML_TW_SAR_Scenario_Info INFO`, `bns_deposit DEP`, `BNS_DEP_STOP_TXN`, `BNS_ACCT_ILLEGAL_RPT` and AML customer data; `SR↔INFO` joins on `Group_Reference_Nbr+Customer_ID`; `DEP↔stop transaction` joins on `Account_Nbr`; a derived case joins a derived indicator by customer plus `SAR.Created_Date BETWEEN REP.As_Of_Date AND REP.DUEDATE` | output relation `ZZ0006`; business-scope aliases, customer ID, SAR date/reference/status, indicator prediction date/code, high-risk flag, earliest stop-setting date, prior-indicator count, stop-code count and account count | P244 observes non-closed AML status, positive aggregate count, non-null indicator, stop-reason codes and setting transactions. Code meanings, date types/zone, aggregation grain and deduplication are not verified. Multiple cases/scenarios/accounts/events can expand rows. |

### Q-01 — AML layer closed while a deposit relationship remains active

```sql
SELECT
  [AML客戶ID], [存款帳號], [帳號開戶日], [AML關戶日期],
  [AML客戶層狀態], [AML客戶風險等級], [久未KYC], [下次審查日],
  [AML RMS資料更新日], [BANCS RMS資料更新日]
FROM [ZZ0002]
WHERE [RB-個金 CB-法金 CCR-卡戶] = @personal_banking_segment
  AND [AML關戶日期] >= @closed_from
  AND [AML關戶日期] < @closed_to
ORDER BY [AML關戶日期], [AML客戶ID], [存款帳號];
```

- Intended review output: source-report exception candidates within a half-open close-date window.
- Does **not** prove: KYC is overdue, the relationship must be closed, a legal breach occurred, or the output is unique by customer.

### Q-02 — High-risk/SAR case review candidates

```sql
SELECT
  [客戶ID], [客戶群], [AML客戶風險等級], [SAR出表總次數],
  [SAR編號], [SAR申報], [SAR創建日期],
  [可疑交易起始日(可疑交易報告)], [可疑交易終止日(可疑交易報告)],
  [最近審查日], [下次審查日]
FROM [ZZ0004]
WHERE [客戶群] = @personal_banking_segment
  AND [SAR創建日期] >= @case_created_from
  AND [SAR創建日期] < @case_created_to
  AND [AML客戶風險等級] = @risk_code
ORDER BY [SAR創建日期] DESC, [客戶ID], [SAR編號];
```

- Intended review output: candidates for human review of report-produced high-risk/SAR context.
- Does **not** prove: the SAR was filed, its filing was timely, the risk code is legally sufficient, or a transaction is suspicious.

### Q-03 — Suspected-case evidence before warning/derived-control setting

```sql
SELECT
  [Customer_Id], [事業區分1], [事業區分2], [SAR日期],
  [Group_Reference_Nbr], [SAR狀態碼], [不法表徵預測日], [不法表徵],
  [高風險註記], [最早的事故代碼設定日],
  [事故設定前不法表徵預測次數], [警示衍生代碼總個數], [帳戶數]
FROM [ZZ0006]
WHERE [事業區分1] = @personal_banking_business_scope
  AND [SAR日期] >= @case_date_from
  AND [SAR日期] < @case_date_to
ORDER BY [SAR日期] DESC, [Customer_Id], [Group_Reference_Nbr];
```

- Intended review output: candidates whose source report relates an earlier indicator/case to a later warning/derived-control setting.
- Does **not** prove: correct alert disposition, legal reporting, causality, timeliness breach, or one row per customer/case/account.

## Parameter and release-blocker ledger

All parameters are `UNBOUND`; `@name` is proposed T-SQL-style display notation, not a confirmed driver contract.

| Parameter(s) | Required binding evidence | Current state |
| --- | --- | --- |
| `@personal_banking_segment`, `@personal_banking_business_scope` | data-owner-approved mapping from retail/個金 to each report’s segment/business output values | `UNBOUND` — blocks runnable release |
| `@risk_code` | approved current code set and semantics; the workbook’s observed values are not adopted as policy | `UNBOUND` — blocks runnable release |
| all `*_from`, `*_to` | physical data type, time zone, inclusive/exclusive business rule and permitted window | `UNBOUND`; draft uses half-open `[from,to)` — blocks runnable release |
| relation names | live catalog/schema, access path and version | `UNBOUND` — blocks runnable release |
| join/grain/null assumptions | keys, cardinality, duplicate policy, null policy and snapshot/event-date semantics | `UNBOUND` — blocks semantic approval |
| status/flag fields | current code dictionary, effective dates and ownership for customer/SAR/stop/indicator states | `UNBOUND` — blocks compliance interpretation |
| access/masking | viewer authorization, sensitive-column masking and result-retention policy | `UNBOUND` — blocks execution and result display |

No `DISTINCT` was added: hiding duplicates before grain/cardinality validation could discard real case/account rows. Date predicates exclude null dates; a separate null-quality review must be designed if nulls are in scope. Snapshot `as_of_date` fields are not substituted for event dates.

## Static validation receipt

On 2026-11-09, SQLGlot `30.29.0`, dialect `tsql`, parsed the exact three drafts above. Each produced one `Select` AST and was classified query-only. This is a grammar/shape check only. Schema resolution, column types, parameter binding, authorization, semantic correctness, explain plan, performance, row counts, result accuracy and database execution are all `NOT_RUN`.

Therefore: the alternative set has `artifact_readiness=DRAFT_UNBOUND`; a preview may be shown, but runnable release remains blocked; `execution_state=NOT_RUN`. The DM2024 branch independently has `process_state=NEEDS_CLARIFICATION`.
