---
asset_id: DT-22
title: "Assessment, evidence and claims"
version: "0.1.0"
content_type: evidence_guidance
status: draft_for_review
owner: Double FW
language: en-GB
license: MIT
default_retrieval: false
scope: "Evidence governance for design and research; not a legal evaluation method, new controlled vocabulary, or approval of a specific product or claim."
source_map: ../../sources/batch-02-source-map.json
source_ids: ["SRC-KB03","SRC-KB06","SRC-KB07","SRC-ED08","SRC-ED14","B2-REF-02","B2-REF-06","B2-REF-08","B2-REF-09","B2-REF-13"]
editorial_decisions: ["ED-02","ED-04","ED-05","ED-07","ED-09","ED-11","ED-12","ED-13","ED-16","ED-17","ED-18","ED-19"]
framework_references: ["IDSO Layer 2 (source vocabulary)","POURS (proposed, distinct SX categories)","Terminology and Principles (scoped proposal)","Synchronistic Design (separate model states)"]
evidence_status: source_grounded_guidance_not_validated_outcome
---

# Assessment, evidence and claims

**Draft for review · DT-22** — Maintain reconstructable evidence, independent outcome and requirement findings, appropriate decisions and bounded claims. This is proposed consolidated guidance, not validated experience evidence or adopted policy.

## Evidence serves a decision, not a preferred answer

A meaningful design decision needs a reconstructable relationship between the person's intention, requirements and expected outcomes, what actually happened, people's reported experiences, limitations, interpretation, recommended change and the authorised decision. Design thinking is not design for compliance alone. It also does not suspend applicable requirements or replace assurance. Keep authorities, claims and states separate. Start with [the three dimensions](../../foundations/experience-quality/three-dimensions-and-pours.md) and [the outcome framework](../outcome-framework/service-outcomes.md).

## Distinguish what the record means

The following are working explanations for using the evidence chain; they do not establish replacement constitutional definitions. Consult the pinned Terminology and Principles owner for registry entries, statuses and adoption scope.

| Record or concept | What to retain |
| --- | --- |
| Intended outcome or requirement | The meaningful capability or externally/internal specified condition, identifier and source, scope and applicable authority. |
| Evidence | Actual observation, measurement, test result, implementation, participant account, trace or authorised source, with method, version, context and limits. |
| Finding | A bounded interpretation of the evidence against a specified question or criterion. Retain supporting and contradictory evidence. |
| Hypothesis or interpretation | An explanation or expected effect that may need testing; do not present as an observation. |
| Issue or defect | A documented barrier, failed required behaviour, or other problem with scope and consequence; identify the applicable classification and owner. A recommendation is not automatically a binding requirement. |
| Recommendation | Proposed action, alternatives, intended effects, assumptions and evidence needed. |
| Decision | Authorised choice, accountable owner, rationale, constraints, approvals, review triggers, outstanding issues and permitted scope. |
| Claim | An assertion to an audience whose content, scope, supporting decision and evidence must match. Do not report the intended design or proposed change as a demonstrated result. |

A single technical test is evidence in its scope. A narrow manual finding, assistive-technology check, participant account or experiment may address other questions. No one proves the whole experience. Preserve whether a test was executed, what was covered and whether findings were sufficient; missing evidence is not success. Avoid promoting local words like “must” into legal obligations unless relevant source authority and applicability have been established.

## Distinct layers and state vocabularies

The source EAA architecture distinguishes Layer 1 scope and applicability, Layer 2 organisational outcomes (IDSO), and Layer 3 requirement conclusions and claims. Design Thinking uses Layer 2 as an evaluation framework, not as an EAA clause list. Actual legal scope, requirement conclusions, assessment and conformity decisions follow the owning EAA guidance, applicable law, standards and authorised review. A technical finding, a positive task result, a participant feeling and a quality judgement can coexist without being interchangeable.

Apply the IDSO finding values **exactly** to selected IDSO outcome records, with justification and evidence:

| Source value | Meaning in the defined scope |
| --- | --- |
| `supported` | Sufficient evidence supports the outcome for the stated people, tasks, contexts, release and period. |
| `partly supported` | Supported in some defined areas; material differences or limitations remain. Split the scope where possible. |
| `not supported` | Evidence shows that the outcome is not achieved in some or all of the defined scope. |
| `insufficient evidence` | Evidence missing, stale, contradictory or too limited for the finding. |
| `not evaluated` | Outcome selected but evaluation not completed. |
| `not relevant with rationale` | Outcome does not materially relate to defined purpose or decision; retain approved rationale, not mere lack of evidence. |

The [owning migrated draft](../outcome-framework/service-outcomes.md#interpreting-outcome-findings) contains the complete original definitions, relationship to legal requirement conclusions and stop conditions. Do not map values automatically to WCAG results, EAA findings or conformance labels. `not relevant with rationale` for an outcome does not establish legal non-applicability. A source SX experience record may use `not assessed`, `evidence incomplete`, `barrier observed` or `outcome observed in stated conditions`; those are not IDSO statuses or legal conclusions. Other owners use distinct alignment, assessment or record lifecycle states (Synchronistic Design, LGIR+S, the constitutional registry); preserve each owner's explicit identity and vocabulary. No new universal state enum, roll-up or automatic crosswalk.

## Build a reconstructable chain

For a material decision:

1. Identify purpose, human context, intended outcome and selected outcome ID; define acceptance conditions and criteria, separately applicable authority sources and requirements.
2. Choose methods that can address each question, scope and evidence need. Define actual version, environment and period, input/output modes and relevant people. Include complete journey and material contexts; do not treat lack of test coverage as non-relevance.
3. Collect evidence responsibly. Keep actual technical and system observations, behavioural outcomes, reported experience and equity comparisons distinct, with privacy and permission boundaries. Record instrumentation, sample selection, denominator, limits and uncertainties.
4. Interpret findings in their scope. Preserve negative or under-represented cases, non-entry, disagreement, material limitations and unresolved contradiction. Record where further evidence is necessary.
5. Identify issues, candidate design changes, impacts, alternatives and decision routes. Source-specific requirements and findings remain visible, including if an organisational owner considers a valid exception, departure or alternative; an exception is not a successful outcome.
6. Obtain the appropriate human review and decision, document rationale, permitted claim and scope, action owners, triggers and retest. Check whether the change affects other routes or groups. Do not claim approval from an AI-generated review.

A technical pass cannot establish satisfaction or equivalence. A favourable satisfaction finding cannot establish technical conformance. An outcome record links relevant legal evidence only through the applicable governed procedure. Route requirement, safety, legal, assurance and claim questions to the responsible owner, including the [Double FW EAA guidance](https://github.com/Double-FW/European-Accessibility-Act-EAA-Compliance-Approach) for EAA questions and [QA Accessibility Testing](https://github.com/Double-FW/QA_Accessibility_Testing) for applicable assessments; do not independently determine law, certification, release or exceptions here.

## Contradictions are information

If evidence disagrees, do not remove one finding or average it away. First compare actual task, context, version and scope, method quality and competence, participant or input differences, and true system outcome. A test may answer a different question, the study may miss an affected group, or the findings may reflect a genuine difference in the experience. A high confidence rating can coexist with a wrong decision; an accessible control can exist within a coercive or confusing service flow; a service may have a correct end state but force unwanted dependence. Record both and consider disconfirming evidence. Make only the bounded conclusion supported, and identify the next decision-relevant evidence.

Where interactions concern asymmetric choices, cancellation, hidden commitments, repeated prompting, consent or obstructed recourse, inspect the complete journey and actual affected outcomes alongside technical checks. Use the source interaction-based exclusion guidance to frame questions about informed choice, symmetric effort, context, correction, predictable control and vulnerability. Route pattern-specific design guidance to the draft [DT-15 ethical interaction guide](../../design-disciplines/ethical-interaction/choice-integrity-and-agency.md), using the pinned interaction-based exclusion source; record behaviour and consequences without inferring malicious intent, legal breach or vulnerability from an interface.

## Stop before making a positive or broad claim

Do not describe an IDSO outcome as supported when material scope or actual definition of success is missing; proxies or automated evidence are used for an unaddressed behavioural or experiential question; material differences/negative cases have been concealed; forced support is described as autonomy; unavailable or inaccessible alternatives are claimed equivalent; satisfaction conceals failure, unequal effort or lost choice; synthetic persona/model walkthrough is passed off as actual user evidence; or missing evidence is reported as success. Do not use an outcome result to make a legal or conformance claim without the applicable authority and controls.

Where a baseline alternative or departure is considered, identify the governing authority, permitted route, original baseline and alternative, affected people and material consequences, less exclusionary options, evidence, remaining disadvantage, review and decision owner. Preserve failed standard results separately; no reinterpretation of an applicable failure as a pass because user experience is positive. Only authorised reviewers can approve a permitted decision route. A team cannot adopt a new threshold merely to pass a design. Specific legal assessment, alternative technical solution, exception and conformity routes are owned elsewhere.

## Evidence and claims in agent-assisted work

LLMs, agents, RAG and MCP consumers can organise supplied observations and authorised evidence, map relationships, identify contradictions, propose hypotheses and comparisons, retrieve source definitions, prepare an issue or draft a decision record. They must preserve the precise source status, scope, version and limits. A generated report is not independent corroboration; multiple derived chunks from one source are not multiple studies. Do not infer emotion, medical identity, prevalence or legal conclusions from interactions, screenshots, settings or aggregate usage.

A real data-driven collective persona may express evidence-backed patterns and documented opinions in a defined group, following [DT-08](../../methodology/research-and-co-design/research-planning-and-participation.md#build-and-govern-a-data-driven-collective-persona). Generated persona responses remain synthetic hypotheses. No generated statistics, fabricated quotes, inferred private information or additional participant records. Use only authorised inputs for the specified purpose; preserve data boundaries and review rights.

If asked to assess the success of a design with only a screenshot, record what the screenshot directly shows, design hypotheses, material untested behaviour and evidence required. If supplied a test report, retrieve its stated scope and result; do not convert expected or unexecuted tests to actual evidence. If asked to release, approve an exception, claim conformance or certify a brand outcome, assemble scoped evidence and refer to the authorised decision owner. Do not execute without mandate.

## Decision handoff

Use the source [IDSO outcome finding template](../outcome-framework/service-outcomes.md#outcome-finding-template) for selected outcomes; include separate record links for requirements, evidence, findings, interpretation, recommendations, decisions and claims. Preserve exact source status, adverse results, scope, confidence rationale, what cannot be concluded, owner, review/retest trigger and permitted claim. Retain protected data outside publicly shared method or training corpora. The [operating cycle](../../operating-model/alignment-and-routing/synchronistic-operating-cycle.md) and [working templates](../../templates/design-and-evidence-records.md) provide draft alignment states and preparation records. The future registry and validated structured contract will supply schema and validation details; do not invent them here.

This is proposed design-evidence guidance supported by Double FW sources and agreed editorial decisions. It is not an assessment of an actual product, user study, legal conclusion or deployment.

## Consolidation sources and provenance

The [section-level source map](../../sources/batch-02-source-map.json) records exact pinned revisions, Git blob identities, inclusive heading line ranges, source roles and retained scope. [Agreed editorial decisions](../../planning/Editorial_Decisions_and_Resolutions.md) govern source treatment. The five original repositories and independent specialist sources remain unchanged.

- [SRC-KB03 — Accessibility-and-Inclusive-Design-Knowledge-Base / Stop_Counting_Start_Designing_Rethinking_Accessibility_Metrics.md](https://github.com/Double-FW/Accessibility-and-Inclusive-Design-Knowledge-Base/blob/afb911d2e33094491040604fffc83e1de052f39d/Stop_Counting_Start_Designing_Rethinking_Accessibility_Metrics.md) — Four measurement layers and source limits.
- [SRC-KB06 — Accessibility-and-Inclusive-Design-Knowledge-Base / UX_and_Accessibility_as_Connected_but_Distinct_Disciplines.md](https://github.com/Double-FW/Accessibility-and-Inclusive-Design-Knowledge-Base/blob/afb911d2e33094491040604fffc83e1de052f39d/UX_and_Accessibility_as_Connected_but_Distinct_Disciplines.md) — Different claim types and AI evidence safeguards.
- [SRC-KB07 — Accessibility-and-Inclusive-Design-Knowledge-Base / When_WCAG_Is_Not_Enough_Dark_Patterns_and_Interaction-Based_Exclusion.md](https://github.com/Double-FW/Accessibility-and-Inclusive-Design-Knowledge-Base/blob/afb911d2e33094491040604fffc83e1de052f39d/When_WCAG_Is_Not_Enough_Dark_Patterns_and_Interaction-Based_Exclusion.md) — Interaction integrity, whole journey and escalation; no accusation.
- [SRC-ED08 — Inclusive_and_Effective_Design / EAA Annex 1 — Training Dataset (Websites & Online Applications).md](https://github.com/Double-FW/Inclusive_and_Effective_Design/blob/b3b3b89ba85d191b66158d8220a4dfad76b5a67d/EAA%20Annex%201%20%E2%80%94%20Training%20Dataset%20(Websites%20%26%20Online%20Applications).md) — Superseded EAA dataset is routing only. **Routing only.**
- [SRC-ED14 — Inclusive_and_Effective_Design / Inclusive_Digital_Service_Outcome_Dataset.md](https://github.com/Double-FW/Inclusive_and_Effective_Design/blob/b3b3b89ba85d191b66158d8220a4dfad76b5a67d/Inclusive_Digital_Service_Outcome_Dataset.md) — Preserve original finding vocabularies, boundary from legal conclusions, stop and decision conditions.
- [B2-REF-02 — POUR-for-Branding-Systems-and-CX / Satisfactory_Customer_Experience_Outcomes.md](https://github.com/Double-FW/POUR-for-Branding-Systems-and-CX/blob/0b6a6998f9c05edcf6f883bced334f178148c6f7/Satisfactory_Customer_Experience_Outcomes.md) — SX evidence vocabulary distinct, not legal conclusions.
- [B2-REF-06 — Terminology-and-Principles / governance/ONTOLOGY.md](https://github.com/Double-FW/Terminology-and-Principles/blob/2cda0c2457e5283b38b7fadd1100ce3e0aa276ec/governance/ONTOLOGY.md) — Maintain constitutional concepts/relations without new registry.
- [B2-REF-08 — European-Accessibility-Act-EAA-Compliance-Approach / guides/02-requirements-and-assessment.md](https://github.com/Double-FW/European-Accessibility-Act-EAA-Compliance-Approach/blob/5a1945a77f45c588596151f9d3ad02caa6aab4c9/guides/02-requirements-and-assessment.md) — Route technical and evidence scopes, no automatic legal conclusion.
- [B2-REF-09 — European-Accessibility-Act-EAA-Compliance-Approach / guides/05-evidence-conformity-and-claims.md](https://github.com/Double-FW/European-Accessibility-Act-EAA-Compliance-Approach/blob/5a1945a77f45c588596151f9d3ad02caa6aab4c9/guides/05-evidence-conformity-and-claims.md) — Owning legal decision boundary; not a legal assessment.
- [B2-REF-13 — Data_Ethics_and_Disability / Ethical and Inclusive Use of Data Relating to Disabled People.md](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/0286f4de6aac49de54260b6ebf7888a1c075d3c3/Ethical%20and%20Inclusive%20Use%20of%20Data%20Relating%20to%20Disabled%20People.md) — Privacy and training boundaries.
