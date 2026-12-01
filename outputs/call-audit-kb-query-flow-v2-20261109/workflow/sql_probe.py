#!/usr/bin/env python3
"""Bounded, content-free SQL parser feasibility probe for the approved CAIS workbook."""

from __future__ import annotations

import argparse
import hashlib
import json
import logging
import platform
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import openpyxl
import sqlglot
from sqlglot import exp
from sqlglot.errors import ErrorLevel, ParseError, TokenError


EXPECTED_SOURCE_SHA256 = "49aec21be7e774ae27ca63a432beda336c61d0604402c6ed386f733372bff7ba"
EXPECTED_SHEET = "TS0009 輔助報表參數"
EXPECTED_COUNTS = {"Base_Command": 269, "Data_Command": 256}
TRANSFORM_VERSION = "cais-diagnostic-normalization-v0.1"
PLACEHOLDER_PATTERN = re.compile(r"<@[^>\r\n]{1,80}>")
UNION_CONTROL_TAGS = ("<@UNION START>", "<@UNION END>")
ALLOWED_LEDGER_KEYS = {
    "source_sha256", "cell_ref", "area", "transform", "transform_version",
    "dialect", "parser", "parser_version", "result", "statement_count",
    "ast_types", "error_class",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def diagnostic_normalize(sql: str) -> str:
    """Diagnostic syntax transform, deliberately not a complete OOXML decoder."""
    normalized = sql.replace("_x000D_", "\n")
    for tag in UNION_CONTROL_TAGS:
        normalized = normalized.replace(tag, "\n")
    return PLACEHOLDER_PATTERN.sub("__CAIS_PARAM__", normalized)


def classify_asts(expressions: list[exp.Expression]) -> tuple[str, list[str]]:
    ast_types = sorted({type(expression).__name__ for expression in expressions})
    if not expressions:
        return "no_ast", ast_types
    if any(isinstance(expression, exp.Command) for expression in expressions):
        return "parsed_fallback_command", ast_types
    if all(isinstance(expression, exp.Query) for expression in expressions):
        return "parsed_query", ast_types
    if any(isinstance(expression, exp.Query) for expression in expressions):
        return "parsed_mixed_statements", ast_types
    return "parsed_non_query", ast_types


def probe(sql: str, dialect: str) -> tuple[str, int, list[str], str | None]:
    try:
        expressions = sqlglot.parse(sql, read=dialect, error_level=ErrorLevel.RAISE)
        result, ast_types = classify_asts(expressions)
        return result, len(expressions), ast_types, None
    except (ParseError, TokenError) as error:
        return "parse_error", 0, [], type(error).__name__
    except Exception as error:
        return "parser_runtime_error", 0, [], type(error).__name__


def record_for(
    *, source_sha256: str, cell_ref: str, area: str, transform: str,
    dialect: str, sql: str,
) -> dict[str, Any]:
    if len(sql.strip()) < 10:
        result, statement_count, ast_types, error_class = (
            "excluded_short_source", 0, [], None
        )
    else:
        result, statement_count, ast_types, error_class = probe(sql, dialect)
    record = {
        "source_sha256": source_sha256,
        "cell_ref": cell_ref,
        "area": area,
        "transform": transform,
        "transform_version": TRANSFORM_VERSION,
        "dialect": dialect,
        "parser": "sqlglot",
        "parser_version": sqlglot.__version__,
        "result": result,
        "statement_count": statement_count,
        "ast_types": ast_types,
        "error_class": error_class,
    }
    assert set(record) == ALLOWED_LEDGER_KEYS
    return record


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()

    source = args.source.resolve()
    output_dir = args.output_dir.resolve()
    source_sha256 = sha256_file(source)
    if source_sha256 != EXPECTED_SOURCE_SHA256:
        raise SystemExit("source hash mismatch; probe stopped")

    workbook = openpyxl.load_workbook(source, read_only=True, data_only=False)
    if workbook.sheetnames != [EXPECTED_SHEET]:
        raise SystemExit("worksheet identity mismatch; probe stopped")
    worksheet = workbook[EXPECTED_SHEET]

    areas = {
        "Base_Command": ("P", ("teradata",)),
        "Data_Command": ("Q", ("tsql", "teradata")),
    }
    records: list[dict[str, Any]] = []
    work_item_counts: Counter[str] = Counter()

    for area, (column, dialects) in areas.items():
        for row in range(2, 271):
            cell_ref = f"{column}{row}"
            value = worksheet[cell_ref].value
            if value in (None, ""):
                continue
            if not isinstance(value, str):
                raise SystemExit(f"non-text command at {cell_ref}; probe stopped")
            work_item_counts[area] += 1
            transforms = {
                "raw": value,
                "diagnostic_normalized": diagnostic_normalize(value),
            }
            for transform, transformed_sql in transforms.items():
                for dialect in dialects:
                    records.append(record_for(
                        source_sha256=source_sha256,
                        cell_ref=cell_ref,
                        area=area,
                        transform=transform,
                        dialect=dialect,
                        sql=transformed_sql,
                    ))

    if dict(work_item_counts) != EXPECTED_COUNTS:
        raise SystemExit("work-item count mismatch; probe stopped")
    expected_attempts = EXPECTED_COUNTS["Base_Command"] * 2 + EXPECTED_COUNTS["Data_Command"] * 4
    if len(records) != expected_attempts:
        raise SystemExit("attempt count mismatch; probe stopped")

    output_dir.mkdir(parents=True, exist_ok=True)
    ledger_path = output_dir / "sql-parse-ledger.jsonl"
    with ledger_path.open("w", encoding="utf-8", newline="\n") as stream:
        for record in records:
            stream.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")

    grouped: dict[str, Counter[str]] = defaultdict(Counter)
    ast_type_counts: dict[str, Counter[str]] = defaultdict(Counter)
    error_class_counts: dict[str, Counter[str]] = defaultdict(Counter)
    for record in records:
        key = "/".join((record["area"], record["transform"], record["dialect"]))
        grouped[key][record["result"]] += 1
        ast_type_counts[key].update(record["ast_types"])
        if record["error_class"]:
            error_class_counts[key][record["error_class"]] += 1

    per_cell_dialect: dict[tuple[str, str, str], dict[str, str]] = defaultdict(dict)
    per_cell_transform: dict[tuple[str, str, str], dict[str, str]] = defaultdict(dict)
    for record in records:
        per_cell_dialect[(record["area"], record["cell_ref"], record["dialect"])][record["transform"]] = record["result"]
        per_cell_transform[(record["area"], record["cell_ref"], record["transform"])][record["dialect"]] = record["result"]
    normalization_transitions: Counter[str] = Counter()
    for (area, _cell_ref, dialect), result_pair in per_cell_dialect.items():
        transition = "/".join((
            area, dialect, result_pair["raw"], result_pair["diagnostic_normalized"]
        ))
        normalization_transitions[transition] += 1
    data_dialect_pairs: Counter[str] = Counter()
    for (area, _cell_ref, transform), result_pair in per_cell_transform.items():
        if area != "Data_Command":
            continue
        pair = "/".join((
            transform, result_pair["tsql"], result_pair["teradata"]
        ))
        data_dialect_pairs[pair] += 1

    summary = {
        "engagement_id": "call-audit-kb-handoff-research",
        "stable_task": "call-audit-kb-handoff-research/design-evidence-workflow",
        "scope": "static_research_only_no_sql_execution",
        "source_sha256": source_sha256,
        "worksheet": EXPECTED_SHEET,
        "work_item_counts": dict(work_item_counts),
        "work_item_total": sum(work_item_counts.values()),
        "attempt_total": len(records),
        "expected_attempt_total": expected_attempts,
        "parser": "sqlglot",
        "parser_version": sqlglot.__version__,
        "openpyxl_version": openpyxl.__version__,
        "python_version": platform.python_version(),
        "transform_version": TRANSFORM_VERSION,
        "transform_contract": {
            "raw": "unchanged workbook string",
            "diagnostic_normalized": "replace literal _x000D_; remove union control tags; replace other <@...> tokens with neutral identifier; not a complete OOXML decoder",
        },
        "dialect_hypotheses": {
            "Base_Command": ["teradata"],
            "Data_Command": ["tsql", "teradata"],
        },
        "result_counts": {
            key: dict(sorted(counts.items())) for key, counts in sorted(grouped.items())
        },
        "ast_type_counts": {
            key: dict(sorted(counts.items())) for key, counts in sorted(ast_type_counts.items())
        },
        "error_class_counts": {
            key: dict(sorted(counts.items())) for key, counts in sorted(error_class_counts.items())
        },
        "normalization_transition_counts": dict(sorted(normalization_transitions.items())),
        "data_dialect_pair_counts": dict(sorted(data_dialect_pairs.items())),
        "short_source_cells": {
            area: sorted({
                record["cell_ref"] for record in records
                if record["area"] == area and record["result"] == "excluded_short_source"
            }) for area in areas
        },
        "ledger_sha256": sha256_file(ledger_path),
        "probe_script_sha256": sha256_file(Path(__file__).resolve()),
        "content_persistence": "no SQL bodies, literals, parser messages, report codes, or row values",
        "semantic_claim": "none",
    }
    summary_path = output_dir / "sql-parse-summary.json"
    with summary_path.open("w", encoding="utf-8", newline="\n") as stream:
        json.dump(summary, stream, ensure_ascii=False, indent=2, sort_keys=True)
        stream.write("\n")

    print(json.dumps({
        "source_sha256": source_sha256,
        "work_item_total": summary["work_item_total"],
        "attempt_total": summary["attempt_total"],
        "ledger_sha256": summary["ledger_sha256"],
        "summary_path": str(summary_path),
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    logging.disable(logging.CRITICAL)
    main()
