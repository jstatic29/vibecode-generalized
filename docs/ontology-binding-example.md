# Sanitized native ontology binding example

These are **non-deployable sanitized excerpts** from the 2026-11-11 Weston
synthetic pilot, not a validated universal recipe. Values identifying the source,
schema and lineage are replaced with placeholders. A subsequently supplied
private archive includes the original create body and the submitted update body,
both with all 30 decoded parts, as well as the separate post-update readback.
Do not treat the returned definition as the exact submitted request.

The approved generation-2 full-definition update to
`POST /v1/workspaces/{workspaceId}/ontologies/{ontologyId}/updateDefinition`
returned HTTP 200. Its saved
readback contained 30 definition parts, including the expression below and
eight source annotations on each of eight lakehouse table partitions. The
assessment reported expected source-identity matches and no unexpected changes.
The operator reported that properties were bound and entities graph-eligible
without source-column reselection; this was not an independent UI audit.
The first create showed generic table sources; the successful no-manual-rebind
observation followed a separately approved full-definition API repair, not a
first-attempt success. Initial graph checks were skipped; later bounded graph
checks are described below.

## Submitted expression

The decoded submitted `expressions.tmdl` used the actual endpoint hostname and
**SQL endpoint item ID** as arguments:

```tmdl
expression DatabaseQuery =
		let
		    database = Sql.Database("<SQL_ENDPOINT_HOSTNAME>", "<SQL_ENDPOINT_ITEM_ID>")
		in
		    database
	lineageTag: <EXISTING_EXPRESSION_LINEAGE_TAG>
```

In the original create, the second argument was the lakehouse name. The repair
changed it to the SQL endpoint ID and added the eight annotations shown below to
each backing-table partition. `ONT_ItemId`, by contrast, was the **lakehouse item
ID**, and `ONT_SqlDatabase` remained the **lakehouse name**. These identifiers
are not interchangeable.

## Resulting expression

The saved `expressions.tmdl` contained this expression (lineage redacted):

```tmdl
expression DatabaseQuery =
		let
		    database = Sql.Database("ONT_ALM_SQL_ENDPOINT", "ONT_ALM_SQL_DATABASE-Lakehouse:<WORKSPACE_ID>:<LAKEHOUSE_ITEM_ID>")
		in
		    database
	lineageTag: <EXISTING_EXPRESSION_LINEAGE_TAG>
```

`ONT_ALM_SQL_ENDPOINT` is the literal used in the observed expression; it is
not the actual SQL endpoint hostname. The other argument contained the
lakehouse workspace and item identities, not the SQL endpoint item ID.

## Submitted table partition

The following excerpt shows the submitted `tables/fact_opportunity.tmdl` partition;
the same source-identity annotations were present in its readback.
The table's columns, `sourceColumn` mappings and table/column lineage are omitted
from this excerpt, not absent from the definition. The table and expression
names illustrate the observed structure; they are not required customer schema.

```tmdl
	partition fact_opportunity = entity
		mode: directLake
		source
			entityName: fact_opportunity
			schemaName: <SCHEMA_NAME>
			expressionSource: DatabaseQuery

		annotation ONT_WorkspaceId = <WORKSPACE_ID>

		annotation ONT_ItemId = <LAKEHOUSE_ITEM_ID>

		annotation ONT_ItemKind = Lakehouse

		annotation ONT_ItemName = <LAKEHOUSE_NAME>

		annotation ONT_WorkspaceName = <WORKSPACE_NAME>

		annotation ONT_SqlEndpoint = <SQL_ENDPOINT_HOSTNAME>

		annotation ONT_SqlDatabase = <SQL_DATABASE_NAME>

		annotation ONT_PinnedAtUtc = <OBSERVED_BINDING_TIMESTAMP>
```

The source annotations are attached to the **partition**, not the table.
The submitted and readback parts were `InlineBase64`-encoded; these are decoded
excerpts, not a complete definition or an API request envelope. The assessment
also recorded that the earlier **readback** expression used an
`ONT_ALM_SQL_DATABASE-RELATIVE-` reference; the later readback used the
lakehouse identity form above. The update changed the submitted expression and
added the eight partition annotations. This is a correlated observation, not
proof that either change alone caused the UI outcome.

## Property and relationship mappings

The initial create already contained the physical-to-entity mappings. For
example, the submitted `tables/fact_proposal_evidence.tmdl` defined a column
with `sourceColumn: evidence_id`; its `entities/Evidence Link.tmdl` mapped the
key property to that backing column (descriptions omitted):

```tmdl
table fact_proposal_evidence
	lineageTag: <EXISTING_TABLE_LINEAGE_TAG>

	column evidence_id
		dataType: int64
		lineageTag: <EXISTING_COLUMN_LINEAGE_TAG>
		sourceColumn: evidence_id
```

```tmdl
entity 'Evidence Link'
	lineageTag: <EXISTING_ENTITY_LINEAGE_TAG>
	backingTable: fact_proposal_evidence
	keyProperty: evidence_id

	property evidence_id
		dataType: int64
		lineageTag: <EXISTING_PROPERTY_LINEAGE_TAG>
		backingConfiguration
			valueColumn: fact_proposal_evidence.evidence_id
```

All properties had corresponding value-column mappings; business relationships
referenced separately named physical joins. Preserve all existing mapping,
relationship, rule and lineage parts when reviewing any full-definition update.

## Later bounded graph checks

After the original report snapshot, separately approved graph queries matched
72 nodes across eight labels and 207 edges across 16 labels against saved
SQL-validated counts. One directed two-edge Evidence Link -> Prior Proposal ->
Precedent Project traversal matched all 12 saved SQL service/region groups:
24 paths, 15 needing review and zero checked-key mismatches. Distinct evidence
was checked within each group, not globally; no fresh SQL query was run.
Other paths, global key uniqueness and complete graph-property coverage remain
unverified. This does not demonstrate data-agent graph execution or close a gate.

## Applying the lesson safely

For a different demo, never copy the pilot's resource IDs, endpoint, timestamp,
lineage or encoded definition. Discover and inspect the target's native
bindings and current supported definition format with the current specialist.
Export and diff the complete definition, preserve its lineage, columns,
relationships, rules and existing native metadata, and obtain explicit
approval for any write. The observed `ONT_` fields are undocumented and may
change; don't treat these placeholders as a ready-to-submit payload.

After the final write, read back and compare the actual source identities and
mappings, then inspect every entity's native properties and graph eligibility.
Reselect only unresolved source columns. API success or annotation presence
alone does not prove binding health. Separately approve materialization and
validate actual graph properties, edges and multi-edge traversal against SQL
using the [graph query handoff](graph-query-handoff.md).

## Provenance

The later private `.pilot-evidence/weston-proposal-briefing` archive contains
the completed report, graph revision, original create and submitted update
bodies, their decoded definitions, readback and manifest. Canonical JSON hashes
of both request bodies matched the recorded intent hashes, not necessarily
the exact HTTP wire bytes; all 30 submitted
and 30 returned decoded parts matched their manifest hashes and extracted files.
The earlier, separate private handoff retains the intent, receipt, assessment
and readback but did not include the submitted body. Neither archive is copied
into this repository: both contain live identities and must remain private.
The observations are historical evidence, not proof of current API support,
complete graph acceptance, a completed Fabric IQ gate or presenter independence.
