# Limited presenter pilot

Status: pilot kit prepared; no new presenter run or Fabric deployment has been
performed. This is a technical-presenter pilot, not a business-viewer release
or a turnkey deployment promise.

## Objective and scope

Have one presenter other than the original builder use a fresh checkout and a
new Copilot conversation to build a small, second-industry synthetic demo:

**Customer brief -> approved story/design -> data -> ontology/graph -> agent.**

Semantic model, Planning and Fabric app are excluded from this pilot. M365
publication is optional and separately approved. The few-hour goal is something
to measure, not a guaranteed duration. One bounded run is enough for the first
pilot; do not start several deployments in parallel.

The existing-data routes are accepted SQL-only walkthroughs, not proof of
existing-data ontology/graph acceptance. A presenter choosing existing data
must use the separate [existing-data flow](../README.md#existing-data-option)
and agree its scope before execution. Do not mix data modes within a run.

## Roles and prerequisites

The sponsor grants private-repository access, identifies the presenter and
approves the workspace/capacity budget. The presenter owns sign-in, scope
approvals, manual portal steps and final acceptance. Copilot prepares proposals,
executes approved supported operations and preserves evidence. A reviewer
compares outputs with baselines and records where builder assistance was needed.

Before customer-specific work, verify:

| Requirement | Check |
|---|---|
| Repository | Presenter can clone the private repository; record its commit SHA |
| Local tools | Python 3.11+, Git and Azure CLI available; PowerShell examples below |
| Copilot host | Repository instructions and `fabric-demo-companion` can be loaded; required file, shell and web tools available |
| Fabric specialists | Current Spark and SQL endpoint guidance, supported generation-2 ontology authoring/graph guidance, and current data-agent API/docs available |
| Execution tools | SQL Endpoint MCP available; identify the agent runtime route or an operator-run portal route before testing |
| Fabric access | Presenter signs in with their own approved identity; existing workspace, capacity, required previews and item permissions confirmed |
| Boundaries | No production records, credentials in files, copied reference state, unapproved writes or destructive cleanup |

### Prerequisite checklist

Run these read-only checks in two stages. Do not require a target just to check
local tooling, or require optional-phase connections for the core pilot.

Start with the repeatable CLI checks (no generated run required):

```powershell
python -m demo_accelerator check-prereqs
# After choosing a data mode and an existing workspace:
python -m demo_accelerator check-prereqs --data-mode synthetic --workspace "<selected workspace>"
# Optional new sanitized report outside immutable run artifacts:
python -m demo_accelerator check-prereqs --output .demo-runs\prereqs-001.json
```

The command checks local tools, structured Copilot plugin inventory where supported,
Azure account availability and Fabric token acquisition. With `--workspace`, it
also checks workspace visibility and active assigned capacity through Azure
CLI/REST, using the existing adapter's host validation and skill header.
Load the current Spark skill first for synthetic target checks, or OneLake
guidance for existing mode. No general Fabric MCP is required.
It never starts sign-in, installs software, writes to Fabric or changes gates.
Exit code 1 means at least one check is blocked; 0 means no CLI blocker, **not**
that all prerequisites passed. Pending host/MCP/permission checks remain explicit.
Each subprocess has a 60-second timeout; workspace discovery can require multiple
paginated calls. Reports are timestamped, do not overwrite existing files and
contain no usernames, tenant/resource IDs, tokens or raw command output.

Use `--data-mode existing-lakehouse` for that path. Add `--semantic-model`, `--app`
or `--fabriciq` only when those phases/services are needed; FabricIQ is Power BI
consumption, not a required data-agent authoring surface. Copilot completes the
pending checks below independently using the current host's tools; the CLI does
not authenticate to MCPs. Present the sanitized CLI report alongside dated
host-check results with the same statuses, affected phase and actionable blocker.

| Stage | Check | Evidence |
|---|---|---|
| Before discovery | Installed/enabled Fabric plugins and discoverable specialist skills | Plugin versions and successful skill loading; inspect actual capabilities, especially generation-2 ontology authoring, not just names |
| Before discovery | Local tools and Copilot host | Python/Git/Azure CLI versions, accelerator CLI availability, repository instructions and required file/shell/web tools |
| Before discovery | Authentication and MCP availability | Current Azure account/tenant and Fabric token acquisition without displaying the token; discover required MCP tools. Tool discovery alone does not prove sign-in |
| After data-mode/target selection | Azure CLI/REST target access | Permission-checked workspace discovery/readback, assigned capacity and its state; record required feature availability as verified or operator-attested |
| After data-mode/target selection | SQL Endpoint MCP | Identity-only query against the selected endpoint: `SELECT DB_NAME() AS database_name, USER_NAME() AS database_user, SUSER_SNAME() AS execution_login;`. Verify endpoint/database and actual identity; do not read source records |
| After data-mode/target selection | FabricIQ MCP, when needed | Authenticated artifact discovery using a relevant search term; this proves discovery access, not data-agent authoring/publication or access to every artifact |
| After data-mode/target selection | Power BI modeling MCP, only for a requested semantic-model phase | Inspect connections and verify authenticated read access to the selected workspace/model. No connections is unverified, not proof of failed authentication; no selected model means defer the check |
| Existing-data mode, before assessment | Effective source-read-only permissions | Separate owner evidence for every execution identity, including delegated owners; SQL identity or an admin connection does not prove read-only access. No write probe. Write-authority holders may proceed only with `existing_data.allow_source_write_authority`, a recorded warning and "write authority present" attestation. Individual table shortcuts outside `deployment.schema` need `existing_data.table_shortcut_schemas`. Same-lakehouse shortcut targets need `use_existing_lakehouse` and a recorded warning. Direct tables (`existing_data.direct_tables`, requires `use_existing_lakehouse`) skip shortcuts: each table sets its own existing `schema` (not `deployment.schema`), no shortcut schemas are allowed, existence is operator-attested, a prominent warning is recorded, and the tooling stays reads-only. |

Present a dated report with **passed, blocked, unverified or not applicable** for
each check, its evidence, affected phase and remaining owner decision. Distinguish
machine results from owner attestations. Availability is not authentication, and
authentication is not permission. Azure CLI and each MCP can use different
identities; test them independently rather than assuming shared sign-in.

Use Azure CLI/REST for control-plane checks; the general Fabric MCP is not a
prerequisite. Load the owning skill before calls and include its attribution
header. Optional ODBC/app tooling is checked only if that route is selected.
Do not initiate sign-in, install software, refresh models, run notebooks, or
substitute unsupported execution routes automatically. Report a blocker and
stop only the affected phase; retain the existing approval gates.

Keep reports outside immutable generated artifacts. For this prerequisite flow,
record identity-match outcomes rather than usernames, and omit tenant/resource IDs,
tokens and raw authentication/query output from saved reports. Do not copy
identity-bearing MCP responses into them; host chat/authentication caches have
their own retention outside these reports. This does not change the separately
approved existing-data SQL runner's identity-bearing plans/receipts.
Recheck after identity, target, plugin or connection changes
and before the affected phase; a previous pilot's results are not reusable
prerequisite approval. This is a hybrid CLI/Copilot checklist, not automatic MCP
verification or a gate-completion adapter.

Load current specialists before their phases. A skill name alone does not prove
API support. Some installations expose only legacy V1 ontology authoring:
that is not a substitute for generation-2 TMDL. If the required specialist is
missing or conflicts with the selected route, record a blocker and stop that
phase. The sponsor may separately approve a reviewed public-API-assisted route
using the documented `/ontologies` endpoints and current definition format.
Do not silently reuse the original builder's scripts, install plugins or switch
to legacy JSON/Ontology Agent.

See the [ontology REST operations](https://learn.microsoft.com/en-us/rest/api/fabric/ontology/items),
[new ontology definition](https://learn.microsoft.com/en-us/rest/api/fabric/articles/item-management/definitions/ontology-definition)
and [graph query API](https://learn.microsoft.com/en-us/fabric/graph/gql-query-api).
Every Fabric REST call, including polls, needs its owning skill's
`x-ms-fabric-skill` header. Never forward credentials through redirects or
outside validated API hosts. Stop on interactive authentication gates.

## Start from a clean presenter environment

Clone the repository through the presenter's own GitHub account:

```powershell
gh repo clone jstatic29/vibecode-generalized
Set-Location vibecode-generalized
git rev-parse HEAD
python --version
az version
python -m demo_accelerator --help
```

Local generation needs no dependency installation. Only install optional SQL
dependencies if the explicitly chosen ODBC route needs them; that route also
requires ODBC Driver 18. Do not copy `.demo-runs`, credentials, generated
envelopes, dependencies or runtime state from the reference builder.

Open a new Copilot conversation rooted in this checkout and paste:

> Use fabric-demo-companion and the presenter pilot guide. Read README.md,
> AGENTS.md and docs/flexible-proposals.md first. Before generation, ask me to
> choose between synthetic data and eligible existing data; do not make the
> choice for me. Explain that synthetic data is generated for the demo, while
> the existing-data path uses approved individual Lakehouse or Warehouse table
> shortcuts, verified source read-only permissions, and bounded metadata and
> aggregate assessment. Explain that the synthetic pilot covers ontology/graph
> and agent, while the existing-data walkthrough is accepted only for its
> SQL-only scope. Follow the selected path and do not mix modes in a run.
>
> Follow the presenter guide's prerequisite checklist before execution. Check
> tools/plugins/Azure access with `python -m demo_accelerator check-prereqs` and
> complete its pending skill and MCP checks in Chat. After I select the data path and
> targets, verify authentication and target access independently for Azure CLI
> and each required MCP. Report passed, blocked, unverified and not-applicable
> checks, and stop only the affected phase. Do not initiate sign-in, install
> software or switch execution routes without approval. Keep saved prerequisite
> reports free of usernames, tenant/resource IDs, tokens and raw authentication
> output; record identity-match results instead.
>
> Start a second-industry demo from my public website, audience and high-level
> source descriptions. Ask for missing inputs and verify required skills/tools
> before writes. Research public pages, cite evidence and propose 2-3 use cases.
> For synthetic data, recommend a small deterministic model for my selection;
> for existing data, use the approved readiness assessment to inform the model.
> Do not assume a schema or relabel the finance/healthcare scenario. Exclude
> semantic model, Planning and Fabric app from this pilot. Keep explicit approval
> gates, use durable notebook jobs when applicable, preserve evidence and stop
> at unsupported operations.
> Do not deploy yet.

Supply a real public website, audience, source descriptions, the approved
workspace and an intended demo-duration/data budget. These describe context,
not permission to ingest customer records or proof of their internal systems.
The presenter should not need to author a schema or generator code.

## Preparation and execution

Copilot can prepare the intake with the CLI from the repository root:

```powershell
python -m demo_accelerator init --output pilot-intake.json
# Copilot fills the brief, research and user-selected proposal.
# Set features.app, features.semantic_model and features.planning to false.
python -m demo_accelerator plan pilot-intake.json
# After local review, use a NEW run directory:
python -m demo_accelerator generate pilot-intake.json --run-dir .demo-runs\presenter-pilot-001
python -m demo_accelerator status --run-dir .demo-runs\presenter-pilot-001
```

These are local preparation commands, not deployment approval. Do not execute
them with an incomplete or unselected proposal. Read the generated `OPERATOR.md`.
Keep generated artifacts immutable; put operational evidence in a sibling
folder such as `.demo-runs\presenter-pilot-001-operations`.

| Phase | Exit evidence and manual checkpoint |
|---|---|
| Readiness | Tool/identity/workspace checks, baseline commit, agreed exclusions; record unsupported surfaces before a write |
| Story/design | Cited research, selected scenario, approved assumptions/model and bounded physical rows/compute; no fixed table quota |
| Data | Approved durable notebook job, saved job ID, successful assertions and independent SQL counts/metrics; no long-running interactive Livy |
| Ontology | Reviewed generation-2 definition, stable lineage, friendly names/labels/rules, physical joins and business mappings; export/diff/readback |
| Native binding/graph | Operator checks every property and graph eligibility; separately approved materialization and real bounded graph queries compared with SQL |
| SQL-only agent | Exact selected parent tables AND columns, relevant facts/dimensions, instructions and SQL-validated examples; validator readback |
| Published agent | Approved Preview publication and one initial health ask, then an explicitly approved small analytical sample against SQL |
| Ontology attachment | Operator attaches ontology through portal, separately approved second publication, bounded post-attachment sample with semantic/refusal checks |
| Handoff | Evidence, links, metrics/date caveats, owner reports versus machine checks, deferred/failed items and exact next action |

Preserve the selected [agent sequence and publishing wording](../.github/skills/fabric-demo-companion/references/ontology-and-agent.md).
For the graph checkpoint, follow the
[materialized graph query handoff](graph-query-handoff.md): discover the graph
model separately from the ontology, execute approved GQL through the beta
Graph Query API, preserve continuation/error receipts and reconcile typed
results with SQL. A data-agent answer is not a substitute. The runbook includes
reference queries and recovery behavior without requiring private builder scripts.
Example re-saving and source-column reselection are observed workarounds, not
universal requirements or fixes for every error. Recheck current support; never
hide validation failures. M365 publication/access is a separate checkpoint.

Read the [second-industry pilot findings](second-industry-pilot.md) before
repeating the exercise. [Native binding inspection](ontology-bindings.md) remains
mandatory after final writes; source-column repair is conditional on unresolved
mappings. Optional [SDK evaluation](data-agent-evaluation.md) needs actual-namespace
collision checks, approved result-table writes and a published Fabric Environment
with a pinned SDK for notebook execution;
interactive success is not a durable-job benchmark.

Use the CLI's actual gate requirements:

```powershell
python -m demo_accelerator evidence-template --run-dir .demo-runs\presenter-pilot-001 --gate fabric-iq
```

Fill required evidence truthfully and obtain approval before the documented
`complete` command. This checklist does not replace gate
evidence or waive failed checks. Keep owner scope decisions explicit.
The final rehearsal gate still has its own requirements; do not call the whole
run `demo_ready` merely because this limited IQ pilot is accepted.

Keep the final evidence somewhere private outside Copilot's session storage,
in a new sibling operational package, not inside the immutable generated run.
Use relative paths, a source-reference index and SHA-256 manifest. Preserve
historical reports/readbacks unchanged; label later corrections and omissions.
Include the pending gate status and
outstanding job/session owner/status/required approval. If ownership was not
recorded, say so and assign it before further execution. Do not copy credentials,
native conversation events or unrelated scripts. An ignored folder is not an
access control boundary; retain private evidence locally or in an approved
private store, and return only sanitized findings to Git.

## Recovery and support

Stop for missing permissions/skills, throttling, invalid examples, unexpected
source identity, baseline mismatch or ambiguous writes. Save request intent,
operation/job ID, response and uncertainty. A local timeout is not remote
cancellation; poll the saved operation/continuation when supported. No blind
create/query retries, state deletion, blanket resets or capacity resizing.

Escalate with the exact phase, sanitized error, saved operation reference,
expected/observed result and last successful checkpoint. Never include tokens,
secrets or raw customer records. `.gitignore` is not a security boundary.
Record every builder intervention: fixing an instruction is useful
feedback; silently copying a private execution script defeats the trial.

## Acceptance and feedback

Accept the scoped pilot only when a different presenter demonstrates the
second-industry flow with traceable data/SQL/graph/agent evidence, understood
manual checkpoints and no approval/security bypass. Graph execution must be
proven independently; agent SQL accuracy alone is insufficient. Report sample
size, precision, missing/duplicate groups and repeatability honestly.

Use **accepted**, **accepted with explicit limitations**, or **blocked**;
do not turn unknowns into passes. Record setup, active work, remote wait and
support time separately. A single supported run does not prove turnkey
automation, general availability or a full-stack release.

## Sponsor's launch checklist

Choose one presenter and a second-industry customer context, share this guide
and the private repo at the recorded commit, confirm their prerequisites, then
let them start from the prompt above. Do not supply this conversation as a
hidden prerequisite. Use [the finance reference](finance-reference.md) to
explain evidence quality, not as the new customer's schema or deployment state.
