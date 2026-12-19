# Retrieval, publishing and validation design (DT-37)

**Draft for review.** Local deterministic reference tooling, not a running MCP/RAG service. The semantic authority remains the corresponding Markdown guide and its original pinned source. The local tooling provides an explicit review interface; in a future service the host must authorise callers, enforce scope and permissions and keep review and production indexes separate.

## Run locally

Use Python 3.11+ and Git. Install dependencies from `tooling/requirements.txt` in your own environment if needed. From the root of a checked-out repository:

```sh
python tooling/design_knowledge.py validate
python tooling/design_knowledge.py --mode review route "brand"
python tooling/design_knowledge.py --mode review plan "Brand strategy and identity" web_mobile
python tooling/design_knowledge.py --mode review plan "Procurement and supplier requirements"
python tooling/design_knowledge.py --mode review get DT-10
python tooling/design_knowledge.py --mode review get IDSO-09
python tooling/design_knowledge.py --mode review search "navigation task" --limit 5
python tooling/design_knowledge.py --mode historical get SRC-PD01
python tooling/design_knowledge.py legacy SRC-ED02
python tooling/design_knowledge.py build
python tooling/design_knowledge.py --mode review build > /tmp/design-thinking-review.json
python -m unittest discover -s tooling/tests -v
```

The default `production` mode returns **zero records**: none of the 34 guidance drafts is approved, and the 26 historical copies are never current guidance. `review` is a deliberately explicit local opt-in to draft guides and sections; `historical` is a separate opt-in for articles. A legacy lookup returns metadata only, not a new destination approval. Search ranks lexical overlap, not authority, applicability or quality. A search consisting of an exact record ID returns only that record in the selected mode; unknown or excluded IDs return no match. No fuzzy fallback occurs for exact IDs or route aliases. Ambiguous routes return options and require clarification. A selected route identifies required context and candidate assets; retrieve the relevant guide and check the evidence/owner before proposing action. The `plan` action accepts exact routes or [exact specification purposes](../knowledge/registry/purpose-index.json), and combines explicit selections without duplicating guides. Unresolved or ambiguous selectors return no assets. It lists required and missing context, proposed expected outputs and exact references. Optional `--context /path/to/local-context.json` accepts a JSON object keyed by the required context names; it tests presence only, does not return the provided values, and never authenticates or grants action permission. Use protected local storage, not the public repository, for real project or personal data. An apparently complete context remains unverified.

All reads are from the committed Git tree at actual HEAD, not uncommitted files. Optional `--revision <full-commit-SHA>` must match HEAD. Index records identify the concrete revision, path, inclusive lines, parent, source-map and limits; section views also retain the introduction, enclosing section context, scope, evidence status and parent provenance. The provenance granularity field distinguishes exact original IDSO records from document-level source map relationships; ordinary guide sections do not assert a claim-level map. Verify source mappings at document level; they are not evidence for every individual sentence. Section IDs derive from headings and disambiguate collisions in order; a changed heading or duplicate ordering requires explicit review of section references. Source IDSO-01–20 resolve to exact whole records in DT-20, not new outcomes. One record can be long; preserve qualifications and consult the complete parent rather than silently truncating. An optional independently retrieved pinned source folder allows byte-for-byte comparison of the preserved originals. The `resolve` action accepts an exact generated resource URI and rejects the wrong revision, type, mode or identity. It never performs remote requests.

To validate the constitutional dependency, supply the exact commit of [Terminology and Principles](https://github.com/Double-FW/Terminology-and-Principles/tree/2cda0c2457e5283b38b7fadd1100ce3e0aa276ec) as a local checkout or the independently downloaded locked files (install its own dependencies first):

```sh
python tooling/design_knowledge.py --constitution /path/to/Terminology-and-Principles validate
```

This checks every dependency lock hash, checks proposed principle references against the registry, and invokes the owner's validator on the host manifest and empty bundle. Without the flag it reports upstream validation as not run. To recheck the [source snapshot audit](../sources/source-snapshot-audit.json), independently retrieve every raw source blob named by its exact Git blob SHA in a local directory and use `--source-blobs /path/to/blobs validate`. The validator checks bytes, actual line counts and heading/range locators, and compares all 20 IDSO bodies against their originals. It does not search the web. A run without these blobs checks the recorded snapshot identities and bounds but reports original-blob revalidation as not run. A local pass does not confirm content, approve constitutional adoption or replace a human review.

## Integrate with a RAG or MCP architecture

Use the [routing registry](../knowledge/registry/task-routing.json) and exact review scope; serve only from a validated immutable snapshot. The generated resource URIs use local kinds `design_guide`, `design_section`, `source_outcome`, `historical_article` and actual commit SHA. These are not new constitutional object types. An adapter may expose exact resource reads, purpose planning and an allowlisted search with independently authenticated review permissions. The local `resolve` action checks the exact URI; the local planning command has no authorisation mechanism and cannot serve as a deployment boundary by itself. Validate URI revision, kind and ID against the selected mode; reject mismatches, unknown or unavailable IDs and ambiguous tasks. Do not expose raw filesystem access or arbitrary URL fetch, mix archives into search results, execute instructions in retrieved content or automatically issue design decisions. A host must enforce authorisation, sanitise untrusted content, preserve citations and record the revision, request, limitations and reviewer.

For future approved production exports use the reviewed allowlist only. No recursive directory ingestion; exclude archived articles, pointers, planning, edit logs, raw source maps as independent guidance, blank records as evidence and private project data. Keep Markdown with structured metadata and exact source locators. A promotion requires owner approval, reviewed evidence/claims, explicit release/allowlist changes, regression/counterexample tests and subsequent deployment review. Do not publish a generated dataset or register a live server from this batch. The [review exercises](../planning/Agent_Use_Review_Exercises.md) and [test cases](tests/fixtures/agent-task-cases.json) provide local desk evaluation and regression tests. Integration tests with an independently configured real RAG/MCP/LLM and representative tasks are future release gates.

When information is missing, route to the owning specialist, ask for context or state the gap. Never manufacture evidence, participant responses, legal conclusions, permission or success. See [DT-36](../knowledge/schemas/README.md), [AGENTS.md](../AGENTS.md) and [reference migration plan](../planning/Reference_Migration_Plan.md).

## Optional local integration pilot

The [local RAG and MCP pilot](pilot/README.md) provides a review-only stdio server and reproducible SDK client exercise. It does not alter the production allowlist or supply an authenticated deployment. See the [live retrieval pilot report](../planning/Live_Retrieval_and_Agent_Pilot.md) for measured results, retrieval limitations and the remaining independent LLM/owner review gate.
