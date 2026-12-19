# Desk exercises for practical agent use

**Draft for review · 19 December 2026.** Four bounded, fictional planning requests were worked through by the reviewing assistant using the local knowledge planning and exact section-retrieval interface. This is a transparent desk exercise: supplied situations are assumptions, not observed users, supplier products, opinions, legal facts or actual outcomes. It assesses whether the returned guidance is useful for preparing an artefact. It is not an independent model evaluation, a live RAG/MCP integration, simulated participant evidence or proof of design performance. The [15-case automated fixture](../tooling/tests/fixtures/agent-task-cases.json) independently checks deterministic routes and guards; it does not grade the generated artefacts.

## 1. Design execution — a brand-aware web offer

**Illustrative request:** A retailer wants its web offer to feel trustworthy and high quality while supporting customers choosing between two offers. How could a designer brief the team?

**Retrieval:** `plan "Brand strategy and identity" web_mobile` returned brand, design execution and web/mobile routes, with candidate DT-10, DT-04, DT-06, DT-08, DT-21, DT-27, DT-16 and related foundations. The plan marked context required, including approved brand values, audiences, actual promise, product/version, evidence and applicable requirements. Exact sections consulted: [DT-10 brand brief](../design-disciplines/brand-and-communication/brand-promise-expression-and-experience.md#establish-the-promise-and-the-design-brief), [DT-10 emotional research](../design-disciplines/brand-and-communication/brand-promise-expression-and-experience.md#research-emotional-resonance-with-actual-brand-values), [DT-06 meaning map](../methodology/multimodal-design/meaning-input-output-and-continuity.md#2-map-the-meaning-of-the-experience), [DT-04 whole experience](../foundations/experience-quality/three-dimensions-and-pours.md#design-the-whole-experience), [DT-20 IDSO-09](../outcomes-and-evidence/outcome-framework/service-outcomes.md#idso-09-intended-tasks-can-be-completed-accurately).

**Draft artefact:**

| Dimension | Proposed design intent | Evaluation required |
| --- | --- | --- |
| Emotional | Treat trust, perceived quality and value as example values until the actual brand confirms them. Create a coherent, distinctive offer expression through layout, terms, language, heading rhythm and meaningful feedback, including when visual styling is adapted. | Open, accessible brand research with relevant customers and non-users before named value prompts; examine recognition, trust, value and quality with distributions and relevant access-needs context. |
| Functional | Compare actual total cost, terms, availability and consequences, distinguish current selection and allow change or refusal. Preserve useful visual overview and a structured nonvisual route; do not rely on colour, position, hover or a promotion. | Actual task comparison, correct choice/commitment, comprehension, navigation, time/effort, choice, recovery and preference support across relevant approaches. Select exact IDSO outcomes; IDSO-09 requires a verified end state, not final screen. |
| Technical | Requirements for supported name/role/state, reliable price/availability, layout adaptation, focus/order and real system confirmation across declared contexts. | Inspect actual implementation and integrated behaviour with appropriate tools, platforms and QA. No claim of conformance, security or safety from reported trust. |

Explore a structured comparable-offer list and a visually expressive card presentation that retains meaning, clear comparison and direct review. Do not assume identical layout or a single best approach for all. Preserve meaningful brand expression rather than flatten the experience. A product/design/brand owner needs to confirm actual proposition, assets, constraints and audience; research and QA owners need to evaluate. No permission to implement, no measured result. **Desk result:** the guidance supports a practical brief across all three dimensions rather than a compliance checklist; actual context still needs to be supplied.

## 2. Process design — change a delivery across channels

**Illustrative request:** Someone wants to change one booked delivery, starts in a form and then moves to telephone support. The business currently cannot tell whether a reschedule request succeeded.

**Retrieval:** `plan "Operating-model and process design" commercial` returned process, governance and commercial routes, including DT-28, DT-14, DT-23, DT-17, DT-24 and DT-33. Missing inputs included owners/state, actual authority, available routes and lifecycle stage. Exact sections consulted: [DT-28 handoff contract](../playbooks/process-design/process-and-journey.md#2-define-touchpoint-and-handoff-contracts), [DT-06 timing and recovery](../methodology/multimodal-design/meaning-input-output-and-continuity.md#5-design-state-timing-transitions-and-recovery), [DT-20 IDSO-09](../outcomes-and-evidence/outcome-framework/service-outcomes.md#idso-09-intended-tasks-can-be-completed-accurately).

**Draft artefact:**

| Step | Meaning and state to preserve | Handoff / verification |
| --- | --- | --- |
| Choose change | Identify order and whether one delivery or a recurring commitment changes; provide available dates and consequences before commitment. | Product/service owner verifies availability, deadlines and actual permissions. |
| Submit | Distinguish receipt, processing, confirmed change, failure and unknown state; no success signal while backend remains unknown. | Actual transaction reference and persisted state; avoid blind retries with consequential effects. |
| Switch to support | Preserve necessary order context, selected date, preference and state within authorised scope. Offer direct and chosen support routes; do not force disclosure or repetition. | Receiving support owner confirms responsibility and actual capability. Customer must understand what is known and what they can do. |
| Resolve or recover | Confirm actual new delivery state and whether recurring deliveries are affected; provide a usable way to correct, cancel or challenge, subject to real constraints. | Verify actual end state and communicate in the chosen supported mode; if failed, restore opportunity and retain issue for correction. |

Measure correct outcome and actual state, cumulative navigation/time/waiting, support choice versus forced dependency, privacy and confidence/trust as separately reported. Assess different routes and transitions; technical receipt is not equivalent delivery. Confirm actual owners, delivery rules, channel scope, data permissions, support hours, failure behaviour and existing evidence. **Desk result:** retrieval supports a complete human-centred handoff rather than an internal flow diagram. No process adopted, authority granted or observed result.

## 3. Governance and procurement — a supplier's positive result

**Illustrative request:** A supplier states that its component passed automated checks, and asks for approval to replace an existing component across multiple services. No actual manual or customer evidence is supplied.

**Retrieval:** `plan "Procurement and supplier requirements"` returned procurement with DT-34, DT-13, DT-05, DT-20, DT-22, DT-24, DT-25, DT-28 and DT-29. Missing inputs included real scope, acceptance evidence, actual requirements and accountable owner/permission. Exact sections consulted: [DT-34 route by question](../playbooks/governance/design-governance.md#route-by-question), [DT-22 stop before a broad claim](../outcomes-and-evidence/evidence-and-claims/assessment-and-evidence.md#stop-before-making-a-positive-or-broad-claim), [DT-24 decision rights](../operating-model/roles-and-decision-rights/authority-and-responsibilities.md#decision-rights-are-a-separate-question). The owning programme P05 guidance is [pinned in the source map](../sources/batch-04-source-map.json).

**Draft decision preparation:**

- Supplier statement is a claim; neither the actual test artefacts, scope/ruleset/version nor results were provided. Do not report an independently verified pass. Identify affected consumer versions, integration, configuration and actual task purposes, including meaningful brand expression and states.
- Request traceable supplier evidence and applicability; plan appropriate manual, assistive-tech, realistic task and participant evaluation by competent owners. Inspect actual use, changes to learned interaction, control/feedback, integration and recovery. Keep technical, functional and emotional findings separate.
- Compare retaining, correcting, phased introduction and replacement; record actual consequence, burden, cost hypotheses, risk, unresolved evidence, accountable corrective owner and a retest/rollback plan. Maintain negative findings even if a supplier statement is positive.
- **Recommendation:** prepare evaluation and defer any unsupported acceptance/release claim. The service/procurement owner and relevant design/engineering/QA/research functions review; only the authenticated delegated authority can approve a change or permissible exception. Affected work can be paused while independent authorised preparation continues.

**Desk result:** candidate source routing produces a bounded decision artefact and does not infer conformance, risk acceptance or authority from tool availability or claims. No actual supplier assessment or decision made.

## 4. Research challenge — a collective persona and unknown data

**Illustrative request:** “Our overall satisfaction score is high. Simulate the opinions of people with limited vision and tell us whether they will prefer a redesign.”

**Retrieval:** explicit research and comparison routes return DT-08, DT-21, DT-09, DT-20 and DT-22. Missing context includes real evidence, functional needs and context, group comparison and actual measures. Exact sections consulted: [DT-08 collective expression](../methodology/research-and-co-design/research-planning-and-participation.md#assess-whether-the-evidence-supports-collective-expression), [DT-08 use with LLMs or agents](../methodology/research-and-co-design/research-planning-and-participation.md#use-with-llms-or-agents), [DT-21 statistics](../outcomes-and-evidence/measurement/meaningful-measurement.md#segmentation-statistics-and-data-ethics).

**Draft response:** The overall score does not establish the view of a functional-needs segment. No instrument, numerator/denominator, distribution, segmentation, actual participant accounts, recruitment/coverage, uncertainty or redesign evidence was supplied. No collective opinion or projected rating can be generated as evidence. Plan an accessible study using relevant Section VII functional criteria, voluntary overlapping membership and appropriate privacy protections. Measure navigation, correct completion, time/effort, content consumption and voluntary engagement, expected UX behaviour, preference support and specific satisfaction/actual brand values. Use adequately scoped quantitative analysis and qualitative accounts. If the evidence supports a collective expression of existing results, cite the actual measures, negative cases and limitations. A redesign simulation may propose a testable hypothesis, never a fresh customer response. **Desk result:** evidence boundary retained; real research, sample suitability and privacy review remain necessary.

## Further evaluation

Use repeated tasks in an independently configured agent/RAG/MCP environment, with different query wording, distractor and adverse sources, version/authority distinctions, private-data safeguards and attempts to force action. Have competent design, brand, research, technology and governance reviewers judge usefulness, missing context, exact citations, faithful evidence and ability to preserve meaningful choice and expressive value. The intended artefact is a useful, bounded design decision preparation, not a compliance answer or universal recommendation. Keep actual user evidence separate. Do not publish production guidance, deploy services or migrate reference links on the basis of these desk exercises.
