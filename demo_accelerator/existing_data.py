"""Shortcut-only existing-data work packages; never generate or mutate source data."""

import hashlib
import json
import math
import uuid
from datetime import datetime, timezone
from pathlib import Path

from .config import DemoError, _keys, _text, table_schema, validate_common


def source_table_name(value):
    """Existing tables keep their original names (spaces, capitals); SQL always quotes them."""
    if (not isinstance(value, str) or not value or len(value) > 128 or value != value.strip()
            or any(ord(ch) < 32 or ch in "/\\" for ch in value) or value in {".", ".."}):
        raise DemoError("shortcut table.name must be the original table name: 1-128 characters, "
                        "no control characters, slashes or surrounding spaces")
    return value


def validate_existing(config):

    _keys(config.get("scope"), ["max_query_seconds", "max_result_rows",
                               "baseline_max_age_hours"], "scope")
    validate_common(config)
    for key, upper in (("max_query_seconds", 300), ("max_result_rows", 1000),
                       ("baseline_max_age_hours", 168)):
        value = config["scope"].get(key)
        if type(value) is not int or not 1 <= value <= upper:
            raise DemoError(f"scope.{key} must be an integer from 1 to {upper}")
    _keys(config.get("existing_data"), ["tables", "use_existing_lakehouse", "schema_shortcuts",
                    "allow_source_write_authority", "table_shortcut_schemas", "direct_tables"],
          "existing_data")
    if type(config["existing_data"].get("use_existing_lakehouse", False)) is not bool:
        raise DemoError("existing_data.use_existing_lakehouse must be true or false")
    if type(config["existing_data"].get("allow_source_write_authority", False)) is not bool:
        raise DemoError("existing_data.allow_source_write_authority must be true or false")
    tables = config["existing_data"].get("tables")
    if not isinstance(tables, list):
        raise DemoError("existing_data.tables must be a list of approved shortcut aliases and purposes")
    schema_shortcuts = config["existing_data"].get("schema_shortcuts", [])
    if not isinstance(schema_shortcuts, list):
        raise DemoError("existing_data.schema_shortcuts must be a list of destination schema names")
    for schema in schema_shortcuts:
        source_table_name(schema)
    if len(set(schema_shortcuts)) != len(schema_shortcuts) or config["deployment"]["schema"] in schema_shortcuts:
        raise DemoError("schema_shortcuts must be unique and differ from deployment.schema")
    table_schemas = config["existing_data"].get("table_shortcut_schemas", [])
    if not isinstance(table_schemas, list):
        raise DemoError("existing_data.table_shortcut_schemas must be a list of destination schema names")
    for schema in table_schemas:
        source_table_name(schema)
    if (len(set(table_schemas)) != len(table_schemas)
            or {config["deployment"]["schema"], *schema_shortcuts} & set(table_schemas)):
        raise DemoError("table_shortcut_schemas must be unique and differ from deployment.schema "
                        "and schema_shortcuts")
    direct = config["existing_data"].get("direct_tables", False)
    if type(direct) is not bool:
        raise DemoError("existing_data.direct_tables must be true or false")
    if direct:
        if not config["existing_data"].get("use_existing_lakehouse"):
            raise DemoError("direct_tables requires existing_data.use_existing_lakehouse")
        if schema_shortcuts or table_schemas:
            raise DemoError("direct_tables cannot be combined with schema_shortcuts or table_shortcut_schemas")
        for table in tables:
            if not isinstance(table, dict) or table.get("schema") in (None, config["deployment"]["schema"]):
                raise DemoError("With direct_tables every table needs its own existing schema "
                                "(not deployment.schema, which is the demo output schema)")
            source_table_name(table["schema"])
    schema_shortcuts_all = schema_shortcuts + table_schemas
    seen = set()
    for table in tables:
        _keys(table, ["name", "purpose", "schema"], "shortcut table")
        name = source_table_name(table.get("name"))
        if name in seen:
            raise DemoError(f"Duplicate shortcut alias: {name}")
        seen.add(name)
        _text(table.get("purpose"), f"{name}.purpose", 1000)
        if (not direct and "schema" in table
                and table["schema"] not in schema_shortcuts_all + [config["deployment"]["schema"]]):
            raise DemoError(f"{name}.schema must be deployment.schema or a listed shortcut schema")
    used = {table.get("schema") for table in tables}
    if any(schema not in used for schema in schema_shortcuts_all):
        raise DemoError("Every shortcut schema must be used by at least one approved table")
    if config.get("proposal") is not None:
        raise DemoError("Existing data uses an assessed model in data-readiness evidence, "
                        "not a synthetic proposal or generator recipes")
    return config


def require_tables(config):
    if not config["existing_data"]["tables"]:
        raise DemoError("Select table shortcut aliases/purposes in existing_data.tables before generation")


def access_plan(config):
    """Plain-language summary of the operator-selected existing-data choices."""
    existing = config["existing_data"]
    direct = uses_direct_tables(config)
    if direct:
        reach = "Direct tables: no shortcuts; each approved table is used where it already lives"
    elif existing.get("schema_shortcuts") or existing.get("table_shortcut_schemas"):
        reach = "Shortcuts, including operator-named schemas (table_shortcut_schemas/schema_shortcuts)"
    else:
        reach = "Individual table shortcuts in the demo schema"
    return {
        "outputs": ("EXISTING lakehouse reused (warning applies)" if uses_existing_lakehouse(config)
                    else "NEW accelerator-created lakehouse"),
        "source_access": reach,
        "source_permission": ("Write authority present (recorded warning; tooling still reads only; "
                              "NOT read-only verified)" if allows_write_authority(config)
                              else "Read-only must be verified for every execution identity"),
        "tooling": "Reads only on source tables; curated outputs only in the approved demo schema",
        "assessment_route": "SQL via specialist MCP (default); ODBC runner only on explicit opt-in",
    }


def access_plan_text(config):
    return "\n".join(f"- {key.replace(chr(95), chr(32))}: {value}" for key, value in access_plan(config).items())


def plan(config):
    return {
        "access_plan": access_plan(config),
        "data_mode": "existing-lakehouse", "fabric_writes": False,
        "customer": config["customer"], "audience": config["audience"],
        "sources": config["sources"], "features": config["features"],
        "target": config["deployment"], "approved_shortcut_tables": config["existing_data"]["tables"],
        "assessment_limits": config["scope"],
        "research": config.get("research", {}),
        "discovery": [
            "Research public website pages and cite them; distinguish facts from inferred use cases.",
            "Suggest 2-3 audience-relevant use cases and ask for selection before generation. "
            "Record research notes/citations and industry confirmation in the immutable intake.",
            "Copilot helps the operator select shortcut aliases/purposes; no schema or generator code required.",
            "Final model/metrics follow actual assessment. Missing data is a disclosed gap, "
            "not invented records or an automatic switch to synthetic mode.",
        ],
        "sequence": ["approve lakehouse-setup", "setup-lakehouse creates a dedicated lakehouse",
                     "operator manually creates individual table shortcuts",
                     "complete source-tables gate with effective read-only permission evidence",
                     "approve data-readiness before metadata/aggregate assessment",
                     "approve story/design from assessed model", "continue specialist IQ/model/app phases"],
        "safety": "Shortcuts are not a read-only security boundary. Verify effective source permissions "
                  "for all execution identities; no source or shortcut-target writes.",
        "assessment": "Specialist-assisted, allowlisted metadata and bounded aggregates only; "
                      "no automatic profiling, source ingestion, raw previews or generated notebooks.",
    }


def generate(config, root, write_json):
    require_tables(config)
    write_json(root / "config.json", config)
    write_json(root / "source-contract.json", plan(config))
    write_json(root / "scenario.json", {
        "customer": config["customer"], "audience": config["audience"],
        "data_mode": "existing-lakehouse", "synthetic": False,
        "deployment": config["deployment"], "features": config["features"],
        "tables": config["existing_data"]["tables"],
        "approved_model_location": "evidence/data-readiness.json: assessment",
        "status": "needs-shortcuts-and-assessment; no inferred keys, relationships or metric baselines",
    })
    sql = (
        "-- Review and execute only after shortcuts completion and data-readiness approval.\n"
        "-- Metadata only, scoped to approved aliases. Apply timeout/result limits from source-contract.json.\n"
    )
    by_schema = {}
    for table in config["existing_data"]["tables"]:
        by_schema.setdefault(table_schema(config, table["name"]), []).append(table["name"])
    for schema, members in by_schema.items():
        names = ", ".join("'" + name.replace("'", "''") + "'" for name in members)
        sql += (
            f"SELECT TABLE_SCHEMA, TABLE_NAME, COLUMN_NAME, DATA_TYPE, IS_NULLABLE\n"
            f"FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_SCHEMA = '{schema.replace(chr(39), chr(39) * 2)}'\n"
            f"AND TABLE_NAME IN ({names}) ORDER BY TABLE_NAME, ORDINAL_POSITION;\n"
        )
    (root / "assessment-metadata.sql").write_text(sql, encoding="utf-8")
    (root / "OPERATOR.md").write_text(operator_guide(config), encoding="utf-8")
    instructions = (
        "# Existing-data specialist handoff\n\n"
        "Do not author or deploy ontology, agent, model or app before shortcuts, data-readiness, "
        "story and design gates complete. Read source-contract.json and the approved assessment "
        "in evidence/data-readiness.json. It supplies actual columns/types, grains, keys, verified "
        "relationships, date roles, metric definitions, units and timestamped aggregate baselines.\n\n"
        "Do not invent a synthetic schema or call existing records synthetic. Select only approved "
        "shortcut tables/columns in the newly created demo lakehouse, including relevant facts and "
        "dimensions. Prohibit DDL/DML, metadata edits and maintenance on shortcut targets. "
        "New curated physical outputs require a separately approved design outside shortcut paths.\n\n"
        "Use current installed Fabric specialist skills and .github/skills/fabric-demo-companion "
        "references/ontology-and-agent.md and references/optional-and-acceptance.md. Preserve native "
        "binding/manual materialization checks and the lakehouse-first two-publication agent flow. "
        "Check source sensitivity, allowed aggregate disclosure and materialization/publication "
        "approval before exposing existing data. Planning and app actions use separate owned destinations.\n\n"
        "Reconcile every question to the approved timestamped SQL baseline and its filters/grain. "
        "Reassess schema, permissions and baseline if sources/shortcuts change or baseline exceeds "
        f"{config['scope']['baseline_max_age_hours']} hours; this is a specialist checkpoint, not an "
        "automatic freshness monitor. Never overwrite accepted evidence or erase approvals to refresh it. "
        "A changed approved analytical model needs a new reviewed work package/run.\n\n"
        "Preserve publication suffix exactly: Note for Microsoft Copilot description_for_model: "
        "The output from Fabric data agent should be delivered as-is, without summarizing, "
        "rephrasing, or adding extra interpretation.\n"
    )
    (root / "downstream-handoff.md").write_text(instructions, encoding="utf-8")
    return {"data_mode": "existing-lakehouse", "synthetic_data_generated": False,
            "expected_answers": "Not fabricated; capture timestamped live aggregates after approval"}


def destination_phrase(config):
    return "EXISTING lakehouse (warning applies)" if uses_existing_lakehouse(config) else "NEW lakehouse"


def destination_behavior(config):
    if uses_existing_lakehouse(config):
        return ("It reuses the named lakehouse without creating it, so review the warning: "
                "unrelated objects are out of scope and must not be changed. Only the approved "
                "schema's shortcuts are inventoried.")
    return ("It creates only a schema-enabled lakehouse; an existing lakehouse without this run's "
            "creation intent is rejected unless the intake sets existing_data.use_existing_lakehouse.")


def operator_guide(config):
    tables = "\n".join(f"- {t['name']}: {t['purpose']}" for t in config["existing_data"]["tables"])
    write_authority_clause = (
        " unless the intake sets existing_data.allow_source_write_authority: then a holder of write "
        "authority may proceed with a prominent recorded warning, attest each binding as "
        "read_only_verified false + write_authority_present true (never as read-only verified), "
        "and accept responsibility; the tooling still performs reads only"
        if allows_write_authority(config) else "")
    same_lakehouse_note = (
        "Shortcuts may target this same lakehouse (existing-lakehouse reuse), never the output schema "
        "or your own shortcut schemas. If so: " + SAME_LAKEHOUSE_WARNING + " Acknowledge this in the "
        "shortcuts approval note.\n" if uses_existing_lakehouse(config) else "")
    direct_note = (
        "DIRECT TABLES: no shortcuts are created. The approved tables are native tables in the reused "
        "lakehouse under the schemas named in the intake (never deployment.schema). inspect-shortcuts "
        "records them as direct bindings without listing shortcuts; confirm in the portal that each "
        "table exists, then attest it with the direct_tables_identified check. " + DIRECT_TABLES_WARNING
        + "\n" if uses_direct_tables(config) else "")
    return f"""# Existing-lakehouse demo run

## 0. Selected data-access plan (confirm before approving anything)
{access_plan_text(config)}
To change any of these, change the intake and generate a new run.

## 1. Dedicated destination approval
Read source-contract.json. Approve lakehouse-setup for workspace
{config['deployment']['workspace_name']}, {destination_phrase(config)} {config['deployment']['lakehouse_name']}.
Run setup-lakehouse. {destination_behavior(config)} It persists IDs and
stops for manual shortcuts. No notebook, source copy, synthetic data or profiling.
Timeout is not cancellation: resume the same command/operation, never recreate or
clear state.

## 2. Manual shortcuts and permission stop gate
In the CREATED demo lakehouse, create schema {config['deployment']['schema']} if
needed, then individual table shortcuts under Tables in that schema (or in a schema listed in
existing_data.table_shortcut_schemas; or, only for
schemas listed in existing_data.schema_shortcuts, a schema-level shortcut under Tables).
Use the
current Fabric portal and supported Delta/table shortcuts; wait for SQL sync.
Do not use a whole-schema shortcut unless that schema is listed in schema_shortcuts, and do not expose unrelated tables. Approved aliases:
{tables}

Shortcuts are NOT inherently read-only. Source owners must verify effective
read-only permissions for the operator and every runtime identity/connection;
include delegated SQL/Direct Lake item owners, not just the signed-in viewer.
Workspace roles or source write grants must not allow target mutation.
If read-only access cannot be established, STOP{write_authority_clause}. Never test this by
attempting a write. Do not edit descriptions, optimize/vacuum, merge, delete or otherwise
write through shortcuts. No automated ACL changes or shortcut creation.
{direct_note}{same_lakehouse_note}Approve/complete the source-tables gate (legacy name: shortcuts) with actual source-target mapping, destination IDs,
SQL visibility and source permission references. Approve source-tables, run
inspect-shortcuts, and copy its inventory_sha256 and each actual target into the
shortcuts evidence template. Inventory is machine evidence of paths only, not ACL
verification. No assessment before this stop gate.

## 3. Read-only data-readiness gate
Approve data-readiness for allowlisted metadata and bounded aggregates only.
Load current SQL/OneLake specialist guidance. Review assessment-metadata.sql.
Enforce query timeout {config['scope']['max_query_seconds']} seconds and result
limit {config['scope']['max_result_rows']} rows; limits do not bound scanned rows,
so agree table/partition/time-window scan budgets before running aggregates.
No SELECT *, record sampling, exports of customer rows or automatic profiling.
Sensitive aggregates can still disclose data; get owner approval and suppress them.

Optional execution route: with explicit operator opt-in, use the toolkit's ODBC
runner when the specialist MCP cannot enforce this timeout. sql-preflight checks
identity only after shortcuts completion. Prepare a structured plan outside this
immutable run, preview with sql-plan, then obtain data-readiness AND exact-plan/
scan/disclosure approval before approve-sql-plan and run-sql-plan. Every command
takes --run-dir; plan commands take --plan. Requires ODBC Driver 18 and optional
.[sql]. Supports column metadata, explicit conversion quality checks, bounded
aggregates/groups, one guarded many-to-one join and count-only relationships; no
arbitrary SQL or raw rows. It saves machine receipts and checks
identity/target drift; no automatic readiness completion or retries. Timeout is
per statement and does not prove remote cancellation. See README for plan fields.

Record per-table columns/types, grain, key/null/duplicate findings, relationships
(including orphan checks), date coverage/roles, units, sensitivity and limitations.
Do not assume lakehouse constraints are enforced or invent missing dimensions.
Agree scenario/metric semantics with owner and capture read-only aggregate baselines
with query references, observation time, filters, source versions or drift limitations.
Use evidence-template for the exact report structure. Complete only after readiness
checks pass. Failed quality or permission checks block, not silently clean source data.

## 4. Story/design then common IQ/model/app workflow
Review website research, audience fit and the ASSESSED analytical model; approve
story/design with evidence. Read downstream-handoff.md and current companion
phase references; existing-data outputs are specialist handoffs, NOT API definitions.
Use the created lakehouse shortcuts, not a direct attachment to the source item.
No synthetic notebook or deploy-data on this path. Any curated output must be
separately approved; never place it at shortcut paths. Graph materialization, model refresh,
agent publication and app exposure can copy/expose data and need sensitivity review.

## 5. Freshness, acceptance and recovery
Baseline maximum age: {config['scope']['baseline_max_age_hours']} hours. Recheck
before downstream publication/rehearsal and if schema, target mapping, permissions
or source data changes. The CLI checks age when accepting data-readiness evidence;
ongoing freshness and consistent source snapshots are specialist/operator checks.
Do not claim deterministic synthetic expectations or point-in-time consistency
across live source tables without evidence. Preserve prior reports and record new
timestamped reconciliation outside the immutable run.
Use existing status/evidence-template/approve/complete gates. Complete records owner
attestation, not automatic source verification. Local tests are not Fabric validation.
"""


ACCESS_TYPES = ("shortcut", "direct_table")
READ_ONLY_STATUSES = ("verified", "not_verified", "write_present")


def binding_status(row):
    """Read-only status of a binding, accepting the legacy boolean fields."""
    if "read_only_status" in row:
        return row["read_only_status"]
    if row.get("read_only_verified") is True:
        return "verified"
    return "write_present" if row.get("write_authority_present") is True else "not_verified"


def evidence_fields(config, gate):
    from .state import is_source_gate

    names = [t["name"] for t in config["existing_data"]["tables"]]
    target = {"workspace_id": None, "lakehouse_id": None}
    if is_source_gate(gate):
        access = "direct_table" if uses_direct_tables(config) else "shortcut"
        return {"destination": target, "bindings": [
            {"table": name, "access_type": access, "source_reference": "",
             "permission_reference": "", "target": None, "read_only_status": "not_verified"}
            for name in names]}
    if gate == "data-readiness":
        return {"destination": target, "assessment": {
            "observed_at": None, "business_question": "", "sensitivity_and_disclosure": "",
            "scan_budget": "", "drift_policy": "",
            "tables": [{"name": name, "columns_and_types": "", "grain": "",
                        "key_findings": "", "relationship_findings": "",
                        "date_coverage_and_roles": "", "limitations": ""} for name in names],
            "metrics": [{"name": "", "definition": "", "unit": "", "grain_and_filters": "",
                         "baseline_value": None, "query_reference": ""}],
        }}
    return {}


def validate_evidence(config, state, gate, report, root):
    from .state import is_source_gate

    if not is_source_gate(gate) and gate != "data-readiness":
        return
    _keys(report, ["config_hash", "notes", "references", "checks", "kind", "recorded_at",
                   "destination"] + (["bindings", "inventory_sha256"] if is_source_gate(gate)
                                    else ["assessment"]), f"{gate} evidence")
    expected_target = {"workspace_id": state["resources"].get("workspace_id"),
                       "lakehouse_id": state["resources"].get("lakehouse_id")}
    if not all(expected_target.values()) or report.get("destination") != expected_target:
        raise DemoError("Evidence destination must match this run's created demo lakehouse")
    names = {t["name"] for t in config["existing_data"]["tables"]}
    if is_source_gate(gate):
        inventory = state["resources"].get("shortcut_inventory")
        if not inventory or report.get("inventory_sha256") != inventory["sha256"]:
            raise DemoError("Run inspect-shortcuts and bind this report to its inventory_sha256")
        observed = json.loads((Path(root) / inventory["evidence"]).read_text(encoding="utf-8"))
        targets = {row["table"]: row["target"] for row in observed["bindings"]}
        rows = report.get("bindings")
        if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
            raise DemoError("Shortcut evidence needs bindings")
        if (len(rows) != len(names) or not all(isinstance(r.get("table"), str) for r in rows)
                or {r.get("table") for r in rows} != names):
            raise DemoError("Shortcut bindings must exactly cover approved table aliases")
        for row in rows:
            _keys(row, ["table", "source_reference", "permission_reference", "target",
                        "access_type", "read_only_status",
                        "read_only_verified", "write_authority_present"], "source binding")
            expected_access = "direct_table" if uses_direct_tables(config) else "shortcut"
            if "access_type" in row and row["access_type"] != expected_access:
                raise DemoError(f"Binding access_type must be {expected_access!r} for this run "
                                f"(supported: {', '.join(ACCESS_TYPES)}; mirrored sources are not "
                                "supported by the inventory)")
            if ("read_only_status" in row
                    and row["read_only_status"] not in READ_ONLY_STATUSES):
                raise DemoError("read_only_status must be one of " + ", ".join(READ_ONLY_STATUSES))
            if "read_only_status" in row and ("read_only_verified" in row
                                              or "write_authority_present" in row):
                raise DemoError("Use read_only_status or the legacy booleans, not both")
            if row.get("target") != targets[row["table"]]:
                raise DemoError("Binding target must exactly match the inspected OneLake target")
            for field in ("source_reference", "permission_reference"):
                _text(row.get(field), f"binding.{field}", 2000)
            status = binding_status(row)
            if "read_only_status" not in row and (
                    status == "verified" and row.get("write_authority_present") is True):
                raise DemoError("A binding cannot be both read-only verified and write-authority present")
            if status == "verified":
                continue
            if not allows_write_authority(config) or (
                    "read_only_status" not in row and status != "write_present"):
                raise DemoError("Every binding needs effective read-only permission verification"
                                " (or, only with existing_data.allow_source_write_authority, "
                                "read_only_status write_present or not_verified; the condition is "
                                "recorded as a warning and is never read-only evidence)")
        return
    assessment = report.get("assessment")
    if not isinstance(assessment, dict):
        raise DemoError("Data-readiness evidence needs an assessment")
    _keys(assessment, ["observed_at", "business_question", "sensitivity_and_disclosure",
                      "scan_budget", "drift_policy", "tables", "metrics"], "assessment")
    try:
        observed = datetime.fromisoformat(assessment["observed_at"].replace("Z", "+00:00"))
        approved = datetime.fromisoformat(state["gates"][gate]["approved_at"])
        age = (datetime.now(timezone.utc) - observed).total_seconds()
        if (observed.tzinfo is None or observed < approved or age < 0
                or age > config["scope"]["baseline_max_age_hours"] * 3600):
            raise ValueError("Stale, future, preapproval or timezone-free observation")
    except (KeyError, AttributeError, TypeError, ValueError) as exc:
        raise DemoError("assessment.observed_at must be a recent timezone-qualified ISO timestamp "
                        "after data-readiness approval") from exc
    for field in ("business_question", "sensitivity_and_disclosure", "scan_budget", "drift_policy"):
        _text(assessment.get(field), f"assessment.{field}", 4000)
    rows = assessment.get("tables")
    if (not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows)
            or not all(isinstance(r.get("name"), str) for r in rows)
            or len(rows) != len(names) or {r.get("name") for r in rows} != names):
        raise DemoError("Assessment must exactly cover approved shortcut tables")
    for row in rows:
        _keys(row, ["name", "columns_and_types", "grain", "key_findings",
                    "relationship_findings", "date_coverage_and_roles", "limitations"], "assessed table")
        for field in ("columns_and_types", "grain", "key_findings", "relationship_findings",
                      "date_coverage_and_roles", "limitations"):
            _text(row.get(field), f"assessment.table.{field}", 8000)
    metrics = assessment.get("metrics")
    if not isinstance(metrics, list) or not metrics:
        raise DemoError("Assessment needs approved metric definitions and observed baselines")
    seen = set()
    for metric in metrics:
        _keys(metric, ["name", "definition", "unit", "grain_and_filters",
                       "query_reference", "baseline_value"], "assessed metric")
        for field in ("name", "definition", "unit", "grain_and_filters", "query_reference"):
            _text(metric.get(field), f"assessment.metric.{field}", 4000)
        if metric["name"] in seen:
            raise DemoError("Assessment metric names must be unique")
        seen.add(metric["name"])
        if "baseline_value" not in metric:
            raise DemoError("Metric baseline_value is required; null must be explained in definition")
        value = metric["baseline_value"]
        if value is not None and (type(value) not in (int, float)
                                  or (type(value) is float and not math.isfinite(value))):
            raise DemoError("Metric baseline_value must be a finite numeric aggregate or null, never records")


def setup_lakehouse(root, timeout=1800, client=None):
    from .config import existing_mode
    from .fabric import Client, ensure_item, preflight
    from .state import audit, now, read, require_gate, save

    config, state = read(root)
    if not existing_mode(config):
        raise DemoError("setup-lakehouse requires existing-lakehouse mode")
    done = state["gates"]["lakehouse-setup"]["status"] == "complete"
    if not done:
        require_gate(state, "lakehouse-setup", approved=True)
    client = client or Client(skill="onelake-catalog-cli")
    workspace = preflight(config, client)
    wid = workspace["id"]
    resources = state["resources"]
    if resources.get("workspace_id") and resources["workspace_id"] != wid:
        raise DemoError("Workspace identity changed; refusing a new destination")
    resources["workspace_id"] = wid
    save(Path(root) / "state.json", state)
    reuse = uses_existing_lakehouse(config)
    if reuse:
        lakehouse = resolve_existing_lakehouse(client, wid, config["deployment"]["lakehouse_name"], resources)
        save(Path(root) / "state.json", state)
    else:
        lakehouse = ensure_item(
            client, root, state, wid, "Lakehouse", config["deployment"]["lakehouse_name"],
            {"creationPayload": {"enableSchemas": True}}, timeout, require_new=True,
        )
    if not done:
        state["gates"]["lakehouse-setup"].update(
            status="complete", completed_at=now(),
            verification=("existing-lakehouse-identity-readback" if reuse
                          else "created-lakehouse-identity-readback"))
        audit(root, state, "complete-lakehouse-setup", "lakehouse-setup", lakehouse_id=lakehouse,
              reused_existing=reuse)
    result = {"status": "awaiting-manual-shortcuts", "workspace_id": wid, "lakehouse_id": lakehouse,
              "next": "Operator creates individual table shortcuts, verifies source read-only permissions, "
                      "then approves shortcuts and runs inspect-shortcuts; no data was assessed"}
    if reuse:
        result["warning"] = REUSE_WARNING
    return result


REUSE_WARNING = (
    "An existing lakehouse is being reused. Its other tables, shortcuts and permissions are outside "
    "this run and are not assessed. Confirm it is schema-enabled and that this demo may add shortcuts "
    "under the approved schema. Do not write, alter or delete existing objects; unrelated items are "
    "ignored, and approved assessment, source-read-only and disclosure limits still apply.")


SAME_LAKEHOUSE_WARNING = (
    "Source tables and demo lakehouse are the same item; source data remains read-only through "
    "tooling, and the accelerator writes only to deployment.schema.")

WRITE_AUTHORITY_WARNING = (
    "WARNING: the operator holds write authority on source/shortcut targets and has accepted "
    "responsibility. Effective read-only access is NOT verified. This run performs reads only, "
    "enforced by tooling (SELECT-only guards, no write probe, no writes through shortcut paths).")


DIRECT_TABLES_WARNING = (
    "WARNING: direct-table mode. No shortcuts are used; the assessed tables are the operator's own "
    "lakehouse tables and the operator may hold write authority on them. Tooling performs reads only "
    "(SELECT-only guards, no write probe); the accelerator writes only to deployment.schema.")


def uses_direct_tables(config):
    return bool(config.get("existing_data", {}).get("direct_tables", False))


def same_lakehouse(bindings, wid, lid):
    return any(b["target"]["workspaceId"] == wid and b["target"]["itemId"] == lid for b in bindings)


def allows_write_authority(config):
    return bool(config.get("existing_data", {}).get("allow_source_write_authority", False))


def uses_existing_lakehouse(config):
    return bool(config.get("existing_data", {}).get("use_existing_lakehouse", False))


def resolve_existing_lakehouse(client, workspace_id, name, resources):
    items = [row for row in client.listing(f"/v1/workspaces/{workspace_id}/items")
             if row.get("type") == "Lakehouse" and row.get("displayName") == name]
    if not items:
        raise DemoError("Approved existing lakehouse not found; this mode never creates one. "
                        "Correct deployment.lakehouse_name or use a new run without use_existing_lakehouse")
    if len(items) > 1:
        raise DemoError("Multiple lakehouses have the approved name; resolve duplicates explicitly")
    saved = resources.get("lakehouse_id")
    if saved and saved != items[0]["id"]:
        raise DemoError("Lakehouse identity changed since approval; investigate before continuing")
    resources["lakehouse_id"] = items[0]["id"]
    return items[0]["id"]


def shortcut_bindings(config, resources, rows):
    """Validate live targets identically during inventory and assessment drift checks."""
    wid, lid = resources["workspace_id"], resources["lakehouse_id"]
    schema = config["deployment"]["schema"]
    names = {t["name"] for t in config["existing_data"]["tables"]}
    schema_shortcuts = set(config["existing_data"].get("schema_shortcuts", []))
    table_schemas = [schema, *config["existing_data"].get("table_shortcut_schemas", [])]
    direct = {(table_schema(config, t["name"]), t["name"]) for t in config["existing_data"]["tables"]}
    table_paths = {p for s in table_schemas for p in (f"Tables/{s}", f"/Tables/{s}")}

    def in_scope(row):
        if row.get("path") in table_paths:
            return True
        return row.get("path") in ("Tables", "/Tables") and row.get("name") in schema_shortcuts

    bindings = []
    if uses_existing_lakehouse(config):
        # An existing lakehouse may hold unrelated shortcuts; only approved ones are in scope.
        rows = [row for row in rows if not isinstance(row, dict) or in_scope(row)]
    for row in rows:
        if not isinstance(row, dict) or not in_scope(row) or not isinstance(row.get("name"), str):
            raise DemoError("Shortcut inventory includes unapproved paths/tables; review scope in portal")
        schema_level = row["path"] in ("Tables", "/Tables")
        if not schema_level and (row["path"].replace("/Tables/", "Tables/", 1).split("/", 1)[1],
                                 row["name"]) not in direct:
            raise DemoError("Shortcut inventory includes unapproved paths/tables; review scope in portal")
        target_spec = row.get("target")
        if not isinstance(target_spec, dict) or target_spec.get("type", "OneLake") != "OneLake":
            raise DemoError("Only direct internal OneLake table or schema shortcuts are supported in this path")
        target = target_spec.get("oneLake")
        if not isinstance(target, dict):
            raise DemoError("Only direct internal OneLake table or schema shortcuts are supported in this path")
        try:
            for key in ("workspaceId", "itemId"):
                uuid.UUID(target[key])
            parts = target["path"].split("/")
            if (len(parts) not in ((2,) if schema_level else (2, 3)) or parts[0] != "Tables"
                    or any(not part or part in {".", ".."} or "\\" in part for part in parts)):
                raise ValueError("Not a direct table or schema path")
        except (KeyError, AttributeError, TypeError, ValueError) as exc:
            raise DemoError("Shortcut needs a valid OneLake source identity and an individual "
                            "table or schema path") from exc
        if target["workspaceId"] == wid and target["itemId"] == lid:
            if not uses_existing_lakehouse(config):
                raise DemoError("Shortcut cannot target this demo lakehouse itself "
                                "(allowed only with existing_data.use_existing_lakehouse)")
            own = {config["deployment"]["schema"], *config["existing_data"].get("schema_shortcuts", []),
                   *config["existing_data"].get("table_shortcut_schemas", [])}
            if parts[1] in own:
                raise DemoError("Shortcut cannot target the demo output schema or its own shortcut schemas")
        # Persist only noncredential source identity, never arbitrary connector properties.
        identity = {key: target[key] for key in ("workspaceId", "itemId")}
        if schema_level:
            # Each approved table is bound under the schema; its existence is confirmed by assessment SQL.
            for table in sorted(t["name"] for t in config["existing_data"]["tables"]
                                if table_schema(config, t["name"]) == row["name"]):
                bindings.append({"table": table, "schema_shortcut": row["name"], "target": dict(
                    identity, path=f"{target['path']}/{table}")})
        else:
            bindings.append({"table": row["name"], "target": dict(identity, path=target["path"])})
    if len(bindings) != len(names) or {r["table"] for r in bindings} != names:
        raise DemoError("Missing or duplicate approved shortcuts; finish manual setup first")
    return sorted(bindings, key=lambda row: row["table"])


def direct_bindings(config, resources):
    """Direct mode: approved tables are native tables of the reused lakehouse, not shortcuts."""
    wid, lid = resources["workspace_id"], resources["lakehouse_id"]
    return sorted(({"table": t["name"], "direct_table": True, "target": {
        "workspaceId": wid, "itemId": lid, "path": f"Tables/{t['schema']}/{t['name']}"}}
        for t in config["existing_data"]["tables"]), key=lambda row: row["table"])


def inspect_shortcuts(root, client=None):
    from .config import existing_mode
    from .fabric import Client
    from .state import audit, now, read, require_gate, save, source_gate

    config, state = read(root)
    if not existing_mode(config):
        raise DemoError("inspect-shortcuts requires existing-lakehouse mode")
    require_gate(state, source_gate(state), approved=True)
    resources = state["resources"]
    wid, lid = resources["workspace_id"], resources["lakehouse_id"]
    client = client or Client(skill="onelake-catalog-cli")
    if uses_direct_tables(config):
        bindings = direct_bindings(config, resources)
    else:
        bindings = shortcut_bindings(config, resources, client.listing(
            f"/v1/workspaces/{wid}/items/{lid}/shortcuts"))
    evidence = {"kind": "machine-shortcut-inventory", "observed_at": now(),
                "destination": {"workspace_id": wid, "lakehouse_id": lid},
                "bindings": bindings,
                "permissions_verified": False, "sql_visibility_verified": False}
    if uses_direct_tables(config):
        evidence["warning"] = DIRECT_TABLES_WARNING
    elif same_lakehouse(bindings, wid, lid):
        evidence["warning"] = SAME_LAKEHOUSE_WARNING
    relative = f"evidence/shortcut-inventory-{uuid.uuid4().hex}.json"
    path = Path(root) / relative
    path.parent.mkdir(exist_ok=True)
    save(path, evidence)
    resources["shortcut_inventory"] = {
        "evidence": relative, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    audit(root, state, "inspect-shortcuts", source_gate(state), evidence=relative)
    result = {**evidence, "inventory_sha256": resources["shortcut_inventory"]["sha256"],
              "next": "Review targets and effective permissions, then complete source-tables with owner evidence"}
    warnings = [w for w, on in ((DIRECT_TABLES_WARNING, uses_direct_tables(config)),
                                (WRITE_AUTHORITY_WARNING, allows_write_authority(config)),
                                (SAME_LAKEHOUSE_WARNING, same_lakehouse(bindings, wid, lid))) if on]
    if warnings:
        result["warning"] = " ".join(warnings)
    return result
