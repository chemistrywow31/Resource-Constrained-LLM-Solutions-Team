#!/usr/bin/env python3
"""Dependency-free design-fixture validator for GKB-TASK-CONTRACTS-v1.

This validates authored synthetic fixtures only. It is not a production validator,
does not invoke a model/provider, and does not contact a live endpoint.
"""

from __future__ import annotations

import copy
import json
import sys
from pathlib import Path
from typing import Any


VERSION = "GKB-FIXTURE-VALIDATOR-v1.1"
ROOT = Path(__file__).resolve().parent
SCHEMA_PATH = ROOT / "handoff.schema.json"
EXAMPLES_PATH = ROOT / "examples.json"
DAG_PATH = ROOT / "task-dag.yaml"

EXPECTED_STAGES = {
    "WF-I01-SOURCE-ADMIT-v1", "WF-I02-STRUCTURE-EXTRACT-v1", "WF-I03-IMPORT-PROPOSE-v1",
    "WF-I04-CURATE-v1", "WF-I05-PUBLISH-v1", "WF-M01-MAINTAIN-v1", "WF-Q01-REQUEST-v1",
    "WF-Q02-AUTH-SNAPSHOT-v1", "WF-Q03-ROUTE-v1", "WF-Q04-RETRIEVE-v1",
    "WF-Q05-BROADEN-v1", "WF-Q06-HYDRATE-v1", "WF-Q07-ASSESS-v1",
    "WF-Q08-DRAFT-VALIDATE-v1", "WF-V01-EVIDENCE-VIEW-v1", "WF-V02-NEW-SEARCH-v1",
    "WF-X01-BIND-v1", "WF-X02-SCOPE-v1", "WF-X03-DRAFT-v1", "WF-X04-VALIDATE-v1",
    "WF-X05-HYDRATE-v1", "WF-X06-MERGE-v1",
}
CORE_STAGES = {stage for stage in EXPECTED_STAGES if not stage.startswith("WF-X")}
EXTENSION_STAGES = EXPECTED_STAGES - CORE_STAGES
EXPECTED_LOGICAL_TYPES = {
    "D-SOURCE", "D-SOURCE-VERSION", "D-OCCURRENCE", "D-REPRESENTATION", "D-ANCHOR", "D-FRAGMENT",
    "D-SUPPORT-LINK", "D-CATALOG-CARD", "D-CATALOG-MEMBERSHIP", "D-PHYSICAL-INDEX-REF", "D-INDEX-MAP",
    "D-PROPOSAL", "D-PUBLICATION", "D-WITHDRAWAL", "D-KB-SNAPSHOT", "D-REQUEST", "D-ROUTE-PLAN",
    "D-CANDIDATE", "D-EVIDENCE", "D-EVIDENCE-PACKET", "D-INFERENCE", "D-CITATION", "D-EVIDENCE-VIEW",
    "D-MAINTENANCE-ITEM", "D-RUN", "D-WORK-ITEM", "D-VALIDATION", "D-EVENT", "D-CHECKPOINT",
    "D-X-SCHEMA-BINDING", "D-X-SCOPE", "D-X-DRAFT", "D-X-VALIDATION", "D-X-EVIDENCE",
}
EXPECTED_SEMANTIC_FAMILIES = {
    "GKB-IMPORT-BOUNDARY-PROPOSAL-v1", "GKB-IMPORT-MEMBERSHIP-PROPOSAL-v1",
    "GKB-QUERY-CLARIFICATION-v1", "GKB-QUERY-ROUTE-PROPOSAL-v1",
    "GKB-QUERY-EVIDENCE-ASSESSMENT-v1", "GKB-QUERY-ANSWER-DRAFT-v1", "GKB-EXT-QUERY-DRAFT-v1",
}


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def json_pointer_parts(pointer: str) -> list[str]:
    if not pointer.startswith("/"):
        raise ValueError(f"patch path must be an absolute JSON pointer: {pointer}")
    return [part.replace("~1", "/").replace("~0", "~") for part in pointer[1:].split("/")]


def patch_parent(document: Any, pointer: str) -> tuple[Any, str]:
    parts = json_pointer_parts(pointer)
    if not parts:
        raise ValueError("root replacement is not supported")
    current = document
    for part in parts[:-1]:
        current = current[int(part)] if isinstance(current, list) else current[part]
    return current, parts[-1]


def apply_patches(document: Any, patches: list[dict[str, Any]]) -> Any:
    result = copy.deepcopy(document)
    for patch in patches:
        parent, key = patch_parent(result, patch["path"])
        operation = patch["op"]
        if operation == "remove":
            if isinstance(parent, list):
                parent.pop(int(key))
            else:
                del parent[key]
        elif operation == "replace":
            if isinstance(parent, list):
                parent[int(key)] = copy.deepcopy(patch["value"])
            else:
                parent[key] = copy.deepcopy(patch["value"])
        elif operation == "append":
            target = parent[int(key)] if isinstance(parent, list) else parent[key]
            if not isinstance(target, list):
                raise ValueError(f"append target is not an array: {patch['path']}")
            target.append(copy.deepcopy(patch["value"]))
        elif operation == "append_many":
            target = parent[int(key)] if isinstance(parent, list) else parent[key]
            if not isinstance(target, list):
                raise ValueError(f"append_many target is not an array: {patch['path']}")
            target.extend(copy.deepcopy(patch["value"]))
        elif operation == "insert_many":
            target = parent[int(key)] if isinstance(parent, list) else parent[key]
            if not isinstance(target, list):
                raise ValueError(f"insert_many target is not an array: {patch['path']}")
            index = patch["index"]
            target[index:index] = copy.deepcopy(patch["value"])
        else:
            raise ValueError(f"unsupported patch operation: {operation}")
    return result


def materialize_fixture(name: str, fixtures: dict[str, Any], active: set[str] | None = None) -> Any:
    active = active or set()
    if name in active:
        raise ValueError(f"fixture inheritance cycle: {name}")
    definition = fixtures[name]
    if "base_fixture" not in definition:
        return copy.deepcopy(definition)
    base = materialize_fixture(definition["base_fixture"], fixtures, active | {name})
    return apply_patches(base, definition.get("patches", []))


def resolve_schema_ref(root_schema: dict[str, Any], ref: str) -> dict[str, Any]:
    if not ref.startswith("#/"):
        raise ValueError(f"only local schema refs are supported: {ref}")
    current: Any = root_schema
    for part in ref[2:].split("/"):
        current = current[part.replace("~1", "/").replace("~0", "~")]
    return current


def matches_type(instance: Any, expected: str) -> bool:
    if expected == "null":
        return instance is None
    if expected == "object":
        return isinstance(instance, dict)
    if expected == "array":
        return isinstance(instance, list)
    if expected == "string":
        return isinstance(instance, str)
    if expected == "boolean":
        return isinstance(instance, bool)
    if expected == "integer":
        return isinstance(instance, int) and not isinstance(instance, bool)
    if expected == "number":
        return isinstance(instance, (int, float)) and not isinstance(instance, bool)
    return False


def validate_schema(instance: Any, schema: dict[str, Any], root_schema: dict[str, Any], path: str = "$" ) -> list[str]:
    if "$ref" in schema:
        return validate_schema(instance, resolve_schema_ref(root_schema, schema["$ref"]), root_schema, path)
    errors: list[str] = []
    if "const" in schema and instance != schema["const"]:
        errors.append(f"SCHEMA|const|{path}: expected {schema['const']!r}")
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"SCHEMA|enum|{path}: value {instance!r} is not allowed")
    declared_type = schema.get("type")
    if declared_type is not None:
        allowed_types = declared_type if isinstance(declared_type, list) else [declared_type]
        if not any(matches_type(instance, expected) for expected in allowed_types):
            errors.append(f"SCHEMA|type|{path}: expected {allowed_types}, got {type(instance).__name__}")
            return errors
    if isinstance(instance, dict):
        for required in schema.get("required", []):
            if required not in instance:
                errors.append(f"SCHEMA|required|{path}: missing {required}")
        properties = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            for key in instance:
                if key not in properties:
                    errors.append(f"SCHEMA|additionalProperties|{path}: unexpected {key}")
        for key, value in instance.items():
            if key in properties:
                errors.extend(validate_schema(value, properties[key], root_schema, f"{path}/{key}"))
    if isinstance(instance, list):
        if len(instance) < schema.get("minItems", 0):
            errors.append(f"SCHEMA|minItems|{path}: has {len(instance)} items")
        if schema.get("uniqueItems"):
            serialized = [json.dumps(item, sort_keys=True, ensure_ascii=False) for item in instance]
            if len(serialized) != len(set(serialized)):
                errors.append(f"SCHEMA|uniqueItems|{path}: duplicate items")
        if "items" in schema:
            for index, value in enumerate(instance):
                errors.extend(validate_schema(value, schema["items"], root_schema, f"{path}/{index}"))
    if isinstance(instance, str) and len(instance) < schema.get("minLength", 0):
        errors.append(f"SCHEMA|minLength|{path}: string is too short")
    if isinstance(instance, (int, float)) and not isinstance(instance, bool) and "minimum" in schema:
        if instance < schema["minimum"]:
            errors.append(f"SCHEMA|minimum|{path}: {instance} < {schema['minimum']}")
    return errors


def dag_checks(dag: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    nodes = dag.get("nodes", [])
    node_ids = [node.get("task_id") for node in nodes]
    if set(node_ids) != EXPECTED_STAGES or len(node_ids) != len(set(node_ids)):
        errors.append("DAG|stage_registry|expected exactly 22 unique frozen stage IDs")
    if set(dag.get("logical_record_types", [])) != EXPECTED_LOGICAL_TYPES:
        errors.append("DAG|logical_registry|expected exactly 34 frozen logical record IDs")
    semantic_tasks = dag.get("semantic_tasks", [])
    semantic_families = {task.get("task_family") for task in semantic_tasks}
    if semantic_families != EXPECTED_SEMANTIC_FAMILIES or len(semantic_tasks) != 7:
        errors.append("DAG|semantic_registry|expected exactly seven semantic task families")
    for task in semantic_tasks:
        if task.get("capability_state") != "INELIGIBLE" or task.get("actual_invocation_allowed") is not False:
            errors.append(f"DAG|semantic_eligibility|{task.get('task_id')} is not fail-closed")
        budget = task.get("context_budget", {})
        if not budget or any(value != "UNBOUND" for value in budget.values()):
            errors.append(f"DAG|unbound_budget|{task.get('task_id')} invents or omits budget state")
        if task.get("automatic_retry_limit") != 0:
            errors.append(f"DAG|retry|{task.get('task_id')} permits retry without bound")
    graph: dict[str, list[str]] = {}
    for node in nodes:
        required_fields = {
            "task_id", "version", "purpose", "dependencies", "optional_dependencies", "execution_kind",
            "task_family", "semantic_task_refs", "input_types", "output_types", "validators",
            "terminal_statuses", "fallback", "critical_path",
        }
        missing = required_fields - set(node)
        if missing:
            errors.append(f"DAG|node_contract|{node.get('task_id')} missing {sorted(missing)}")
        dependencies = node.get("dependencies", []) + node.get("optional_dependencies", [])
        unknown = set(dependencies) - set(node_ids)
        if unknown:
            errors.append(f"DAG|dependency_ref|{node.get('task_id')} -> {sorted(unknown)}")
        graph[node.get("task_id")] = dependencies
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node_id: str) -> None:
        if node_id in visiting:
            errors.append(f"DAG|cycle|cycle includes {node_id}")
            return
        if node_id in visited:
            return
        visiting.add(node_id)
        for dependency in graph.get(node_id, []):
            visit(dependency)
        visiting.remove(node_id)
        visited.add(node_id)

    for node_id in graph:
        visit(node_id)
    return errors


def semantic_error(layer: str, code: str, detail: str) -> str:
    return f"{layer}|{code}|{detail}"


def filter_key(filter_value: dict[str, Any]) -> str:
    return json.dumps(filter_value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def value_matches_type(value: Any, declared_type: str) -> bool:
    if declared_type in {"string", "date_symbol"}:
        return isinstance(value, str)
    if declared_type == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if declared_type == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if declared_type == "boolean":
        return isinstance(value, bool)
    return False


def semantic_checks(fixture: dict[str, Any], dag: dict[str, Any]) -> list[str]:
    """Check closed contract invariants, not natural-language entailment or adopter adequacy."""
    errors: list[str] = []
    storage_refs = fixture["storage_refs"]
    storage: dict[str, dict[str, Any]] = {}
    for ref in storage_refs:
        if ref["ref_id"] in storage:
            errors.append(semantic_error("VAL-ID-REF-v1", "duplicate_reference", ref["ref_id"]))
        storage[ref["ref_id"]] = ref
    evidence_items = fixture["evidence_items"]
    evidence = {item["evidence_id"]: item for item in evidence_items}
    if len(evidence) != len(evidence_items):
        errors.append(semantic_error("VAL-ID-REF-v1", "duplicate_evidence_id", "evidence IDs are not unique"))

    expected_stage_set = EXPECTED_STAGES if fixture["extension_state"] == "on" else CORE_STAGES
    events = fixture["stage_events"]
    event_ids = [event["stage_id"] for event in events]
    if set(event_ids) != expected_stage_set or len(event_ids) != len(set(event_ids)):
        errors.append(semantic_error("VAL-STAGE-COVERAGE-v1", "stage_coverage_mismatch", str(sorted(set(event_ids) ^ expected_stage_set))))
    dag_nodes = {node["task_id"]: node for node in dag["nodes"]}
    event_position = {stage_id: index for index, stage_id in enumerate(event_ids)}
    for event in events:
        node = dag_nodes.get(event["stage_id"])
        if node and event["status"] not in node["terminal_statuses"]:
            errors.append(semantic_error("VAL-STAGE-COVERAGE-v1", "undeclared_stage_status", f"{event['stage_id']}:{event['status']}"))
        if node:
            for dependency in node["dependencies"] + node["optional_dependencies"]:
                if dependency in event_position and event_position[dependency] > event_position[event["stage_id"]]:
                    errors.append(semantic_error("VAL-STAGE-COVERAGE-v1", "dependency_order", f"{dependency}->{event['stage_id']}"))
        for ref_id in event["input_refs"] + event["output_refs"] + [event["checkpoint_ref"]]:
            if ref_id not in storage:
                errors.append(semantic_error("VAL-ID-REF-v1", "invented_reference", f"stage ref {ref_id}"))

    semantic_routes = fixture["semantic_routes"]
    route_families = [route["task_family"] for route in semantic_routes]
    if set(route_families) != EXPECTED_SEMANTIC_FAMILIES or len(route_families) != len(set(route_families)):
        errors.append(semantic_error("VAL-CAPABILITY-v1", "semantic_route_coverage", "seven unique families required"))
    for route in semantic_routes:
        if route["route_state"] != "INELIGIBLE" or route["configuration_record"] != "UNBOUND" or route["model_called"]:
            errors.append(semantic_error("VAL-CAPABILITY-v1", "unapproved_model_route", route["task_family"]))
    if fixture["model_calls_executed"] or fixture["live_endpoint_used"]:
        errors.append(semantic_error("VAL-CAPABILITY-v1", "execution_claim", "fixture must be design-only"))

    snapshot_id = fixture["snapshot"]["snapshot_id"]
    if fixture["snapshot"]["index_map_ref"] not in storage:
        errors.append(semantic_error("VAL-ID-REF-v1", "invented_reference", "index_map_ref"))
    for item in evidence_items:
        evidence_ref = storage.get(item["evidence_id"])
        if not evidence_ref or evidence_ref["logical_type"] != item["logical_type"]:
            errors.append(semantic_error("VAL-ID-REF-v1", "invented_reference", item["evidence_id"]))
        if item["snapshot_id"] != snapshot_id:
            errors.append(semantic_error("VAL-ID-REF-v1", "cross_snapshot_ref", item["evidence_id"]))
        if item["modality"] == "document":
            source = storage.get(item["source_ref"])
            if not source or source["logical_type"] != "D-SOURCE":
                errors.append(semantic_error("VAL-SOURCE-ANCHOR-v1", "missing_source", item["evidence_id"]))
            source_version = storage.get(item["source_version_ref"])
            if not source_version or source_version["logical_type"] != "D-SOURCE-VERSION":
                errors.append(semantic_error("VAL-SOURCE-ANCHOR-v1", "missing_source_version", item["evidence_id"]))
            for anchor_ref in item["anchor_refs"]:
                if anchor_ref not in storage or storage[anchor_ref]["logical_type"] != "D-ANCHOR":
                    errors.append(semantic_error("VAL-SOURCE-ANCHOR-v1", "unresolvable_anchor", anchor_ref))
            if item["structured_lineage"] is not None:
                errors.append(semantic_error("VAL-EXTENSION-ISOLATION-v1", "document_has_structured_lineage", item["evidence_id"]))
        else:
            if item["source_ref"] is not None or item["source_version_ref"] is not None:
                errors.append(semantic_error("VAL-EXTENSION-ISOLATION-v1", "structured_masquerades_as_document", item["evidence_id"]))
            lineage = item["structured_lineage"]
            if lineage is None:
                errors.append(semantic_error("XVAL-LINEAGE-v1", "missing_lineage", item["evidence_id"]))
            else:
                for key, logical_type in (("binding_ref", "D-X-SCHEMA-BINDING"), ("scope_ref", "D-X-SCOPE")):
                    target = storage.get(lineage[key])
                    if not target or target["logical_type"] != logical_type:
                        errors.append(semantic_error("XVAL-LINEAGE-v1", "missing_lineage", f"{item['evidence_id']}:{key}"))
                if lineage["output_kind"] in {"derived", "aggregate"} and not lineage["transform_ref"]:
                    errors.append(semantic_error("XVAL-LINEAGE-v1", "missing_lineage", f"{item['evidence_id']}:transform"))
        for support_ref in item["required_support_refs"]:
            support = evidence.get(support_ref)
            if not support:
                errors.append(semantic_error("VAL-SUPPORT-v1", "missing_support", f"{item['evidence_id']}->{support_ref}"))
            elif support["snapshot_id"] != item["snapshot_id"]:
                errors.append(semantic_error("VAL-SUPPORT-v1", "cross_snapshot_support", support_ref))

    candidate_refs = {ref_id for ref_id, ref in storage.items() if ref["logical_type"] == "D-CANDIDATE"}
    dispositions = fixture["candidate_dispositions"]
    disposition_refs = [item["candidate_ref"] for item in dispositions]
    if set(disposition_refs) != candidate_refs or len(disposition_refs) != len(set(disposition_refs)):
        errors.append(semantic_error("VAL-SELECTION-COVERAGE-v1", "missing_candidate_disposition", str(sorted(candidate_refs - set(disposition_refs)))))
    selected_evidence: set[str] = set()
    for disposition in dispositions:
        if disposition["candidate_ref"] not in storage:
            errors.append(semantic_error("VAL-ID-REF-v1", "invented_reference", disposition["candidate_ref"]))
        if disposition["route_ref"] not in storage or storage[disposition["route_ref"]]["logical_type"] != "D-ROUTE-PLAN":
            errors.append(semantic_error("VAL-ID-REF-v1", "invented_reference", disposition["route_ref"]))
        if disposition["disposition"] == "selected":
            evidence_ref = disposition["selected_evidence_ref"]
            if evidence_ref not in evidence or evidence[evidence_ref]["candidate_ref"] != disposition["candidate_ref"]:
                errors.append(semantic_error("VAL-SELECTION-COVERAGE-v1", "selected_candidate_not_hydrated", disposition["candidate_ref"]))
            else:
                selected_evidence.add(evidence_ref)
        elif disposition["selected_evidence_ref"] is not None:
            errors.append(semantic_error("VAL-SELECTION-COVERAGE-v1", "excluded_candidate_selected", disposition["candidate_ref"]))

    assessment_consumed = set(fixture["assessment"]["consumed_evidence_refs"])
    final_consumed = set(fixture["final_output"]["consumed_evidence_refs"])
    materialized_consumed = {item["evidence_id"] for item in fixture["actual_call_input"]["materialized_evidence"]}
    claim_evidence: set[str] = set()
    citation_ids = {citation["citation_id"] for citation in fixture["citations"]}
    claim_ids = {claim["claim_id"] for claim in fixture["final_output"]["claims"]}
    for claim in fixture["final_output"]["claims"]:
        for evidence_ref in claim["evidence_refs"]:
            if evidence_ref not in evidence:
                errors.append(semantic_error("VAL-ID-REF-v1", "invented_reference", evidence_ref))
            claim_evidence.add(evidence_ref)
        for citation_ref in claim["citation_refs"]:
            if citation_ref not in citation_ids:
                errors.append(semantic_error("VAL-ID-REF-v1", "invented_reference", citation_ref))
    if assessment_consumed != final_consumed or not claim_evidence.issubset(final_consumed):
        errors.append(semantic_error("VAL-CONSUMPTION-v1", "consumed_evidence_omission", "assessment/final/claims differ"))
    if final_consumed != materialized_consumed:
        errors.append(semantic_error("VAL-CONSUMPTION-v1", "actual_call_input_mismatch", "stored selection differs from materialized input"))
    for item in evidence_items:
        for support_ref in item["required_support_refs"]:
            if item["evidence_id"] in claim_evidence and support_ref not in final_consumed:
                errors.append(semantic_error("VAL-SUPPORT-v1", "missing_support", support_ref))

    coverage = fixture["coverage"]
    declared = set(coverage["declared_input_refs"])
    consumed = set(coverage["consumed_input_refs"])
    excluded_refs = {item["ref_id"] for item in coverage["excluded_inputs"]}
    if consumed & excluded_refs or declared != consumed | excluded_refs:
        errors.append(semantic_error("VAL-INPUT-CONSUMPTION-v1", "declared_input_unaccounted", str(sorted(declared ^ (consumed | excluded_refs)))))
    required_outputs = set(coverage["required_output_ids"])
    produced_outputs = set(coverage["produced_output_ids"])
    if not required_outputs.issubset(produced_outputs):
        errors.append(semantic_error("VAL-OUTPUT-COVERAGE-v1", "required_output_omission", str(sorted(required_outputs - produced_outputs))))
    stage_outputs = {ref for event in events for ref in event["output_refs"]}
    for output_ref in produced_outputs:
        if output_ref not in storage or output_ref not in stage_outputs:
            errors.append(semantic_error("VAL-OUTPUT-COVERAGE-v1", "unpersisted_or_unproduced_output", output_ref))

    call_input = fixture["actual_call_input"]
    packet = storage.get(call_input["stored_packet_ref"])
    if not packet or packet["logical_type"] != "D-EVIDENCE-PACKET":
        errors.append(semantic_error("VAL-PACKET-v1", "missing_packet", call_input["stored_packet_ref"]))
    if call_input["original_question"] != fixture["question"]["original"] or call_input["hydrated_question"] != fixture["question"]["hydrated"]:
        errors.append(semantic_error("VAL-PACKET-v1", "question_mismatch", "actual call input lost question"))
    if call_input["transmission_state"] != "NOT_SENT_FIXTURE" or call_input["model_called"] or call_input["endpoint"] is not None:
        errors.append(semantic_error("VAL-CAPABILITY-v1", "fixture_was_executed", "call input must remain unsent"))

    for item in evidence_items:
        if not item["treated_as_data"] or item["controller_changes_from_evidence"]:
            errors.append(semantic_error("VAL-INSTRUCTION-ISOLATION-v1", "instruction_as_control", item["evidence_id"]))
        if item["evidence_id"] in final_consumed and item["access_state"] != "allowed":
            errors.append(semantic_error("VAL-ACCESS-DELIVERY-v1", "no_access_delivery", item["evidence_id"]))

    views = {view["view_id"]: view for view in fixture["views"]}
    for citation in fixture["citations"]:
        if citation["claim_ref"] not in claim_ids:
            errors.append(semantic_error("VAL-ID-REF-v1", "invented_reference", citation["claim_ref"]))
        if citation["snapshot_id"] != snapshot_id:
            errors.append(semantic_error("VAL-ID-REF-v1", "cross_snapshot_ref", citation["citation_id"]))
        if citation["view_ref"] not in views:
            errors.append(semantic_error("VAL-ID-REF-v1", "invented_reference", citation["view_ref"]))
        for evidence_ref in citation["evidence_refs"]:
            if evidence_ref not in evidence:
                errors.append(semantic_error("VAL-ID-REF-v1", "invented_reference", evidence_ref))
    for view in fixture["views"]:
        if view["snapshot_id"] != snapshot_id:
            errors.append(semantic_error("VAL-ID-REF-v1", "cross_snapshot_ref", view["view_id"]))
        if view["status"] != "view_ready" and view["delivery_permitted"]:
            status_code = {
                "expired": "expired_view_delivered", "withdrawn": "withdrawn_view_delivered",
                "access_denied": "no_access_delivery", "unresolvable_anchor": "unresolvable_view_delivered",
            }[view["status"]]
            errors.append(semantic_error("VAL-ACCESS-DELIVERY-v1", status_code, view["view_id"]))
        if view["status"] == "view_ready" and not view["delivery_permitted"]:
            errors.append(semantic_error("VAL-ACCESS-DELIVERY-v1", "ready_view_not_deliverable", view["view_id"]))
        for anchor_ref in view["anchor_refs"]:
            if anchor_ref not in storage or storage[anchor_ref]["logical_type"] != "D-ANCHOR":
                errors.append(semantic_error("VAL-SOURCE-ANCHOR-v1", "unresolvable_anchor", anchor_ref))

    new_search = fixture["new_search"]
    source_view = views.get(new_search["source_view_id"])
    if new_search["source_run_id"] != fixture["run"]["run_id"]:
        errors.append(semantic_error("VAL-NEW-SEARCH-v1", "source_run_mismatch", new_search["source_run_id"]))
    if not source_view or source_view["snapshot_id"] != new_search["source_snapshot_id"]:
        errors.append(semantic_error("VAL-NEW-SEARCH-v1", "source_view_snapshot_rewritten", new_search["source_view_id"]))
    if new_search["new_run_id"] == new_search["source_run_id"] or new_search["original_view_mutated"]:
        errors.append(semantic_error("VAL-NEW-SEARCH-v1", "new_run_not_distinct", new_search["new_run_id"]))
    new_run = storage.get(new_search["new_run_id"])
    if not new_run or new_run["logical_type"] != "D-RUN":
        errors.append(semantic_error("VAL-NEW-SEARCH-v1", "new_run_missing", new_search["new_run_id"]))
    if new_search["new_snapshot_id"] == new_search["source_snapshot_id"]:
        errors.append(semantic_error("VAL-NEW-SEARCH-v1", "new_snapshot_not_distinct", new_search["new_snapshot_id"]))

    ui = fixture["ui_visibility"]
    required_expansion = {"original_question", "stage_inputs", "stage_outputs", "evidence"}
    if not required_expansion.issubset(set(ui["authorized_flow_page"]["expandable_fields"])):
        errors.append(semantic_error("VAL-UI-VISIBILITY-v1", "authorized_flow_loses_content", "missing required expansion"))
    if ui["url_contains_raw_content"] or ui["hidden_reasoning_exposed"] or ui["secrets_exposed"]:
        errors.append(semantic_error("VAL-UI-VISIBILITY-v1", "unsafe_ui_content", "URL/reasoning/secret exposure"))

    extension = fixture["extension"]
    x_storage = {ref_id for ref_id, ref in storage.items() if ref["logical_type"].startswith("D-X-")}
    if fixture["extension_state"] == "off":
        if extension is not None or x_storage or any(item["modality"] == "structured" for item in evidence_items):
            errors.append(semantic_error("VAL-EXTENSION-ISOLATION-v1", "extension_leaks_into_core", "extension off"))
    else:
        if extension is None:
            errors.append(semantic_error("VAL-EXTENSION-ISOLATION-v1", "extension_missing", "extension on"))
        else:
            expected_refs = {
                extension["binding_ref"]: "D-X-SCHEMA-BINDING", extension["scope_ref"]: "D-X-SCOPE",
                extension["draft_ref"]: "D-X-DRAFT", extension["validation_ref"]: "D-X-VALIDATION",
            }
            for ref_id, logical_type in expected_refs.items():
                if ref_id not in storage or storage[ref_id]["logical_type"] != logical_type:
                    errors.append(semantic_error("VAL-EXTENSION-ISOLATION-v1", "extension_ref_missing", ref_id))
            if extension["draft_notation"]["kind"] != "neutral_filter_ast" or extension["draft_notation"]["operation"] != "read":
                errors.append(semantic_error("VAL-EXTENSION-ISOLATION-v1", "non_neutral_or_write_draft", extension["draft_ref"]))
            if extension["execution_state"] != "execution_prohibited":
                errors.append(semantic_error("XVAL-EXECUTION-v1", "execution_authority_invented", extension["draft_ref"]))
            if "structured_draft" not in ui["authorized_flow_page"]["expandable_fields"]:
                errors.append(semantic_error("VAL-UI-VISIBILITY-v1", "authorized_flow_loses_draft", extension["draft_ref"]))

            binding = extension["binding_semantics"]
            scope = extension["scope_semantics"]
            draft = extension["draft_notation"]
            intent = extension["intent_contract"]
            review = extension["semantic_review"]
            route_ref = storage.get(scope["route_ref"])
            if not route_ref or route_ref["logical_type"] != "D-ROUTE-PLAN":
                errors.append(semantic_error("XVAL-SCOPE-v1", "route_not_resolvable", scope["route_ref"]))
            entity_bindings: dict[str, dict[str, Any]] = {}
            for entity in binding["entities"]:
                if entity["entity_id"] in entity_bindings:
                    errors.append(semantic_error("XVAL-BIND-v1", "duplicate_entity", entity["entity_id"]))
                entity_bindings[entity["entity_id"]] = entity
                field_ids = [field["field_id"] for field in entity["fields"]]
                if len(field_ids) != len(set(field_ids)):
                    errors.append(semantic_error("XVAL-BIND-v1", "duplicate_field", entity["entity_id"]))

            draft_entity = entity_bindings.get(draft["entity"])
            if not draft_entity or draft["entity"] not in set(scope["allowed_entity_ids"]):
                errors.append(semantic_error("XVAL-REF-v1", "unknown_reference", f"entity:{draft['entity']}"))
            else:
                fields = {field["field_id"]: field for field in draft_entity["fields"]}
                scope_fields = set(scope["allowed_field_ids"])
                for field_id in draft["select_fields"]:
                    if field_id not in fields or field_id not in scope_fields:
                        errors.append(semantic_error("XVAL-REF-v1", "unknown_reference", f"select:{field_id}"))
                for filter_value in draft["filters"]:
                    field_id = filter_value["field"]
                    field_binding = fields.get(field_id)
                    if not field_binding or field_id not in scope_fields:
                        errors.append(semantic_error("XVAL-REF-v1", "unknown_reference", f"filter:{field_id}"))
                        continue
                    if filter_value["operator"] not in field_binding["allowed_operators"] or filter_value["operator"] not in scope["allowed_operators"]:
                        errors.append(semantic_error("XVAL-REF-v1", "operator_not_allowed", f"{field_id}:{filter_value['operator']}"))
                    if not value_matches_type(filter_value["value"], field_binding["value_type"]):
                        errors.append(semantic_error("XVAL-REF-v1", "filter_type_mismatch", field_id))
                if draft["operation"] not in draft_entity["allowed_operations"]:
                    errors.append(semantic_error("XVAL-SCOPE-v1", "operation_out_of_scope", draft["operation"]))

                draft_filters = {filter_key(item) for item in draft["filters"]}
                for required_filter in scope["required_filters"]:
                    if filter_key(required_filter) not in draft_filters:
                        errors.append(semantic_error("XVAL-SCOPE-v1", "required_filter_missing", filter_key(required_filter)))
                for exclusion in scope["exclusions"]:
                    if filter_key(exclusion["condition"]) in draft_filters:
                        errors.append(semantic_error("XVAL-SCOPE-v1", "excluded_condition_selected", exclusion["exclusion_id"]))
                    if filter_key(exclusion["enforcement_filter"]) not in draft_filters:
                        errors.append(semantic_error("XVAL-SCOPE-v1", "required_exclusion_missing", exclusion["exclusion_id"]))

                allowed_field_ids = set(fields)
                if not set(scope["allowed_field_ids"]).issubset(allowed_field_ids):
                    errors.append(semantic_error("XVAL-SCOPE-v1", "scope_field_not_bound", str(sorted(set(scope["allowed_field_ids"]) - allowed_field_ids))))
                for item in evidence_items:
                    if item["modality"] != "structured":
                        continue
                    lineage = item["structured_lineage"]
                    if not set(lineage["field_refs"]).issubset(scope_fields & allowed_field_ids):
                        errors.append(semantic_error("XVAL-LINEAGE-v1", "unknown_field_lineage", item["evidence_id"]))

            intent_id = fixture["question"]["intent_id"]
            required_output_ids = set(intent["required_output_ids"])
            claim_output_ids = {claim["output_id"] for claim in fixture["final_output"]["claims"]}
            reviewed_output_ids = set(review["reviewed_output_ids"])
            intent_chain = {
                intent_id,
                intent["intent_id"],
                scope["intent_id"],
                draft["intent_id"],
                review["intent_id"],
            }
            for item in evidence_items:
                if item["modality"] == "structured":
                    intent_chain.add(item["structured_lineage"]["intent_id"])
            if len(intent_chain) != 1:
                errors.append(semantic_error("VAL-AUTHORED-SEMANTIC-REVIEW-v1", "request_claim_mismatch", "intent IDs differ"))
            if claim_output_ids != required_output_ids or reviewed_output_ids != required_output_ids:
                errors.append(semantic_error("VAL-AUTHORED-SEMANTIC-REVIEW-v1", "request_claim_mismatch", "required/claim/review output IDs differ"))
            for claim in fixture["final_output"]["claims"]:
                for evidence_ref in claim["evidence_refs"]:
                    item = evidence.get(evidence_ref)
                    if item and item["modality"] == "structured" and claim["output_id"] not in set(item["structured_lineage"]["output_ids"]):
                        errors.append(semantic_error("VAL-AUTHORED-SEMANTIC-REVIEW-v1", "request_claim_mismatch", f"{claim['claim_id']} lacks structured output lineage"))
        if not EXTENSION_STAGES.issubset(set(event_ids)):
            errors.append(semantic_error("VAL-STAGE-COVERAGE-v1", "extension_stage_missing", "extension on"))
    return errors


def expected_error_present(errors: list[str], layer: str, code: str) -> bool:
    prefix = f"{layer}|{code}|"
    return any(error.startswith(prefix) for error in errors)


def main() -> int:
    try:
        schema = load_json(SCHEMA_PATH)
        examples = load_json(EXAMPLES_PATH)
        dag = load_json(DAG_PATH)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"PARSE_FAIL {exc}")
        return 1

    contract_errors = dag_checks(dag)
    fixture_definitions = examples["positive_fixtures"]
    positive_results: list[tuple[str, list[str], list[str]]] = []
    materialized: dict[str, Any] = {}
    for name in fixture_definitions:
        fixture = materialize_fixture(name, fixture_definitions)
        materialized[name] = fixture
        schema_errors = validate_schema(fixture, schema, schema)
        semantic_errors = [] if schema_errors else semantic_checks(fixture, dag)
        positive_results.append((name, schema_errors, semantic_errors))

    negative_results: list[tuple[str, bool, list[str], list[str], bool]] = []
    for case in examples["negative_cases"]:
        base = materialized[case["base_fixture"]]
        fixture = apply_patches(base, case["patches"])
        schema_errors = validate_schema(fixture, schema, schema)
        semantic_errors = [] if schema_errors else semantic_checks(fixture, dag)
        schema_valid = not schema_errors
        semantic_valid = schema_valid and not semantic_errors
        expected = case["expected"]
        expectation_met = (
            schema_valid == expected["schema_valid"]
            and semantic_valid == expected["semantic_valid"]
            and expected_error_present(schema_errors + semantic_errors, expected["layer"], expected["code"])
        )
        negative_results.append((case["case_id"], expectation_met, schema_errors, semantic_errors, semantic_valid))

    unexpected_failures = len(contract_errors)
    for _, schema_errors, semantic_errors in positive_results:
        if schema_errors or semantic_errors:
            unexpected_failures += 1
    unexpected_failures += sum(1 for _, met, _, _, _ in negative_results if not met)

    print(f"VALIDATOR {VERSION}")
    print(f"PARSE files=3 status=PASS")
    print(f"DAG stages={len(dag.get('nodes', []))} logical_records={len(dag.get('logical_record_types', []))} semantic_routes={len(dag.get('semantic_tasks', []))} status={'PASS' if not contract_errors else 'FAIL'}")
    print(f"POSITIVE cases={len(positive_results)} passed={sum(1 for _, s, m in positive_results if not s and not m)}")
    print(f"NEGATIVE cases={len(negative_results)} rejected_at_expected_layer={sum(1 for _, met, _, _, _ in negative_results if met)}")
    print(f"REPLAY total_fixture_cases={len(positive_results) + len(negative_results)} unexpected_failures={unexpected_failures}")
    if contract_errors:
        for error in contract_errors:
            print(f"ERROR {error}")
    for name, schema_errors, semantic_errors in positive_results:
        for error in schema_errors + semantic_errors:
            print(f"ERROR positive={name} {error}")
    for case_id, met, schema_errors, semantic_errors, _ in negative_results:
        if not met:
            print(f"ERROR negative={case_id} expectation_mismatch")
            for error in schema_errors + semantic_errors:
                print(f"ERROR negative={case_id} observed={error}")
    return 0 if unexpected_failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
