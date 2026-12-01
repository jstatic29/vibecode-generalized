# Presenter pilot report

Copy to a private operational folder outside immutable generated artifacts.
Do not commit completed reports with account details, live IDs or sensitive
evidence. This is feedback, not gate approval or CLI completion evidence.

## Pilot-report checklist choice

| Field | Value |
|---|---|
| Checklist choice: complete or skip the entire pilot-report checklist | Not selected |
| If skipped: reason and limitations | |

If the presenter chooses **skip**, mark the **Evidence and result** checklist
as `skipped` as a whole; individual rows need not be filled. Skipped means not
assessed, not passed, failed or accepted. The rest of this report, including
usage, friction and handoff, can still be completed as applicable.

This choice applies only to the feedback checklist. It does not skip
prerequisites, approvals, security checks, operational evidence, graph handoff
or CLI gate requirements. Record actual outstanding checks and evidence separately;
do not claim pilot acceptance or gate completion without the required evidence.

## Identity and scope

| Field | Value |
|---|---|
| Report date and timezone | |
| Repository commit SHA / Copilot host | |
| Presenter / sponsor / reviewer (private) | |
| Presenter different from reference builder? | Not assessed |
| Industry different from finance reference? | Not assessed |
| Public website / audience / source descriptions | |
| Selected use case and research references | |
| Synthetic mode confirmed | Not assessed |
| Semantic model, Planning and app excluded | Not assessed |
| Approved workspace/identity reference (private) | |
| Run path / configuration hash | |
| Specialist versions/routes; missing skills or conflicts | |

## Timing

Record timezone-qualified start/end times, active minutes and remote-wait
minutes separately. Do not estimate missing times as measured results.

| Phase | Start / end | Active / wait minutes | Support minutes |
|---|---|---|---|
| Environment/setup | | | |
| Research/story/design | | | |
| Data and SQL validation | | | |
| Ontology binding and graph | | | |
| Agent and publication | | | |
| Acceptance/handoff | | | |

## Usage and cost

Follow [pilot usage tracking](presenter-pilot.md#pilot-usage-and-cost-tracking).
Keep the completed worksheet/report and detailed billing evidence private,
outside immutable generated artifacts. Missing usage is unknown, not zero.

| Measurement | Result / evidence / limitations |
|---|---|
| Accounting window start/end and timezone | |
| Usage worksheet/report revision and private references | |
| Copilot sessions included, child sessions and support coverage | |
| Native pilot-copilot-usage snapshots; completeness status and last accounted time | |
| AI credits consumed; session total or account delta; capture times | |
| Account isolation, cycle resets, unrelated usage and reporting delay | |
| Fabric CU collection choice: collect or skipped; reason/limitations | |
| Fabric capacity/workspace/item/operation filters and metrics capture time | |
| Capacity-billed CU-seconds / CU-hours | |
| Separately billed Spark autoscale CU-seconds / CU-hours | |
| Nonbillable CU-seconds / CU-hours, kept separate | |
| Background/unfinished operations and late-arriving metrics | |
| Estimated value by service/currency; rate, region, source/date and allocation basis | |
| Actual incremental charges, if available; included credits/reservations/shared capacity | |
| Missing metrics and excluded storage/network/licenses/other services | |

Do not present tokens, premium requests or internal model billing multipliers
as AI credits. A consumption allocation estimate is not an invoice, and
account-wide credit deltas are not exact session usage when other activity overlaps.
If Fabric CU collection was skipped, mark its measurement and cost fields
`skipped / unknown`, not zero. Copilot credit tracking remains separate.

## Evidence and result

When the checklist is selected, use pass, fail, blocked, deferred or not assessed. Include exact private
evidence references and distinguish tool-executed checks from owner reports.
Record the private bundle's relative index, SHA-256 manifest and provenance.
List omitted supporting files and dangling historical references; do not make
session storage a required dependency. Preserve originals and separately label
corrections, including the final worksheet/report revision.

| Check | Result | Expected / observed and evidence |
|---|---|---|
| Fresh checkout/conversation; no copied builder state | Not assessed | |
| Presenter supplies brief without writing schema/code | Not assessed | |
| Cited research and approved assumptions/design | Not assessed | |
| Physical row/compute budget and approvals respected | Not assessed | |
| Durable data job and independently verified SQL | Not assessed | |
| Generation-2 definition readback and native bindings | Not assessed | |
| Actual graph properties, keys, edges and multi-edge traversal vs SQL | Not assessed | |
| Agent parent tables AND columns/exclusions read back | Not assessed | |
| Examples validated; manual workaround if needed documented | Not assessed | |
| Approved SQL-only publication and answer sample | Not assessed | |
| Manual ontology attachment and approved second publication | Not assessed | |
| Post-attachment metrics, dimensions, ratios and grounded refusal | Not assessed | |
| Exact publishing wording preserved | Not assessed | |
| Intended-account access confirmed; viewer scope explicit | Not assessed | |
| Runtime sample size/precision/repeatability disclosed | Not assessed | |
| M365 evidence, if separately approved | Not assessed | |
| CLI gates and final handoff truthful | Not assessed | |
| No approval bypass, secrets or production records | Not assessed | |

## Materialized graph handoff

Use the [graph query runbook](graph-query-handoff.md). Keep live identities,
full receipts and continuation tokens in private operational evidence; include
only sanitized references in feedback returned to the repository.

| Required detail | Result / private evidence reference |
|---|---|
| Workspace, ontology and distinct graph model association; definition/materialization version | |
| Query approval, exact GQL/hash, scan/disclosure bounds and expected results | |
| HTTP and primary/additional GQL statuses; typed results and truncation checks | |
| Continuation receipts, local timeout budgets and outstanding/unknown remote outcomes | |
| SQL baseline timestamp, fresh or previously verified; all groups/values compared | |
| Properties/keys/directions and multi-edge traversal checks actually executed | |
| Deferred checks and exact next approval/action; no inferred agent graph execution | |

## Friction and interventions

| Phase | Symptom / sanitized error | Presenter workaround or builder intervention | Documentation/code gap |
|---|---|---|---|
| | | | |

Record ambiguous operations, saved job/operation references and their outcomes.
Do not restart a timed-out create/query to fill this report. Note unsupported
capabilities and whether they stopped the phase.
For SDK evaluations, record the actual summary/steps namespace, collision guard,
SDK/runtime/environment version and interactive-versus-durable outcome.
For open sessions, record the last status time, owner (or unknown) and separately
required shutdown/rerun approval; a completed evaluation cell is not session shutdown.

## Reviewer decision

- Outcome: not assessed (choose accepted, accepted with explicit limitations,
  or blocked).
- Evidence reviewed and gate-status reference:
- Outstanding failures, unknowns and deliberately deferred checks:
- Builder assistance required; could another presenter follow the guide alone?
- Timing against the few-hour goal (measured, not promised):
- Recommended guide/toolkit corrections:
- Exact next action, owner and required approval:

Acceptance of this pilot does not establish full-stack release readiness,
independently measured repeatability or broad end-user access.
