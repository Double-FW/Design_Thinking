---
asset_id: DT-07
title: "Design practice: from human intention to design"
version: "0.1.0"
content_type: design_method
status: draft_for_review
owner: Double FW
language: en-GB
license: MIT
default_retrieval: false
scope: "Design across digital and physical products, brand, services and experiences. A design method, not a release decision process or a universal mandatory workflow."
source_map: ../../sources/batch-02-source-map.json
source_ids: ["SRC-PD07","SRC-PD06","SRC-ED11","SRC-ED13","SRC-ED19","SRC-KB06","B2-REF-03"]
editorial_decisions: ["ED-01","ED-02","ED-05","ED-07","ED-10","ED-11","ED-14","ED-15","ED-16","ED-17","ED-18"]
framework_references: ["Rams (Double FW interpretive adaptation)","Synchronistic Design (ten principles)","POURS (proposed)"]
evidence_status: source_grounded_guidance_not_validated_outcome
---

# Design practice: from human intention to design

**Draft for review · DT-07** — A repeatable, adaptable practice for defining outcomes, creating alternatives, prototyping, learning and improving the whole experience. This is proposed consolidated guidance, not validated experience evidence or adopted policy.

## Design for what becomes possible

Good design changes what someone can understand, do, choose, experience or express. Its purpose is not to demonstrate that a checklist is complete or that every product conforms to a particular aesthetic. Begin with the person's intention and the organisation's promise, identify meaningful capabilities and needs, then design the experience and the implementation together.

Use [Rams's principles](../../foundations/good-design/rams-multimodal-principles.md) as judgement questions and [the responsibility lens](../../foundations/good-design/indifference-and-design-responsibility.md) to challenge avoidable burdens. Use the [multimodal method](../multimodal-design/meaning-input-output-and-continuity.md) to protect meaning and choice. Functional success, emotional resonance and technical reliability are simultaneous design concerns. Do not turn them into a sequence or a compensatory score.

A design opportunity may be a better route, new capability, clearer communication, richer creative expression, discoverable choice, or removal of an unnecessary obstacle. For example, allowing a person to adjust how information is presented may enable use and improve the broader experience, without making every person select settings first. Treat this as a design hypothesis that needs evidence.

## The practical design cycle

Use the nine-step UX practice cycle from the source as a flexible working sequence. Return to an earlier step when discovery changes the problem. Scale effort with the scope, uncertainty, consequence and reach of the decision. The cycle does not mandate research at a fixed cadence or that every minor change requires a formal experiment.

### 1. Frame the human outcome

Write a brief before settling an implementation. Identify person, context, intended audience (including people not served now), task or expression, functional outcome, emotional aspiration and brand value, relevant technical constraints, cost of failure, and open assumptions. Explain why the capability matters and whose perspective is missing. Identify applicable obligations through the responsible route; a preferred design does not override them.

Useful brief stems:

- The person wants to achieve [purpose] while [circumstances].
- Success means [observable meaningful result] without [unnecessary effort, risk or dependency].
- The design should support [emotional expectation/brand value] through [specific behaviour], which needs [evidence].
- The assumption to investigate is [uncertain proposition]; if wrong, [potential consequence].
- The person should be able to recover by [route] without losing [work, context, privacy or choice].

Do not use one designer-authored persona as a proxy for the audience. Use [research planning](../research-and-co-design/research-planning-and-participation.md) to identify appropriate participation and evidence.

### 2. Map the experience as a story

Before drawing a final layout, describe arrival, purpose, choices, information and consequences, action, actual system or service response, recognisable end state, alternatives, recovery, and what happens when someone leaves and returns. Consider discovery, reading, presentation, support, errors, empty conditions, waiting, interruption and handoff. Test that the story is meaningful when entered from a deep link, email, alternate channel or previous encounter.

A visual overview and a sequence of nonvisual signposts can both express the structure. For a portal, can a newcomer tell what the organisation offers, where they are, where to search, what they can do and how to find their way back? If organisational priorities compete, preserve the person's purpose and routes rather than make them navigate departments.

### 3. Audit actions, cues and expectations

Affordances, signifiers, conventions, mapping, feedback, constraints and the person's conceptual model are central to UX. They are different:

| Concept | Use in practice |
| --- | --- |
| Affordance | What action is actually possible for this person, device and situation? A mouse-only action is not afforded to someone using another access method. |
| Signifier | What perceivable cue communicates action, meaning or state? It could be a label, structure, role, focus, voice, tactile or visual cue. |
| Convention | Which learned pattern makes interpretation predictable? Conventions vary across users, contexts and communities; provide a reason and test when departing from a useful one. |
| Mapping | Does control, choice and effect correspond to the person's expectations? |
| Feedback | Does the system convey what actually occurred, including pending, failed and changed states? |
| Constraints | Do boundaries reduce invalid or consequential actions without producing unnecessary dead ends? |
| Conceptual model | Can the person learn and predict how the product is organised and behaves? |

For each action record meaningful capability, available input, visual and nonvisual cues, convention, state and consequence, constraint, feedback and recovery. Check agreement: a clickable-looking decorative card that does nothing, an icon whose accessible name loses the action, or an announcement that identifies a link as a button are mismatches. A more prominent choice should not conceal important alternatives or make refusal disproportionate.

Review visual-first and nonvisual-first lenses together, without assuming two homogeneous populations. In visual presentation, consider hierarchy, grouping, attention, scanning, recognisable controls and adequate context. In sequential use, consider purpose before detail, meaningful headings and lists, direct access, state, logical attention and clear boundaries. In both, design for learning, discovery, informed choice, memory support and correction. People may switch, combine or prefer other modes.

Typography is part of interaction: character, reading function and delivery (text size, hierarchy, line length, spacing, translation and adaptability) all matter. Type and layout can signify hierarchy, but semantic meaning must survive changes in styling and mode. Evaluate real readable content, not a named font or a fixed universal size. Route detailed choices to [Accessible Typography for UX and Brand Systems](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems) and underlying cognitive matters to [Cognitive UX Design](https://github.com/Double-FW/Cognitive-UX-Design).

### 4. Create alternatives and prototype to answer questions

Explore more than one plausible way to deliver the same intended capability, including different representations, combinations of modalities, service routes and cues. Preserve meaningful brand or creative value rather than assume the simplest-looking option is best. Frame the design question, uncertainties and what evidence can change the decision.

| Prototype | Suitable questions | Limits |
| --- | --- | --- |
| Sketch, storyboard, static content | Purpose, layout, hierarchy, expression and service concept. | Does not implement real interactions, focus or assistive technology. |
| Interactive prototype | Navigation, expectation, sequencing, visible choice and consequences. | May not implement actual state, reliability, semantics or supported inputs. |
| Working code or service rehearsal | Interaction behaviour, semantics, input choices, state, timing, reflow, handoffs and recovery. | A controlled environment may not represent production conditions. |
| Representative content and real devices | Language, reading, comparison, identity, information richness, use with relevant settings and technologies. | Evidence remains bounded to chosen content, contexts and participants. |

Choose fidelity proportionately and make clear what is not implemented. Do not ask participants to imagine the actual behaviour of a control the prototype cannot perform. Test known requirements and established patterns before exposing people to avoidable defects; enable early discovery and co-design before solutions are fixed.

### 5. Observe realistic tasks

Describe goals in believable contexts without revealing the preferred control, path or answer. For example, ask a person to change a delivery because they will be away and find out whether future deliveries changed; do not tell them which menu or button to use. Use realistic data in a safe non-production context. Invite people with relevant varied needs and contexts, using their chosen combination of methods where feasible.

Observe directly, offer pauses and alternative ways to describe experience, avoid continuous think-aloud as a condition, and ask neutral questions. Facilitate without teaching a desired route, defending the design or withholding support when needed. Record prompts and assistance so they are not confused with independent action. See DT-08 for study design, ethics and participation.

### 6. Record what happened and what it meant

Separate observed behaviour, participant's account, system/technical evidence, interpretation, hypothesis, recommendation and decision. Record correct completion, context, assistance, time/effort where relevant, hesitation, error, recovery, orientation, retained choices, confidence and actual feelings reported. Do not infer emotion from a pause or success; no single session estimates prevalence. Record conflicting preferences, negative cases and missing evidence.

A person returning to a previous step twice might be trying to understand what changes. Ask what they expected and why, then investigate the scope cue. Do not infer cognitive impairment, confusion or emotional response as a fact. Compare the data with the design intention and the underlying system state.

### 7. Prioritise by consequence, not only frequency

Ask which meaningful outcome was blocked, distorted or delayed; whether the person could choose or recover; possible impact on privacy, safety, cost, dignity, autonomy or participation; who and which circumstances are affected; and whether the issue stems from a shared pattern, content, service policy or technology.

A severe reproducible exclusion found once in a small session can demand action. Repeated minor demands can compound over a long journey. Report frequency only inside the study scope, not as population prevalence. Do not settle conflicting needs by majority vote, a business conversion rate, or an average satisfaction score. Explore differentiated ways to preserve intended value and applicable requirements.

### 8. Make the smallest effective change

Address the cause at the level where it occurs. Change a label if naming is the cause; redesign an interaction or information architecture if it assumes a visual overview that cannot be navigated through another mode. Change the service process if the interface faithfully implements an exclusionary policy. Preserve useful familiarity when it works, not as a reason to keep a known barrier. Creative richness or necessary specialist complexity should not be stripped out without considering purpose.

Coordinate content, brand, engineering, service, design system, research and ownership. Consider environmental and human waste: unnecessary technology, repeated work, lost progress, avoidable support, data transfer and obsolete systems. These are design considerations, not claims about measured impact.

### 9. Retest and learn

Retest the original question and material contexts after the change, checking whether the issue is addressed and no new burden introduced. Quantitative measures may help assess a defined difference and sustained behaviour when sampling and instrumentation support them; research with people explains needs and experience. Keep unresolved and unexpected results in the decision record. Update patterns, requirements and organisational guidance where evidence supports a transferable lesson, with scope and revision history. Monitor after release and revisit when content, policy, technology or customer needs change.

## Responsibilities across design practice

The practitioner guide emphasises roles and whole-system design. Treat design as a collaborative responsibility, not a specialist check at the end.

| Practice | Contribution |
| --- | --- |
| Brand and creative direction | Set actual values and desired emotional resonance; make delivery and expression consistent across channels, not only visual assets. |
| UX, interaction and service design | Map intentions, actions, choices, timing, handoffs, state, support and recovery; preserve opportunity and agency. |
| Content, UX writing and information design | Use meaningful structure, language, labels, instructions and appropriate representations, including suitable media alternatives. |
| Visual, typography and communication design | Expression, clarity, reading and responsive presentation across relevant people, languages and contexts. |
| Engineering and architecture | Deliver actual capability, state, interoperability, reliability and appropriate controls; collaborate early on feasibility and testable behaviour. |
| Research and co-design | Involve people in ordinary and focused studies; challenge assumptions, document their influence and investigate outcomes separately. |
| Product/service owner and operations | Decide purpose, resources, ownership and handoffs, track evidence, make changes and monitor the experience. |
| QA, relevant specialist and accountable reviewer | Provide scoped evaluation and review of requirements, evidence, risks, decision rights and limitations. |

Route actual policy, governance, procurement and assurance obligations to their respective owners. Legacy organisational guidance is a routing notice rather than a single checklist. Use [Synchronistic Design](../../foundations/synchronistic-design/aligning-promise-intention-and-experience.md) to identify seams, and the future formal operating model for controlled decisions.

## 45-minute paired-lens exercise

A practical design workshop adapted from the supplied guide; participants are designers or reviewers generating questions, not pretending to be real users.

1. Five minutes — choose a consequential task and meaningful outcome.
2. Ten minutes — map arrival, purpose, choice, action, system response, result and recovery.
3. Ten minutes — mark affordances, signifiers for visual and nonvisual use, conventions, feedback and disagreement with state.
4. Ten minutes — walkthrough both lenses and possible mode changes; note missing context and meaningful choices. Do not emulate a disability or claim participant results.
5. Five minutes — identify whose reality is assumed and who bears avoidable cost.
6. Five minutes — select one evidence-gathering action, owner and decision it can inform.

This exercise can focus an argument about taste or priority on the human outcome; expand it where the task is complex or consequential. Co-design, where people can shape the decision, is a different activity from a desk walkthrough.

## Agent execution handoff

Given a design brief, an agent can draft a journey, compare alternatives, identify the actions and cues, inspect supplied implementation or design artefacts, propose testable questions, map applicable source outcomes and assemble decision records. It should cite the relevant section and evidence; distinguish intended, implemented, observed and inferred behaviour; identify missing technology or requirements; and offer alternatives and a next step. Use the [evaluation guide](../comparative-evaluation/comparing-design-approaches.md) before reporting outcomes. No generated design, synthetic walkthrough or recommendation is evidence of people's experience or authorised implementation approval. No automatic changes to a product or release from this method.

## Consolidation sources and provenance

The [section-level source map](../../sources/batch-02-source-map.json) records exact pinned revisions, Git blob identities, inclusive heading line ranges, source roles and retained scope. [Agreed editorial decisions](../../planning/Editorial_Decisions_and_Resolutions.md) govern source treatment. The five original repositories and independent specialist sources remain unchanged.

- [SRC-PD07 — Inclusive-Product-Design-Principles / UX_Practice_From_Principles_to_People.md](https://github.com/Double-FW/Inclusive-Product-Design-Principles/blob/bf53256476ebd69ef3403b45be317f5401466f68/UX_Practice_From_Principles_to_People.md) — Primary cycle, conceptual vocabulary, stems and workshop; retain human review.
- [SRC-PD06 — Inclusive-Product-Design-Principles / Principles_First_Person_Sighted_Perspective.md](https://github.com/Double-FW/Inclusive-Product-Design-Principles/blob/bf53256476ebd69ef3403b45be317f5401466f68/Principles_First_Person_Sighted_Perspective.md) — Transfer practical lightweight research and iterative change; fuller research details DT-08.
- [SRC-ED11 — Inclusive_and_Effective_Design / Inclusive_Design_Practice.md](https://github.com/Double-FW/Inclusive_and_Effective_Design/blob/b3b3b89ba85d191b66158d8220a4dfad76b5a67d/Inclusive_Design_Practice.md) — Role and whole-experience practice; specific disciplines later.
- [SRC-ED13 — Inclusive_and_Effective_Design / Inclusive_Design_Thinking.md](https://github.com/Double-FW/Inclusive_and_Effective_Design/blob/b3b3b89ba85d191b66158d8220a4dfad76b5a67d/Inclusive_Design_Thinking.md) — Routing only; ED11 maintained source. **Routing only.**
- [SRC-ED19 — Inclusive_and_Effective_Design / UX_Design_Organisational_Guidance.md](https://github.com/Double-FW/Inclusive_and_Effective_Design/blob/b3b3b89ba85d191b66158d8220a4dfad76b5a67d/UX_Design_Organisational_Guidance.md) — Routing only; no mixed legacy checklist. **Routing only.**
- [SRC-KB06 — Accessibility-and-Inclusive-Design-Knowledge-Base / UX_and_Accessibility_as_Connected_but_Distinct_Disciplines.md](https://github.com/Double-FW/Accessibility-and-Inclusive-Design-Knowledge-Base/blob/afb911d2e33094491040604fffc83e1de052f39d/UX_and_Accessibility_as_Connected_but_Distinct_Disciplines.md) — Decision and agent boundaries.
- [B2-REF-03 — Cognitive-UX-Design / Cognitive Design Principles.md](https://github.com/Double-FW/Cognitive-UX-Design/blob/4b6190eca7a89b03f6ce13ed59683e784559004f/Cognitive%20Design%20Principles.md) — Link specialist cognitive concepts, no redefinition.
