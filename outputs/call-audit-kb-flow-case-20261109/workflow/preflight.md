# SQL 靜態解析可行性研究預檢

- Stable task: `call-audit-kb-handoff-research/design-evidence-workflow`
- Scope: research-only deterministic probe; this is not a J2 workflow freeze or production parser.

## Knowns

- J1 research intake is frozen at `FROZEN_J1_TRUST_PASS_2026-11-06`.
- The approved workbook SHA-256 is `49aec21be7e774ae27ca63a432beda336c61d0604402c6ed386f733372bff7ba`.
- The workbook contains 269 non-empty `Base_Command` cells and 256 non-empty `Data_Command` cells, for 525 work items.
- The user approved the workbook for this analysis. SQL execution, database access and macro execution are outside scope.
- Historical row-level truncation findings belong to a different workbook hash and cannot be inherited.

## Unknowns

- The relationship between this workbook and the older deidentified snapshot is unresolved.
- The production parser, supported SQL dialects, normalization policy and acceptance thresholds are not approved.
- Parser success does not establish executable validity, semantic lineage accuracy, join meaning or completeness.
- The two two-character `Base_Command` cells have no approved replacement content.

## Approach

- Bind every result to the approved workbook hash, worksheet cell and exact parser version.
- Account for all 525 work items. Treat the two short cells as an explicit exclusion class.
- Compare raw text with one diagnostic transform: replace literal `_x000D_`, remove the two union control tags and replace other `<@...>` placeholders with a neutral identifier. This is not a complete OOXML string decoder; escaped underscores and offset mapping remain unresolved.
- Probe Base as Teradata. Probe Data independently as T-SQL and Teradata alternatives. Do not select a production dialect.
- Persist only source cell references, transform/dialect labels, result categories, AST root types and aggregate counts. Do not persist SQL, literals or parser error excerpts.

## Risks and controls

- A lenient parser can return a generic `Command`; classify it separately from query AST success.
- Placeholder replacement may improve syntax while changing meaning; report raw and transformed results separately and make no semantic claim.
- A parse exception can contain source text; retain only the exception class.
- Parser/library drift changes results; pin Python, openpyxl, SQLGlot and probe-script identities in the summary.
- Raw stored length, diagnostic CR-replaced length and UTF-16 length are distinct; this probe does not use length as completeness evidence.
- The strongest counterexample is a syntactically accepted but wrongly interpreted query. This research therefore requires source-locator semantic fixtures before any implementation decision.
