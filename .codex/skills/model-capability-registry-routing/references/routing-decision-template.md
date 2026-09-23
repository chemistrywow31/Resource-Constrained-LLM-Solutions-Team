# Routing and Capacity Decision Template

Use version-pinned Registry evidence to create the engagement capability snapshot. Never route by model size alone.

## Context Budget

| Task family/version | Configuration ID/record | Configured ceiling | Prompt allowance | Evidence allowance | Output reserve | Safety margin | Effective task context | Evidence |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `{task}` | `{configuration/version}` | `{configured only}` | `{observed}` | `{observed}` | `{contract}` | `{approved}` | `{measured bound}` | `{benchmark ref}` |

If the server setting is `131072`, write it only in **Configured ceiling**. The effective task context remains independently measured and may be much smaller.

## Routing Policy

```yaml
policy_id: "{engagement-id}:{version}"
registry_snapshot: "{immutable reference}"
routes:
  - task_family: "{task-family}"
    task_contract_version: "{version}"
    eligible_configurations: ["{configuration-id#record-version}"]
    selection_basis: ["{quality metric}", "{capacity metric}"]
    admission_conditions: ["{condition}"]
    overflow_action: "split | queue | reject"
    unavailable_action: "alternate-eligible-route | reject | needs-review"
```

List 12B and 26B configurations as separate versioned records. Permit mixed routing only when both records independently pass the exact task-family gate; a larger parameter count is not an eligibility condition.

## Capacity Envelope

| Configuration | Task family | Batch/concurrency condition | Input/output band | Observed latency | Observed throughput | Memory envelope | Evidence/ref date |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `{id/version}` | `{task}` | `{observed setting}` | `{bounded sizes}` | `{metric}` | `{metric}` | `{metric}` | `{ref/date}` |

## Fail-Closed Decisions

| Condition | Route state | Action | Required new evidence |
| --- | --- | --- | --- |
| Missing configuration-specific benchmark | `ineligible` | `{reject/defer}` | `{benchmark summary}` |
| Task/schema/prompt version mismatch | `ineligible` | `{pin/re-benchmark}` | `{compatible run}` |
| Drift beyond approved gate | `ineligible` | `{withdraw route}` | `{investigation/re-run}` |
| All eligible capacity exhausted | `unavailable` | `{queue/reject}` | `{capacity evidence}` |

## Decision Record

- Decision/version/date: `{identity}`
- Accepted and rejected alternatives: `{evidence-backed reasons}`
- Private-data scan: `{PASS or finding path}`
- Review trigger: `{new configuration, drift, task change, expiry policy}`
