# Fabric customer demo accelerator

A guided, checkpointed starting point for customer-specific Microsoft Fabric IQ
demos: **see a problem -> explore relationships -> ask a grounded question -> record a response**.
Derived from the lessons of a successful synthetic healthcare demo, without its
customer data, workspace identifiers, deployment state or credentials.

## Customer-led, not industry-template-led

Start with a **customer website, audience and high-level existing-source descriptions**.
Copilot researches the context and suggests use cases and a synthetic data design,
or an opt-in, read-only assessment of existing lakehouse tables through shortcuts.
The presenter selects/revises the recommendation and approves the story and schema
before synthetic Fabric deployment. Existing mode first obtains separate approval
for its dedicated destination and read-only assessment.

There is **no industry allowlist and no fixed table count** in the default intake.
An approved model can have 10, 25 or another justified number of Delta tables.
Scope guardrails bound physical rows, staging copies and reviewed complexity, not
an arbitrary quota. Healthcare/manufacturing scenarios remain opt-in regression
examples, not the only supported industries.

Read [Flexible proposals](docs/flexible-proposals.md) for the discovery workflow,
supported declarative recipes and approval contract.

## Companion skill

The repository-local
[fabric-demo-companion](.github/skills/fabric-demo-companion/SKILL.md) skill
captures the guided workflow and lessons learned, alongside the installed Fabric
specialist skills. Ask Copilot to "use fabric-demo-companion to build or resume
this demo." It provides phase routing, manual checkpoints, evidence/recovery
guidance and an operational evidence template; it does not install dependencies
or add deployment adapters. See
[GitHub's skill discovery documentation](https://docs.github.com/en/copilot/concepts/customizations/agent-skills)
for supported hosts. Host discovery/reload may be needed after adding a skill;
the file can also be read directly. No personal/global installation is performed.

Version 0.2.0 preserves validated practices separately from observed workarounds
and owner attestations. It includes the lakehouse-first, two-publication agent
flow and the current post-ontology acceptance handoff; live IDs remain in private
run evidence, not in the portable skill.

## Status: working foundation, not a turnkey end-to-end deployer

| Capability | Current implementation |
|---|---|
| Customer brief without preselected industry/schema | Implemented |
| Website research and use-case recommendations | Copilot/operator-assisted in Chat; no embedded LLM/crawler |
| Flexible proposed schema, grains, sources, references and metrics | Implemented, validated declarative recipes |
| Deterministic local previews and exact expected answers | Implemented |
| Existing data through manual table shortcuts | Lakehouse-backed and Warehouse-backed routes complete for the operator-accepted SQL-only walkthrough scope; see route acceptance below |
| Raw JSON -> bronze -> silver -> gold notebook | Generated from the proposal; finance reference and second-industry pilot data stages verified within documented limits |
| Durable notebook deployment/job monitoring | Finance reference and pilot data jobs completed, including async-create recovery; SDK evaluation's durable path remains unverified |
| Approval gates, artifact integrity and evidence | Implemented |
| Pilot usage accounting | Read-only native Copilot session credit capture; optional operator-supplied Fabric CU summaries and sourced-rate allocation estimates; no billing-system collection |
| Ontology and graph | Dynamic contracts/runbook; one specialist-assisted six-entity finance projection live-verified after native binding repair |
| Data agent | Finance data-to-IQ walkthrough accepted and IQ gate closed with SQL, ontology, graph and published-agent evidence; retained scope limitations documented in the companion |
| Rayfin app | Dynamic contracts/runbook; specialist-assisted deployment and live acceptance pending |
| Optional semantic model and Fabric Planning | Dynamic contracts and gates; specialist-assisted implementation |
| Few-hour runtime target | Design goal, not benchmarked |

Generated contracts are **not deployed features**. A full accelerator release still
needs concrete specialist deployment adapters and live reference/rehearsal runs.
The project-finance data-stage reference reconciled all 16 Delta table counts,
headline totals and selected-quarter project rankings through the SQL endpoint,
with additional allocation, invoice, calendar and reference checks. Its focused
six-entity ontology/graph also reconciled node/edge counts, sampled properties,
key uniqueness, financial totals, Q3 project aggregates and an actual two-edge
invoice traversal against SQL. Native portal property reselection was required
to repair lakehouse bindings; exported ontology key types and materialized graph
key types differ, as documented in [Flexible proposals](docs/flexible-proposals.md).
The selected ontology flow uses the dedicated `/ontologies` API, not Ontology
Agent. After the final API write, the operator opens each entity's **Bind data ->
Properties**, inspects all mappings and graph eligibility, and repairs only
unresolved **Source column** mappings from its already bound lakehouse table.
The [native binding handoff](docs/ontology-bindings.md) records the later
eight-annotation pilot observation without claiming a universal binding fix.
The [materialized graph query handoff](docs/graph-query-handoff.md) documents
direct GQL execution through the beta Graph Query API, target discovery,
authentication, continuation/error handling and SQL reconciliation evidence.
It is a portable runbook, not an automatic query adapter or an agent invocation.
See [second-industry pilot findings](docs/second-industry-pilot.md) for what the
environmental-services pilot verified, the incorporated recovery/evaluation
safeguards, and the still-pending independent-presenter, graph and IQ acceptance.
This is not live verification of other scenarios, DAX, agents or apps, nor a
completed full-stack reference or second-presenter run.
New industries do not require new Python code when their schemas fit the supported
recipes. Richer correlations or transformations do require tested extensions; the
engine fails explicitly rather than substituting a healthcare pattern.

## Existing-data route acceptance

**Operator-accepted complete for the SQL-only walkthrough scope (2026-11-10):**
both routes use manually created table shortcuts in a new dedicated demo
Lakehouse. Names below describe source -> destination, not a copy or migration.

| Route | Completed walkthrough evidence |
|---|---|
| Existing Lakehouse -> demo Lakehouse shortcuts | Destination setup, exact shortcut inventory, accepted read-only assessment/story/design and SQL-only agent; headline totals, negative supplied Profit and supplier-attribution refusal passed in published MCP and operator-supplied M365 samples |
| Existing Warehouse -> demo Lakehouse shortcuts | Destination setup, exact shortcut inventory, accepted read-only assessment/story/design and SQL-only agent; operator-supplied headline and Customer Category amounts/counts match independently verified SQL |

This closes these two bounded walkthroughs, not the full Fabric IQ gate or
accelerator release. The operator stopped further question checks; unexecuted
calendar trends and other runtime samples are deferred, not passed. Warehouse
sample percentages differ from correctly rounded SQL by 0.000001 percentage
points, within the recorded tolerance. SQL baseline availability does not prove
every corresponding runtime answer.

Ontology/graph remain paused. Repeatability, second-viewer access and the
Warehouse agent's reported admin-account discovery/publication issue remain
unverified. API publication readback does not establish visibility in another
account or M365; retain a manual portal publication/access checkpoint when
needed, without claiming manual publication is universally required. Source
read-only permissions remain owner attestations, separate from machine inventory.
Private run evidence preserves provenance and limitations; no CLI gate or
immutable generated artifact was changed to obtain this route-level closure.
Optional app, semantic model and Planning are not included. Full release still
requires the live-reference and second-presenter evidence described above.

## Quick start (PowerShell)

For a first independent presenter, start with the
[limited presenter pilot](docs/presenter-pilot.md). It includes prerequisites,
a fresh-conversation starting prompt, explicit manual checkpoints and a
[feedback template](docs/pilot-report-template.md). The
[sanitized finance reference](docs/finance-reference.md) illustrates evidence
quality without distributing live resource identities or private run state.
The pilot covers data through Fabric IQ; semantic model, Planning and app are
excluded. Preparing this kit does not establish a successful second-presenter run.
The guide also covers [pilot usage and cost tracking](docs/presenter-pilot.md#pilot-usage-and-cost-tracking):
`pilot-copilot-usage` reads native session credits without a model call;
`pilot-usage-template` and `pilot-usage-report` preserve private measurement
provenance, distinguish unknown usage from zero and keep credits separate from
capacity/Autoscale Spark CU consumption. They do not retrieve billing data.

Python 3.11+ is sufficient for local preparation, with no third-party runtime packages.
Run commands from this repository's root. Optional installation:
`python -m pip install -e .` exposes `fabric-demo`.

Run `python -m demo_accelerator check-prereqs` for read-only tool/plugin/Azure
checks and an explicit list of pending Copilot skill/MCP checks. After target
selection, add `--workspace "<selected workspace>" --data-mode synthetic` (or
`existing-lakehouse`). Optional `--output` writes a new sanitized JSON report.
No sign-in, installation or Fabric mutation is initiated; exit code 0 does not
mean MCP authentication or all prerequisites passed. See the
[hybrid prerequisite checklist](docs/presenter-pilot.md#prerequisite-checklist).

```powershell
python -m demo_accelerator init --output intake.json
# Edit customer URL, audience, source descriptions, optional features and scope.
python -m demo_accelerator plan intake.json
```

With `proposal: null`, `plan` returns Copilot's **research and recommendation brief**:
read the site, cite findings, suggest 2-3 audience-relevant use cases, recommend a
synthetic schema and ask the user to select/approve. A website is context, not a
source of customer records or proof of internal systems.

After selection, put the proposed design in intake.proposal, record research
citations/notes and confirm industry with the presenter. Copilot prepares this
configuration; the presenter need not author generator code.

```powershell
python -m demo_accelerator plan intake.json
python -m demo_accelerator generate intake.json --run-dir .demo-runs\customer-001
python -m demo_accelerator status --run-dir .demo-runs\customer-001
```

`plan` now reports the actual schema size and physical-row budget. `generate`
creates local previews and immutable work packages, never Fabric resources.
`init` never overwrites a file; `generate` requires a new run directory. Changing
an artifact invalidates the run: change intake and obtain new approvals.

For a **fictional worked example** with claims, policies, adjuster teams and payments:

```powershell
python -m demo_accelerator plan examples\insurance-claims.json
python -m demo_accelerator generate examples\insurance-claims.json --run-dir .demo-runs\claims-example
```

This example has 10 Delta tables because of its proposed design, not a 10-table
rule. It is not researched or approved for a customer. It remains at the story gate.

`examples\project-finance.json` is another fictional worked example: a contiguous
calendar, project/category/month budgets, exactly allocated actual postings and
consistent invoice balances. It includes grain-aware cost variance and ratios,
an optional semantic model and app, but no Planning. Its 16-table design has
14,701 physical rows including raw/staging copies and governance. It makes no
claims about a customer's finance systems or performance.

Legacy fixture generation remains available explicitly:

```powershell
python -m demo_accelerator init --scenario healthcare-access --output legacy-intake.json
```

## Inputs and optional features

| Input | Purpose |
|---|---|
| `customer` | Name and public HTTPS website |
| `audience` | Roles, priorities and decisions to demonstrate |
| `sources` | High-level existing systems/data, no credentials or real records |
| `scope` | Fixed date window/seed, per-table rows and total physical-row budget |
| `features` | App, semantic model and Planning options |
| `deployment` | Approved existing workspace, lakehouse and fresh `demo_` schema |
| `research` | Public citations, inference caveats and industry confirmation |
| `proposal` | Selected use case, rationale, decision, assumptions, tables and metrics |
| `data_mode` | Optional version-2 choice: `synthetic` (default) or `existing-lakehouse` |
| `existing_data` | Existing mode only: individual shortcut aliases and business purposes |

### Existing-data option

Synthetic remains the default; old intake/run hashes are unchanged. Existing mode
by default uses a **new accelerator-created demo lakehouse** in an approved existing
workspace. Set `existing_data.use_existing_lakehouse: true` to reuse an approved
existing lakehouse instead: `setup-lakehouse` then never creates it, fails if it is
missing or ambiguous, returns a warning, and inventories only the approved schema's
shortcuts. The operator manually creates individual **OneLake table shortcuts** to
selected existing tables in the destination, then Copilot assesses only approved
metadata and bounded aggregates. It never generates synthetic substitutes or writes to sources.

**Existing-lakehouse warning:** other tables, shortcuts and permissions in a reused
lakehouse are outside this run and not assessed. Confirm it is schema-enabled, add
shortcuts only under the approved schema, and never write, alter or delete existing
objects. Approvals, effective source-read-only verification for every execution
identity, bounded assessment and disclosure limits all still apply.

**Table names:** existing-data aliases keep the original source names (spaces and
capitals allowed, e.g. `Stock Item`); SQL always quotes them. **Schema-level shortcuts**
are supported when the operator lists them in `existing_data.schema_shortcuts` and tags
each approved table with its `schema`: `inspect-shortcuts` then binds each approved table
to `<source schema path>/<table>` and ignores unlisted schemas. Table existence and
read-only permissions are **not** machine-verified through a schema shortcut; the
assessment SQL (per-table metadata) and owner attestation must confirm them, and the
evidence still needs `read_only_verified` for every approved table.
**Shortcuts alone do not ensure read-only access.** Source owners must verify
effective read-only permissions for every execution identity, including delegated
SQL/Direct Lake item owners. Writes through a shortcut can affect its target.
If source read-only access cannot be established, stop; do not try a test write. The only
exception is an explicit intake opt-in, `existing_data.allow_source_write_authority: true`,
for an operator who holds write authority and accepts responsibility: the run proceeds with a
prominent warning, each binding is attested `read_only_verified: false` +
`write_authority_present: true` (never as read-only verified), the check is
`source_access_reviewed`, and the evidence records "write authority present, reads-only
enforced by tooling". Tooling stays read-only (SELECT-only guards, no write probe, no writes
through shortcut paths). Default behavior still stops.

Individual table shortcuts may also live in other schemas (any name) declared in `existing_data.table_shortcut_schemas`; set each table's `schema` to match. Only `deployment.schema` must be a `demo_` name. `plan` and each run's `OPERATOR.md` (section 0) print an `access_plan` summary of the chosen outputs, source access, permission and assessment route for the operator to confirm. Direct tables (`existing_data.direct_tables`, requires `use_existing_lakehouse`) skip shortcuts: each table sets its own existing `schema` (not `deployment.schema`), no shortcut schemas are allowed, existence is operator-attested, a prominent warning is recorded, and the tooling stays reads-only.

Same-lakehouse sources: with `existing_data.use_existing_lakehouse`, shortcuts may target the same lakehouse (never `deployment.schema` or a listed shortcut schema); a recorded warning says source and demo lakehouse are the same item, source stays read-only through tooling, and the accelerator writes only to `deployment.schema`. Acknowledge it in the shortcuts approval note.
See [OneLake shortcuts and security](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts).

```powershell
python -m demo_accelerator init --data-mode existing-lakehouse --output existing-intake.json
# Copilot researches/gets use-case selection and fills research, target and table aliases.
python -m demo_accelerator plan existing-intake.json
python -m demo_accelerator generate existing-intake.json --run-dir .demo-runs\existing-001
python -m demo_accelerator approve --run-dir .demo-runs\existing-001 --gate lakehouse-setup --note "Approved creation of this new dedicated demo lakehouse"
python -m demo_accelerator setup-lakehouse --run-dir .demo-runs\existing-001
# STOP: operator creates individual table shortcuts in the returned lakehouse's demo_ schema.
python -m demo_accelerator approve --run-dir .demo-runs\existing-001 --gate source-tables --note "Manual shortcuts ready for inventory and source-permission review"
python -m demo_accelerator inspect-shortcuts --run-dir .demo-runs\existing-001
python -m demo_accelerator evidence-template --run-dir .demo-runs\existing-001 --gate source-tables
```

In the new intake, keep `proposal: null` and fill, for example:

```json
"existing_data": {
  "tables": [
    {"name": "orders", "purpose": "Order fulfillment measures"},
    {"name": "customers", "purpose": "Approved customer segment relationships"}
  ]
},
"scope": {
  "max_query_seconds": 60,
  "max_result_rows": 100,
  "baseline_max_age_hours": 24
}
```

These are alias/purpose examples, not customer data or an imposed schema. Copilot
helps select the tables; the presenter need not define generators or column schemas.
`inspect-shortcuts` reads the paginated inventory, rejects missing/extra aliases,
unsupported/external targets and wrong destination paths, and persists the actual
OneLake target identities. Only individual internal OneLake table shortcuts are
supported; whole-schema shortcuts are not part of this flow.

Save the evidence template outside the run, fill the exact targets and
`inventory_sha256` from inventory readback plus owner permission/SQL-visibility
evidence, then `complete --gate source-tables --evidence <file>`. Inventory readback
does **not** prove effective ACLs; permission verification remains an explicit
owner attestation, without a write probe.

Next approve `data-readiness` **before** reads; use its evidence template to record
actual columns/types, grains, key/null/duplicate/orphan findings, relationships,
date coverage/roles, units, sensitivity, metric mappings and timestamped aggregate
baselines. Agree scan/partition/time-window budgets; result limits alone do not
bound scanned data. No raw record previews/exports, `SELECT *`, source maintenance,
automatic copies, metadata edits through shortcuts or automatic cleanup.
The CLI checks baseline age on readiness completion; ongoing freshness, source
drift and permission checks before publication/rehearsal are specialist checkpoints,
not an automatic monitor. Baselines are observations, not synthetic expected values.

For repeatable assessment, use **two approval packages**, not a new prompt for
each query: (1) approved-alias metadata discovery, then (2) one scenario-focused
plan covering selected keys/relationships, date/quality checks and metric
baselines, with exact queries and scan/disclosure limits. Execute approved
packages automatically; stop for failures or new scope, and obtain fresh approval
for plan changes. Explicitly exclude tables outside the story rather than fully
profiling everything. Present one consolidated readiness report for acceptance.
The existing shortcut/readiness and downstream approval gates remain unchanged.

SQL is the default. Submitted Spark notebooks are an optional specialist-assisted
route only when Delta-specific/distributed or complex checks justify startup and
capacity costs; there is no notebook assessment adapter today. They require
reviewed code, read-only runtime identities, approved scope and durable job IDs,
never long-running interactive Livy or unapproved source copies/persisted caches.
Notebook success does not replace SQL endpoint/agent-access checks. See the
companion's [assessment flow and execution guidance](.github/skills/fabric-demo-companion/references/discovery-and-data.md#two-package-assessment-flow).

#### Optional timeout-controlled SQL runner

The specialist SQL MCP remains the default execution surface. When it cannot
enforce the approved timeout, the operator can explicitly opt into this toolkit's
ODBC runner instead; this is not an automatic fallback or a change to the installed
specialist skill. It preserves existing run hashes and completed gates. Requires
Microsoft ODBC Driver 18 for SQL Server and the optional `.[sql]` Python extra
(`python -m pip install -e ".[sql]"` only if missing). Normal local generation/tests
still need no dependencies. Authentication uses the current Azure CLI profile;
set `AZURE_CONFIG_DIR` to the approved isolated profile before execution.
Interactive sign-in is never bypassed.

```powershell
# After shortcuts completion: identity-only, no source metadata/records/aggregates.
python -m demo_accelerator sql-preflight --run-dir .demo-runs\existing-001 --expected-login reader@example.com
# Copilot prepares an assessment plan OUTSIDE the immutable generated artifacts.
python -m demo_accelerator sql-plan --run-dir .demo-runs\existing-001 --plan assessment-plan.json
# STOP for operator approval of both the gate and this exact plan.
python -m demo_accelerator approve --run-dir .demo-runs\existing-001 --gate data-readiness --note "Approved reviewed metadata/aggregate scope"
python -m demo_accelerator approve-sql-plan --run-dir .demo-runs\existing-001 --plan assessment-plan.json --note "Approved exact queries, scan budget and disclosure"
python -m demo_accelerator run-sql-plan --run-dir .demo-runs\existing-001 --plan assessment-plan.json
```

`sql-plan` validates/previews locally; it does not approve or execute anything.
The JSON plan has `version: 1`, the run's `config_hash`, accepted
`inventory_sha256`, `expected_login` and a nonempty `queries` array. Each query has
an `id`, approved `table` alias, `kind`, owner-reviewed `scan_budget` and `disclosure`.
`kind: "columns"` returns only catalog column metadata. `kind: "aggregate"` uses
`measures`, for example `{"name":"total","function":"sum","column":"Total Amount"}`,
and optional `filters`, for example
`{"column":"Invoice Date Key","op":">=","value":"2016-01-01"}`.
Supported functions are `count_rows` (omit column), `count_distinct`, `null_count`,
`sum`, `min`, `max`; comparisons are `=`, `<>`, `>`, `>=`, `<`, `<=`, ANDed together.
All filters use bound parameters; identifiers are quoted and columns checked
against live metadata. SUM is numeric-only; MIN/MAX are numeric/date/time-only.

`kind: "relationship"` accepts a `relationship` object with child `column`,
approved `parent_table` and `parent_column`. It returns only full-table child/
parent counts, null-key counts, nonnull orphan count and distinct parent-key
count using fixed EXISTS checks. Both columns are live-checked for matching
SQL types. Duplicate parents do not multiply children. No measures or filters
are accepted for this kind; include both tables' scan costs in plan approval.

Text-backed sources can opt into explicit per-query `conversions`, for example
`{"column":"Profit","type":"decimal","allow_null":false}`. Supported mappings
are `decimal` (decimal(28,6), rejects more than six fractional digits rather than
rounding), `integer` (bigint), and `iso_date` (trimmed canonical YYYY-MM-DD only).
There is no locale guessing, separator removal or default-to-zero.
`iso_timestamp_date` can instead explicitly map
`YYYY-MM-DDT00:00:00[.ffffff]` date keys to dates: at most six fractional digits,
midnight only, no timezone suffix or alternative separator. Nonmidnight values
fail rather than silently losing time. Before an
aggregate, full-table count-only checks detect invalid/blank text and disallowed
nulls, even outside the filtered period; any failure stops the package. A separate
`kind: "conversion"` query returns the same counts and stops on failed quality.
Conversions require live text columns and explicit null policy. Repeated checks
add full-history scans that must be included in approval.

`odbc_midnight_date` explicitly accepts only
`YYYY-MM-DD 00:00:00.0000000`: a space separator and seven zero fractional digits.
The date prefix must round-trip canonically; any nonzero time/fraction fails.
It never rounds a seventh fractional digit through datetime2(6).

For unresolved text date encoding, `kind: "date_formats"` with a `date_columns`
list returns counts of parser acceptance for six fixed styles (23, 126, 121,
101, 103, 112), null counts, length bounds and separator/leading-quote counts.
It returns no date strings and chooses no mapping. Parser acceptance can overlap
and does not prove semantic correctness or remove the need for conversion approval.

Aggregates optionally accept up to three `group_by` entries, for example
`{"column":"Invoice Date Key","name":"month","date_part":"month"}`.
Only calendar `year`/`month` extraction from a date type is supported.
Groups are ordered and bounded by the run's result cap; overflow fails, not a
silently truncated top-N. One optional `join` uses the relationship object shape
above and a LEFT JOIN to preserve null child keys. Before execution, a full-table
guard checks matching raw key types, unique nonnull parent keys and no nonnull
orphans. Parent groups use `"source":"parent"`; base groups default to `"base"`.
No converted-key joins or inferred relationships are provided.

Single-row aggregate/relationship queries can add `checks`, for example
`{"column":"null_key","equals":0}` or
`{"column":"row_count","equals_column":"distinct_key"}`. Failed checks preserve
the finding and stop remaining queries. The `ratio_of_sums` measure takes
`numerator` and `denominator` column names and computes
`100 * SUM(numerator) / NULLIF(SUM(denominator), 0)` using explicit decimals;
an overflowing sum fails rather than falling back. Reconcile this SQL percentage
locally from exact sum outputs, never averages of row ratios. These separate reads are not a
transactionally consistent source snapshot; concurrent source drift remains a
readiness/publication limitation.

There is **no arbitrary SQL, raw-row selection, general joins, arbitrary expressions,
DDL/DML or automatic profiling**. Unsupported assessments (including business-grain
and fiscal semantic checks) remain specialist work; this runner cannot by itself complete
data-readiness. Scan budgets are reviewed scope, not an engine-enforced byte/row
scan quota; filters and result caps do not guarantee partition pruning.

The runner validates the live endpoint host/destination, rechecks shortcut target
drift, verifies login/database before each query, applies the run's ODBC command
timeout per statement and rejects result overflow instead of silently truncating.
Approval is bound to the exact plan hash and retained as integrity-checked evidence.
It persists request intent/results/failures separately, never credentials. Decimal
results are exact strings, not binary floats. Source ACLs/delegation still require
owner verification. Timeouts request driver cancellation, **not proof of remote
termination**; no automatic retry, session kill or automatic gate completion.

Live observation on 2026-11-09: the isolated read-only assessment identity
connected successfully with a configured 60-second ODBC command timeout; an
approved metadata-only plan automatically returned columns/types/nullability
for all 14 shortcuts in one Lakehouse walkthrough. This is not a fixed table
count. It verifies connection and metadata execution, not aggregate baselines,
remote timeout cancellation, Warehouse-source behavior or completed readiness.
SQL MCP authentication was independent of the Azure CLI profile; verify the
actual SQL session identity rather than assuming either sign-in switches both.

The existing-data gate order is:

**lakehouse-setup -> source-tables -> data-readiness -> story -> design -> fabric-iq ->
optional semantic-model -> optional planning -> optional app -> rehearsal**.

Read `OPERATOR.md`, `source-contract.json`, `assessment-metadata.sql` and
`downstream-handoff.md`. After readiness, the approved assessment in
`evidence/data-readiness.json` is the shared analytical model for specialist
ontology/agent/model/app work; no synthetic notebook or `expected.json` is emitted.
`deploy-data` is prohibited for this mode. Any curated output needs separate
approval outside shortcut paths; Planning/app actions use separate owned destinations.
Graph materialization, Import models and publication can copy/expose existing data
even without source mutation and require sensitivity/disclosure approval.

Lakehouse creation and shortcut inventory are CLI adapters; assessment and downstream
authoring remain specialist-assisted. This path has local/mocked coverage, **not a
live existing-data reference run**. Resume `setup-lakehouse` after a timeout; it
retains create intent/operation/identity and never blindly resubmits an ambiguous create.
An existing lakehouse without this run's creation intent is rejected unless the
intake sets `existing_data.use_existing_lakehouse` (reuse with warning).

To include Planning:

```json
"features": {
  "app": true,
  "semantic_model": true,
  "planning": true
}
```

Planning requires the model. Compatibility, planable grain, credentials, permissions
and writeback are separate checks. Direct Lake support is not assumed; any Import
fallback requires approval.

## Stop gates and evidence

**story -> design -> data-build -> fabric-iq -> optional semantic-model ->
optional planning -> optional app -> rehearsal**

Later gates cannot be approved before prerequisites complete. Approval permits a
phase; it does not assert success.

```powershell
python -m demo_accelerator approve --run-dir .demo-runs\customer-001 --gate story --note "Reviewed recommendations, audience fit, citations and synthetic assumptions"
python -m demo_accelerator evidence-template --run-dir .demo-runs\customer-001 --gate story
```

Save that JSON **outside the immutable run**, fill checks only after doing them,
and record notes and references:

```powershell
python -m demo_accelerator complete --run-dir .demo-runs\customer-001 --gate story --evidence story-evidence.json
```

`complete` is an **operator attestation**, not automated verification or a deployment.
Data-build can complete only through its successful durable notebook job.
In existing mode, lakehouse-setup completes only through `setup-lakehouse`;
shortcuts and data-readiness require their specific inventory and assessment evidence.
Review evidence kinds as well as `status.demo_ready`.

Runs are ignored by Git and can hold operational IDs and notes. Never put tokens,
credentials, real records or personal data in intake, evidence or generated bundles.
Git ignoring is not a security boundary.

## Approved data deployment and resume

Requires Azure CLI, `az login` to the intended tenant, an accessible Active Fabric
capacity and workspace permissions. Public-cloud Fabric only. Feature availability
for IQ/apps/Planning remains a separate operator check.

```powershell
python -m demo_accelerator preflight --run-dir .demo-runs\customer-001
# Complete story/design; review generated OPERATOR.md, schema and notebook.
python -m demo_accelerator approve --run-dir .demo-runs\customer-001 --gate data-build --note "Approved target, fresh schema, proposed workload and notebook job"
python -m demo_accelerator deploy-data --run-dir .demo-runs\customer-001 --timeout 1800
```

This may create a schema-enabled lakehouse and uniquely named notebook, then submit
a `RunNotebook` job. **No interactive Livy execution.** Existing lakehouses must be
schema-enabled. Populated schemas fail; the notebook never resets or overwrites one.
The generated notebook validates exact rows, keys, references, metrics and periods.

Local timeout is not remote cancellation. Repeat the same `deploy-data` command to
monitor saved operation/job IDs. Ambiguous writes and partial failures stop for
investigation, not POST retries or resets. Do not erase state to force a new run.
A failed partially written build normally needs a fresh approved schema/run.
No cleanup or deletion is automated.

One process may mutate a run at a time. If a crash leaves `.run.lock`, inspect its
PID and operation state before removing that specific lock file.

## Remaining phases

Each run's `OPERATOR.md` guides the specialist-assisted stages:

- Verify SQL endpoint synchronization, rows and metric reconciliation.
- Author generation-2 ontology from the actual proposed entities/keys/relationships;
  guide portal-only materialization/attachment as needed. Verify properties and
  edges through GQL, not refresh status alone.
- Configure and publish the data agent from the same metric rules, source grains
  and terminology. Select relevant facts and supporting business/calendar/period
  dimensions from the approved analytical model, not just ontology entities;
  include dimension-based slicing/grouping examples. Test draft/published
  separately and use bounded question samples.
- If selected, build/reconcile the semantic model; inspect date dimensions and
  relationship ambiguity. For Planning, verify compatibility, approved destination,
  permissions and scenario readback.
- Author/deploy the Rayfin experience using only approved aggregate views, an owned
  action log and actual business context keys (not an assumed county). Test bundle
  parseability and signed-in deployed connector/CRUD/ownership.
- Rehearse and record links, expected figures, limitations and recovery instructions.

App actions and Planning use separate databases. Actions do not update the
ontology/agent in this version. Governance metadata is illustrative, not enforcement
or evidence of production readiness.

## Development

```powershell
python -m pip install -e ".[dev]"
python -m unittest discover -s tests -v
python -m compileall -q demo_accelerator tests
```

Tests cover legacy fixtures and independent insurance/utilities schemas, 10/25-table
designs, typed recipes, data/SQL/metric reconciliation, notebook schema, workload
budgets, gates, drift and mocked durable-job recovery. They do **not** execute
Spark, DAX, ontology APIs or Rayfin in Fabric. The optional `dev` extra installs the
official Jupyter schema validator; without it those checks are explicitly skipped.

## Layout

| Path | Purpose |
|---|---|
| `demo_accelerator\config.py`, `discovery.py` | Brief validation and research-led proposal instructions |
| `demo_accelerator\blueprint.py` | Flexible schema/metric/recipe validation and dependencies |
| `demo_accelerator\flexible_data.py` | Deterministic proposed-schema execution |
| `demo_accelerator\flexible_artifacts.py` | Dynamic notebooks, SQL and specialist contracts |
| `demo_accelerator\data.py`, `artifacts.py` | Legacy reference generator and version dispatch |
| `demo_accelerator\state.py`, `fabric.py`, `cli.py` | Approvals, evidence, durable jobs and commands |
| `examples\`, `docs\`, `tests\` | Worked example, operator contract and behavioral coverage |
| `AGENTS.md` | Copilot execution rules and phase boundaries |
