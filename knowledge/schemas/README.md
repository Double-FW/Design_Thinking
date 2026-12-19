# Local knowledge contract and constitutional dependency (DT-36)

**Draft for review · 19 December 2026.** Metadata-only proposed adoption. The [manifest](../../repository.yaml) declares guidance authority; the [dependency lock](constitutional-lock.json) pins Terminology and Principles commit [2cda0c2457e5283b38b7fadd1100ce3e0aa276ec](https://github.com/Double-FW/Terminology-and-Principles/tree/2cda0c2457e5283b38b7fadd1100ce3e0aa276ec), ontology 3.0.0, principle registry 1.0.0 (in review). Approval remains required; a validated schema does not approve content, establish applicability, validate evidence or give an agent permission.

## Owning representations

- 34 Markdown guides remain the owning draft representations. Their local DT IDs and section IDs are not constitutional object IDs. [Task-routing registry](../registry/task-routing.json) is the explicit allowlist and editorial relationship map; provenance maps retain original source identities and sections. Route associations, contextual tags and principle mappings are proposed, not approved applicability judgements.
- A section is indexed as a view of the exact document revision, with literal heading and line range and a deterministic local section ID. If a heading changes, review its identity and explicitly migrate references; never substitute a similar ID. IDSO-01–20 are source identities in DT-20; the index extracts entire outcome records, with exact origin and source status, not a new constitutional Outcome record or a duplicate editable dataset.
- The 26 [historical-reference](../../historical-reference/README.md) copies are explicitly separate and never default/current retrieval. The 14 source redirects are metadata only. Never ingest original pointers, source maps, templates as actual evidence, development artefacts or arbitrary connected files as active guidance.
- Structured constitutional objects belong in [objects](../objects/metadata-only.json). This metadata-only bundle is empty; don't invent Claim, Evidence, Assessment, Finding, Risk, Control, Recommendation, Decision, Outcome, Comparable Experience or entity records from prose or blank templates. Actual authorised project records should live in protected organisational systems. Use the exact owning schemas and permitted directed relationships; check applicability, confidence, status, provenance, approval, limits and review. No local core vocabulary or extensions introduced. The owner’s principle registry is separate, at the pinned commit.

## Local contracts

[Routing schema](task-routing.schema.json) describes guide registry records and task routes; [section schema](section.schema.json) describes a generated design-section view. Both are scoped local implementation contracts, not constitutional entity types. See the [tooling guide](../../tooling/README.md) to validate and build.

At review time verify metadata (ID, title, type, owner, version, authority, status and scope); source attribution, licence and immutable origin; contexts and task routes; intended outcomes, rationale, assumptions, limitations, evidence status and review trigger; any original framework IDs; relevant owning specialist references and supporting/challenging evidence. Keep local knowledge status distinct from source status and from assessment/decision vocabularies. A route or section reference does not establish a fact or binding duty.

All 34 guides are draft_for_review / default_retrieval false; this release candidate deliberately produces no production content. Review is explicit. Promotion must be a subsequent approved change to actual content status, reviewed scope, owner, decision/approval reference and allowlist plus updated validation/retrieval tests; never flip default merely because a PR merged. An approved repository manifest is not approval of each source.

## Validate against the constitutional owner

Supply an exact checked-out (or independently downloaded and hash-verified) upstream dependency set matching the lock. The local validator verifies locked files, passes the host manifest and empty bundle to the owner's validator and checks IDs referenced in local metadata against the actual registry. Do not vendor a second mutable ontology, edit upstream schemas here or fetch moving branches at runtime. Formal adoption and a nonempty graph require a separate owner-reviewed release.
