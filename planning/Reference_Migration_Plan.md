# Reference migration and decoupling plan

**Direction agreed under ED-19 · 18 December 2026 · Implementation pending**

Design Thinking will become the wider Double-FW ecosystem's reference for the consolidated design knowledge after current sections have been authored, reviewed and validated. The five source repositories and their existing datasets and workflows remain intact. Their future role is deliberately undecided: the owner may maintain and align them with Design Thinking, retain them for other uses, or later archive them. Maintaining, deprecating, archiving, or altering their datasets/workflows requires a separate decision. This plan is not a migration execution report.

## Scope

The legacy sources are:

- [Inclusive Product Design Principles](https://github.com/Double-FW/Inclusive-Product-Design-Principles)
- [Accessibility and Inclusive Design Knowledge Base](https://github.com/Double-FW/Accessibility-and-Inclusive-Design-Knowledge-Base)
- [Inclusive and Effective Design](https://github.com/Double-FW/Inclusive_and_Effective_Design)
- [Inclusive Multimodal UX](https://github.com/Double-FW/Inclusive-Multimodal-UX)
- [Synchronistic Design Formal Operating Model](https://github.com/Double-FW/Synchronistic-Design-Formal-Operating-Model)

Decouple the rest of the Double-FW repository ecosystem from their **live design-guidance dependencies**. Replace current operational references to these sources with the relevant current Design Thinking section or record, not an indiscriminate replacement with the repository homepage. Retain immutable historical source/provenance links where they establish authorship, exact input, evidence, version, or editorial history. Mark those as provenance rather than current authority. The independent specialist repositories remain independently maintained.

## Sequence

1. Complete the approved knowledge assets and section-level source mapping, retaining stable source/framework IDs, exact locators and qualifications. Validate destination paths, headings and record IDs. Do not replace a live guidance link with an unimplemented candidate path.
2. Inventory inbound dependencies in the rest of Double-FW, within authorised access: Markdown, README/AGENTS, metadata, schemas, source maps, instructions, templates, prompts, indexes, RAG and MCP configuration, code and export allowlists. Include old root, blob, tree, raw file, encoded path, fragment and relative/structured references where present. Record repository visibility, source revision and locator, exact old URL, context (live guidance, version-pinned provenance, or ambiguous), destination section/record, mapping rationale, validation and owner.
3. For each operational reference, select the matching Design Thinking section. For multi-topic documents, split routes by topic; if no validated matching section exists, mark the item blocked and retain the operational dependency until resolution. For ambiguous or historical references, verify purpose and retain the pinned source when necessary. Do not expose private references.
4. Make cross-repository changes in reviewed PRs, prioritising agent root instructions and canonical routing registries, then guidance documents and dependent indexes/exports. Preserve source provenance and review states. Verify every edited link and anchor, test ID/path resolution, check default retrieval no longer selects the five as current general design authorities, and record actual merged changes and remaining unmatched links. Check affected HF consumers separately; a changed GitHub link does not update every dataset or application automatically.
5. Publish the new Design Thinking dataset only after the canonical export is validated and the owner authorises the actual publication setup. Existing dataset destinations and weekly workflows remain unchanged unless explicitly decided.
6. Review the long-term purpose of the five sources separately once the wider operational ecosystem is decoupled. Align/revise or retain them if useful; archive or deprecate only if separately approved.

## Proposed handoff register

For each observed inbound reference, store `consumer_repository`, `consumer_revision`, `consumer_path`, `locator`, `old_reference`, `reference_role`, `proposed_destination`, `source_asset_mapping`, `status`, `review_owner`, `validation_evidence`, and `change_pr` as applicable. Distinguish inventoried, proposed, blocked, verified, merged and retained-provenance; never count unexamined repositories or unresolved fragments as complete. The initial five-source [inventory](source_inventory.json) and [content register](Proposed_Content_Register.md) supply the source-side baseline but do not yet enumerate wider inbound references.

## Release gate

A reference cutover is complete only for the explicitly inventoried scope with confirmed destinations and merged consumer changes, or recorded and justified exceptions. A historic link remains valid historical provenance, not an alternative current design authority. This PR performs no downstream link edits, source repository modifications, workflow disabling, dataset publication or archival operation.
