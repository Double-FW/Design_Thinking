# Wider Double FW reference migration — review register

**19 December 2026 · Review-only migration, not production cutover**

The owner authorised preparation of the wider reference migration. Public inventory covers 45 downstream public repositories, excluding Design Thinking and its five source repositories. 1,761 tracked UTF-8 files were scanned at verified main revisions; 21 repositories contained 326 matching lines. The [public inbound register](public-reference-register.json) records original locations, proposed destinations, classification, validation limits and draft pull request where applicable. Private repository details are excluded.

**Repository rename, 23 December 2026:** the AAET entry in the 19 December inventory retains the repository name recorded at the time of that scan. Its current canonical destination is [AAET — Agent-assisted Accessibility and Experience Testing](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing). Use this destination for new references; preserve the recorded historical commit, source identity and inventory counts. This update does not establish a new scan or migration cutover.

19 public downstream draft PRs have been opened. The two remaining public repositories with references contain only retained source provenance (AI Accessibility Maturity Model and AVMSD). Historical RAG source bodies and pinned IDs are preserved; current-discovery editorial notes mark Design Thinking as draft for review. Design Thinking does not yet replace canonical IDSO v1.0 or establish production authority. Terminology and Principles remains the authority for shared definitions. No consumer PR has been merged. No HF workflow or publication configuration has changed. Independent agent validation and adopted production routing remain outstanding.

## Public review queue

| Repository | Draft PR |
| --- | --- |
| Accessibility_Demographics | [#3](https://github.com/Double-FW/Accessibility_Demographics/pull/3) |
| Accessibility_Programme_Runbooks | [#4](https://github.com/Double-FW/Accessibility_Programme_Runbooks/pull/4) |
| Accessibility-Champions | [#5](https://github.com/Double-FW/Accessibility-Champions/pull/5) |
| Accessible_Branding_Systems | [#5](https://github.com/Double-FW/Accessible_Branding_Systems/pull/5) |
| Cosmos-UX-Design | [#143](https://github.com/Double-FW/Cosmos-UX-Design/pull/143) |
| Deceptive_Patterns_and-Inclusive_Experience_Evaluation | [#8](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation/pull/8) |
| EU-Web-Accessibility-Directive_EN301549 | [#2](https://github.com/Double-FW/EU-Web-Accessibility-Directive_EN301549/pull/2) |
| European-Accessibility-Act-EAA-Compliance-Approach | [#5](https://github.com/Double-FW/European-Accessibility-Act-EAA-Compliance-Approach/pull/5) |
| Fair_Trade_UX_design_system | [#27](https://github.com/Double-FW/Fair_Trade_UX_design_system/pull/27) |
| Global_Accessiblity_Regulatory_Requirements | [#4](https://github.com/Double-FW/Global_Accessiblity_Regulatory_Requirements/pull/4) |
| Inclusive_customer_lifecycle_mapping_and_flow | [#5](https://github.com/Double-FW/Inclusive_customer_lifecycle_mapping_and_flow/pull/5) |
| Inclusive-Corporate-Events | [#3](https://github.com/Double-FW/Inclusive-Corporate-Events/pull/3) |
| Inclusive-Games-Design | [#7](https://github.com/Double-FW/Inclusive-Games-Design/pull/7) |
| Inclusive-Media-Interfaces | [#6](https://github.com/Double-FW/Inclusive-Media-Interfaces/pull/6) |
| LGIR-S-Agentic-Experience-Principles | [#10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/pull/10) |
| POUR-for-Branding-Systems-and-CX | [#4](https://github.com/Double-FW/POUR-for-Branding-Systems-and-CX/pull/4) |
| Public_Service_Design_System_Documentation | [#29](https://github.com/Double-FW/Public_Service_Design_System_Documentation/pull/29) |
| QA_Accessibility_Testing | [#15](https://github.com/Double-FW/QA_Accessibility_Testing/pull/15) |
| Terminology-and-Principles | [#6](https://github.com/Double-FW/Terminology-and-Principles/pull/6) |

## Validation boundaries

Exact changed Git blobs and resulting trees were checked against the local edits, and the proposed topic destinations were confirmed in Design Thinking main da02fb12555dc8c48a4ce286d3bc7c31cb706e82. LGIR+S repository integrity, Public Service design system agent route checks, programme runbook checks (12/12 fixtures), terminology glossary/constitution and deceptive patterns structured checks passed locally. POUR+S tests had the same one failure and two missing-dependency errors on the baseline and changed checkout; not a clean test result. CI, actual deployed retrieval, user research outcomes, HF consumers and production release readiness were not established. Source roles and proposal status must remain visible when the PRs are reviewed. Historical discovery URLs may remain in source snapshots, as provenance not live guidance.

This report is planning material and excluded from default retrieval. Review and merge downstream changes only as explicitly authorised. Re-audit at the merged revisions and verify consumer retrieval and dataset behaviour before declaring the cutover complete. The future role of the five legacy repositories remains undecided.
