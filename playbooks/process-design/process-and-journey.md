---
asset_id: DT-28
title: "Process design playbook: journeys, handoffs and continuity"
version: "0.1.0"
content_type: design_playbook
status: draft_for_review
owner: Double FW
language: en-GB
license: MIT
default_retrieval: false
scope: "Design of service, customer, employee and delivery processes; no new mandatory lifecycle, legal requirements, approved operating workflow or permission for automation."
source_map: ../../sources/batch-04-source-map.json
source_ids: ["SRC-SO01","SRC-MM02","B4-REF-06","B4-REF-09","B4-REF-11","B4-REF-17","B4-REF-20","B4-REF-05"]
editorial_decisions: ["ED-01","ED-02","ED-03","ED-04","ED-07","ED-08","ED-13","ED-14","ED-16","ED-17","ED-18"]
framework_references: ["Rams (interpretive adaptation)","POURS (proposed)","Synchronistic Design (source v0.1 draft)","Terminology and Principles (pinned proposed adoption)"]
evidence_status: source_grounded_guidance_not_validated_outcome
---

# Process design playbook: journeys, handoffs and continuity

**Draft for review · DT-28** — Turn human intentions and organisational promises into coherent journeys across channels, teams, suppliers and agent-assisted actions. This is proposed consolidated guidance, not adopted policy or validated outcome evidence.

## Start at the human outcome, not the internal workflow

Use this playbook when a service or process spans interactions, teams, channels, devices, suppliers or people. Ask what people need to do, enjoy or influence, rather than equating a process endpoint with experience. Orient around the actual values and promises, different people and contexts, enabling tasks, ordinary and failure paths, timing and decisions. Read [Synchronistic principles](../../foundations/synchronistic-design/aligning-promise-intention-and-experience.md), [operating cycle](../../operating-model/alignment-and-routing/synchronistic-operating-cycle.md), [product/service architecture](../../design-disciplines/product-and-service/capability-and-whole-experience.md) and [whole customer relationship](../../applications/customer-and-commercial-experience/whole-relationship.md). The last uses C00–C10, the specialist customer lifecycle. Use actual employee work goals and relevant work/task evaluation for internal systems; do not assume those lifecycle identities are interchangeable with programme runbook stages.

## 1. Frame the scope and model the current reality

Identify the people initiating, being served, contributing, directing, assisting, receiving and affected; preserve their choices and roles, rights and privacy. Include those who cannot enter or continue a current route. Describe actual starting conditions and prerequisites including authentication, access, device/data/time, training, information and other support. Distinguish observed process, documented policy, intended design and inferred or hypothetical steps; inspect actual configured state where available. Establish the person's intended outcome and how it relates to the actual organisational value. Capture source requirements and relevant IDSO outcomes, plus scoped experience goals. Do not automatically label a slow or divergent route as user error.

Map complete journeys and non-linear paths, including changes of mind, pause, refusal, resume, cancel, recurrence, interruption, alternative modes/channel or assistance, failures and remedy. Document dependencies and waiting points, repeated submissions, lost context, inaccessible entry, unavailable support and what decisions become irreversible. Where an internal process is modelled, include enabling tasks, support and cumulative burden; use relevant work-analysis owner methodology for actual work evidence.

## 2. Define touchpoint and handoff contracts

For each consequential step create a record linking human purpose, available choices and intended result to the actual responsible function/system. A flowchart is useful only if it preserves meaningful state, ownership and conditions. The contract is a design proposal until implemented and verified.

| Field | Question |
| --- | --- |
| Purpose and scope | What needs to be possible, for whom, at this moment? What actual promise or requirement supports it? |
| Entry/context | What has happened so far? What meaningful information, authority, capability, supported setting or choice is needed? |
| Information and action | How can the person understand, choose, act, inspect and correct through relevant routes? What meaning and consequences must survive a change of mode? |
| State and timing | What is pending, confirmed, failed, unknown, stale or reversible? What must arrive before the person's opportunity closes? |
| Handoff to next owner | What necessary context, preferences, evidence and effective permissions can be shared appropriately, with which receiving function? What confirms that they accepted responsibility? |
| Failure/support | What if the dependency, approval, tool, supplier, content, payment or contact route fails? What remains available? How does the person stop, recover, seek help and challenge? |
| Evaluation and responsibility | What observable technical, functional and emotional evidence and comparison are needed? Who owns correction, actual decision, monitoring and review? |

Handoff is not merely transmission: confirm that the recipient can act and understands effective authority, current state, timing and outstanding issues. Do not unnecessarily disclose or require repeated explanation of needs. In a transition that changes the audience or purpose, verify appropriate consent/authorisation and share only necessary context. The person must be able to understand status and recourse. Consult the pinned [foundation glossary](https://github.com/Double-FW/Terminology-and-Principles/blob/2cda0c2457e5283b38b7fadd1100ce3e0aa276ec/glossary/foundations.md) for Comparable experience (DFW-T0006), Equivalent experience (DFW-T0007), Access need (DFW-T0008) and Preference (DFW-T0009). These entries are proposed for owner review; D02 is a scoped approved distinction, not blanket approval of entry wording. A preference can be essential for participation in context, and an alternative is not evidence of equivalence merely because it reaches the same endpoint. If a state is unknown, do not retry a consequential action blindly.

## 3. Explore an improved process

Compare actual candidate journeys and customer/employee routes through relevant contexts, preferences and desired assistance. Identify meaningful complexity (a necessary decision, commitment or specialist skill) and incidental complexity (re-entry, inaccessible prerequisites, ambiguous labels, unexplained delays, separate support burden). Preserve people's control, clear expectations, useful familiarity and appropriate timing. Simplify the process without losing its purpose or right to choose, review and refuse. Design interaction, communication, service and organisational behaviour together. Do not require identical presentations or a single mandatory sequence. For a constrained route, document the consequence to the person, owner, alternative and what needs evaluation.

Use [design execution](../design-execution/design-brief-and-review.md) for touchpoints and [ethical interaction](../../design-disciplines/ethical-interaction/choice-integrity-and-agency.md) to challenge forced decisions and barriers. For agents use [DT-32](../../applications/people-and-agents/experience-application.md): consent and mandate are specific, material commitments require appropriate authority, direct routes remain available, feedback reflects actual state, and affected people can seek remedy. Use [decision rights](../../operating-model/roles-and-decision-rights/authority-and-responsibilities.md) for the authority of organisational automation. Design for interruptions and tool failures without claiming reversal is always feasible.

## 4. Specify and plan verification before adoption

Return the scope and current/proposed journey; meaningful state and decision map; dependencies, ownership and handoff contracts; considered alternatives and rationale; unresolved questions and rights/authority scope; source-backed requirements and intended outcomes; tests/evidence needed; action, receiving owner and review. Keep physical and digital service contexts realistic. Define comparable experience dimensions and evidence for actual route availability, delay, task completion/quality, effort, understanding, independence, choice, privacy, dignity, satisfaction or participation as relevant. Distinguish technical QA from task observations and actual reported experience; use [DT-09](../../methodology/comparative-evaluation/comparing-design-approaches.md) and [DT-22](../../outcomes-and-evidence/evidence-and-claims/assessment-and-evidence.md). A simulated path or successful message transport does not prove a usable service.

Use the six-part reasoning cycle for material questions, existing [programme stages](https://github.com/Double-FW/Accessibility_Programme_Runbooks/blob/993b28a522544dbf879cd0a9152e48656f73bcd5/framework/programme-cycle.md) P01–P09 when adopted, and the local delivery system. Identify verified receiving owners, operational capacity, actual escalation, interim access, correction, rollback/recovery and retest. Use [learning and monitoring](../../outcomes-and-evidence/continuous-improvement/learning-and-monitoring.md) for cumulative changes and complaints. A decision to release requires human approval and recorded evidence, not a generated flow.

## Illustrative journey and reusable instruction

A customer arranging a delivery wants to change a preferred delivery time after checkout. Initial contact, confirmation email, account and support should reveal the actual commitment and available changes. Map whether payment, stock, shipment and carrier states permit a correction, the deadline, what happens if the change is unknown, how support receives necessary context, and how the person verifies a real update. Propose a route with accessible choices, fair availability, confirmation of actual state, and a recovery path. Compare effort, privacy, control and confidence. No live service, reported customer or approved workflow is represented.

> Map the stated service purpose, actual promises, people, context and important goal. Distinguish intended versus observed journeys and dependencies. Identify material choices, state, context, timing and transitions, alternate routes, user-controlled adaptation, appropriate privacy and failure/recovery. Provide a handoff contract and accountable roles, testable intended outcomes, applicable owner guidance, comparison evidence needs and unresolved issues. Record actual permission and approval boundaries; do not execute merely because a process has been proposed.

Use [the templates](../../templates/design-and-evidence-records.md) and [governance playbook](../governance/design-governance.md) for decision and review.

## Source and evidence boundaries

Use the [pinned section-level source map](../../sources/batch-04-source-map.json) for source identity, use, scope and exact section locators. No new actual participant, legal, conformance, approval or live operational result is claimed. Keep specialist ownership and source status. Exclude this draft from default production retrieval.
