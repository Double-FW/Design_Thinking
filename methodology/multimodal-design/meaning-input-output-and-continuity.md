---
asset_id: DT-06
title: "Multimodal design: meaning, input, output and continuity"
version: "0.1.1"
content_type: design_method
status: draft_for_review
owner: Double FW
language: en-GB
license: MIT
default_retrieval: false
scope: "Product, service, communication and experience design; not a platform-specific compliance specification or a requirement to use every mode concurrently."
source_map: ../../sources/batch-02-source-map.json
source_ids: ["SRC-MM03","SRC-PD07","SRC-KB02","SRC-MM04","SRC-ED16","B2-REF-03","B2-REF-04"]
editorial_decisions: ["ED-02","ED-04","ED-07","ED-08","ED-09","ED-10","ED-14","ED-15","ED-18"]
framework_references: ["Rams (interpretive adaptation)","POURS (proposed)","Cognitive UX CP-01–CP-10 (owning specialist)"]
evidence_status: source_grounded_guidance_not_validated_outcome
---

# Multimodal design: meaning, input, output and continuity

**Draft for review · DT-06** — Design meaningful capability and choice across the modes people use, including transitions, context, state and recovery. This is proposed consolidated guidance, not validated experience evidence or adopted policy.

## What multimodality is for

A person should be able to understand, act, choose, express themselves or participate in the ways that fit their intentions and reality. Multimodality is a design methodology, not a catalogue of sensory alternatives attached to a finished interface. Start with what the experience means, what action is possible and what the person needs to know; decide how to convey and support those things after that.

Modes include how people receive and understand information (visual, speech, text, tactile, Braille, audio, spatial and environmental cues), how they act (touch, pointer, keyboard, switch, speech, controller, eye-gaze, combinations), and how they use channels, devices, settings, support or agents. These are different dimensions: a touch input need not imply visual output, speech output need not imply voice input, and a channel such as a phone call may provide social interaction as well as auditory information.

Design mode choice for the specific task and supported technology. Avoid universal simultaneous redundancy: more channels are not necessarily more useful. Noise, movement, repeated prompts or vibration may interrupt concentration, compete with assistive speech or expose private information. Use alternatives, complementary signals or carefully synchronised feedback where meaningful; give people control over optional intensity, timing and output. Preserve essential capabilities and applicable requirements. Do not force people to disclose a diagnosis to access a choice.

Read [human reality](../../foundations/human-reality/needs-preferences-and-context.md), [Rams's principles](../../foundations/good-design/rams-multimodal-principles.md) and [experience quality](../../foundations/experience-quality/three-dimensions-and-pours.md) first. Multimodality carries the functional, emotional and technical dimensions together: clear meaning enables use, reliable state enables trust, and the character of the encounter contributes to brand expression.

## A seven-stage design method

### 1. Understand the intended outcome and context

Describe the person's intention in plain language. Identify consequential choices, required information and actions, differences in capability, preferences, constraints, risks, and what makes the experience valuable. Retain important complexity in a specialist tool or creative work; do not equate efficiency with speed. Consider lighting, noise, interruptions, fatigue, language, cost, devices, connectivity, privacy and the environment.

Write down assumptions, whose experience is not represented, and the outcome and brand values to be explored. Distinguish a working assumption from an established requirement or observed need.

### 2. Map the meaning of the experience

Map the task from arrival through its intended end state and possible return. Describe the information, relationships, choices, constraints, actions, states, consequences, timing and feedback needed at each point. Include empty, pending, error, partial, successful and interrupted conditions as relevant to the actual system, not a new universal status enum.

| Meaning to protect | Design questions |
| --- | --- |
| Purpose and orientation | What is this experience for? Where am I, what is available and what is next? |
| Content | What information, hierarchy, sequence, relationship, emphasis and narrative matter? |
| Action | What is possible, how can I discover it and what can I choose or refuse? |
| Consequence | What changes, for whom, when, and with what commitment? |
| State and feedback | What is current, what changed, did it work, is it waiting, and is further action required? |
| Continuity and recovery | What can I correct, resume, review, cancel or undo? What context and work must remain? |
| Expression and experience | What character, atmosphere, enjoyment, social presence or feeling should the design support? What will be investigated? |

Separate the meaning from its current representation. A red line on a chart may carry a threshold; the threshold relationship matters, not a literal inventory of its pixels. Sound in a game may convey direction, timing and anticipation; a visual or tactile equivalent needs to retain the relevant cue, not merely announce that sound happened. Determine which information is decorative, redundant or material in context.

### 3. Explore combinations and representations

For each consequential capability, identify viable input and output approaches. Support standard controls and platform access mechanisms where possible, rather than rebuild behaviour without the semantics and interoperability. Avoid precision, speed, gestures, hover or sustained speech as the only route to an important action where an alternative is required. Plan simple alternatives to complex gestures; allow correction and appropriate time adjustment. Do not promise a mode that the delivery platform cannot actually support.

Consider different presentations for the same purpose: visual scanning, navigable structure and concise speech may all support comparison, but linear speech needs landmarks, sequence and direct access, while visual hierarchy needs clear grouping and meaningful cues. Braille or speech combined with visual display may be the person's strategy. Make text resizing, zoom, contrast and other applicable platform or product preferences work with the content and controls rather than disable them.

Map content and relationships to an appropriate expression. Use language and suitable nonvisual representation for meaningful images, charts, maps and media; captions, audio description, transcripts or other appropriate formats should retain relevant meaning and timing. For media controls, captions, Connected TV and physical control consult [Inclusive Media Interfaces](https://github.com/Double-FW/Inclusive-Media-Interfaces); for [immersive experiences](https://github.com/Double-FW/VR_XR_and_AR_Accessibility) and [games](https://github.com/Double-FW/Inclusive-Games-Design) consult the owning specialist. Preserve creative and experiential value rather than default to flattening rich content.

### 4. Make interaction meaning discoverable

An affordance is an action possibility in the relationship between a person and the product. A signifier is a cue about the action or state. A convention is learned behaviour in a community. The task is not to make a control look interactive alone; its role, name, action, constraints, result and feedback should align in actual use.

Design information architecture and semantic structure alongside visual layout. Define purpose, grouping, hierarchy, reading and interaction sequence, navigation, landmarks and role/state relationships. Do not make position or colour the sole way to understand essential relationships. Keep focus and attention appropriate to the interaction; communicate consequential state changes through supported modes. Make direct routes possible, including bypassing repetition. Check whether the person can understand a control in isolation and in sequence, and whether the surrounding context makes the consequences clear.

Use [design practice](../design-practice/from-intent-to-design.md) for the actions/cues audit. The [content and information design guide (DT-11)](../../design-disciplines/content-and-information/meaning-structure-and-reading.md) brings the structural guidance from MM04 into the discipline. The [Cognitive UX principles](https://github.com/Double-FW/Cognitive-UX-Design) own the detailed cognitive guidance; typography and reading choices belong with the [typography owner](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems).

### 5. Design state, timing, transitions and recovery

A mode change is not a fresh task. Preserve the person's goal, entered information, relevant choices and preferences, current state, orientation and progress where feasible and appropriate. Tell the person what changed, what can be reviewed, how to return and what still needs action. Coordinate system state and feedback: an optimistic visual success, stale speech confirmation or generic vibration must not be interpreted as actual success if the backend has not completed the action.

Provide meaningful waiting and progress; make a distinction between receipt, processing, success, failure and the next possible action. Time cues depend on the task; a prompt can be useful or disruptive. Avoid conflicting signals, unrequested modality switching and automatic actions that remove control. Give people the ability to pause, correct, review, repeat, decline, resume or restart as appropriate. Allow safety/privacy constraints to shape what is retained and where, and explain limits. Do not transfer private information between channels without authority.

Test continuity across mode switching, device switching, changed text/display preferences, interrupted connectivity, session timeout, handoff to support, and changed or rejected automation where relevant. The [Synchronistic Design principles](../../foundations/synchronistic-design/aligning-promise-intention-and-experience.md) frame timing and responsibility across organisational seams. For interactions through agents, use [LGIR+S](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles) separately; agent access never displaces direct human choice.

### 6. Prototype relevant paths and evaluate with people

Match prototype fidelity to what must be investigated. A static layout is useful for visual emphasis, not actual focus behaviour; representative content and working interaction are needed for meaningful evaluation of semantics, state, timing, input and mode transitions. Evaluate the same meaningful tasks with the actual relevant devices, technologies, settings and people. A desk walkthrough across visual and nonvisual lenses is a source of hypotheses, not lived experience.

Compare material outcome quality, effort, time, agency, choice, privacy, continuity, participation, satisfaction and intended emotional resonance. Establish criteria for any equivalence claim and retain limitations and differences. A choice exists only if it can be discovered and used and delivers its intended value. Follow [research and co-design](../research-and-co-design/research-planning-and-participation.md) and [comparative evaluation](../comparative-evaluation/comparing-design-approaches.md). Test a mode as well as the transition from and to it.

### 7. Learn and sustain the experience

Record the intended meaning, available and unavailable choices, supporting evidence, trade-offs, adverse results and unresolved questions. Make the smallest effective change that addresses the cause, then retest the affected interactions and other routes. Preserve context over releases and across the service. Update the design system, implementation, guidance or process where the problem arises; do not merely add an alternative to a broken service.

## Mobile and other context-specific protection

The mobile source gives prescriptive protections, procedures and example outcomes. Treat those as important design and evaluation prompts, not a blanket external standard. Classify each concrete requirement by scope and authority when moving into platform implementation. Do not weaken an actually applicable requirement, or infer a conformance result from a successful task.

| Family | Protection to retain | Evidence to seek |
| --- | --- | --- |
| Platform behaviour | Use standard controls as intended, support native access technology and multiple relevant inputs. | Actual operation, name/role/state, focus, alternative gestures and technology compatibility. |
| Presentation and content | Meaning beyond colour, contrast, readable/resizable layout, clear interaction cues, logical structure and language. | Inspect and test relevant modes, styling and scaling, labels/roles, reading order and group relationships. |
| Control and navigation | Focus visibility/order, no trap, target size/spacing, appropriate consistency, meaningful choice and adjustability. | Manual and assistive-tech interaction on supported platforms, including errors and transitions. |
| Sensory and media | Appropriate alternatives, timing, user-controlled audio, non-conflicting feedback, access to metadata; prevent hazardous flashing. | Check actual playback, alternative content and controls; assess any flashing through the appropriate technical safety route before exposure. A warning is not a substitute for a required safety limit. |
| Robustness | Core capability, progressive enhancement where appropriate, fault recovery, retained meaning and state. | Test supported contexts, connectivity, fallbacks, regressions and recovery. |

The [web and mobile application (DT-16)](../../applications/web-and-mobile/experience-application.md) retains the mobile-source protection topics and routes exact thresholds to applicable owners. This high-level method does not establish numeric limits, safety or legal findings. Use platform standards and specialist QA according to applicability. Physical, print, spatial and voice contexts may require different modalities and representations; do not confuse a web-specific mechanism with a universal principle.

## Worked example — changing a delivery

Illustrative, not observed evidence. A person wants to change one delivery and know whether future deliveries are affected.

- Meaning: delivery identity, available dates, scope of change, consequences, confirmation, later edit.
- Input: discover and choose date/one-off or recurring change using available pointer, keyboard, touch, assistive input; no drag-only calendar. Support a direct list representation if it retains price, dates and availability.
- Output: clear hierarchy and explicit labels, selected state and scope exposed beyond visual styling; concise feedback that confirms the actual saved date and one-off/recurring state, with reviewable details.
- Transition: preserve choices when magnification changes or the person switches to speech output; handle interruption without losing entered information. Do not send private details to a new channel without consent.
- Emotional/brand question: does the experience deliver the stated promise of dependability and choice? Ask people, and check reliability independently.
- Evidence: compare accurate end state, control, navigation, wait and recovery with chosen approaches. Investigate where the person is forced into support, and why. No claim of comparable or equivalent experience without evidence.

## Design handoff record

For each material step, supply the task and purpose, information/relationship/action/state/consequence, supported modes and alternatives, relevant preference controls, representation and cues, feedback timing, transitions/recovery, essential versus optional demand, relevant requirement/authority, implementation dependency and evidence question. Record excluded conditions and next actions. Link to [the outcome framework](../../outcomes-and-evidence/outcome-framework/service-outcomes.md) for selected outcome IDs rather than minting new ones.

A designer or agent can use this map to propose designs, inspect likely failures and specify observable tests. It cannot assert what people feel, how prevalent a need is or that a prototype delivers the intended outcome without actual evidence.

## Consolidation sources and provenance

The [section-level source map](../../sources/batch-02-source-map.json) records exact pinned revisions, Git blob identities, inclusive heading line ranges, source roles and retained scope. [Agreed editorial decisions](../../planning/Editorial_Decisions_and_Resolutions.md) govern source treatment. The five original repositories and independent specialist sources remain unchanged.

- [SRC-MM03 — Inclusive-Multimodal-UX / Multimodal_UX_Design.md](https://github.com/Double-FW/Inclusive-Multimodal-UX/blob/48a2f1dd42dd0abc69fa416908a7fad5cb5468c6/Multimodal_UX_Design.md) — Primary method; preserve meaning, choice, state, timing, effort, transitions and evaluation.
- [SRC-PD07 — Inclusive-Product-Design-Principles / UX_Practice_From_Principles_to_People.md](https://github.com/Double-FW/Inclusive-Product-Design-Principles/blob/bf53256476ebd69ef3403b45be317f5401466f68/UX_Practice_From_Principles_to_People.md) — Connect interaction meaning, paired lenses and workflow.
- [SRC-KB02 — Accessibility-and-Inclusive-Design-Knowledge-Base / Mobile First Accessibility Principles, Design Requirements and Testing Approaches.md](https://github.com/Double-FW/Accessibility-and-Inclusive-Design-Knowledge-Base/blob/afb911d2e33094491040604fffc83e1de052f39d/Mobile%20First%20Accessibility%20Principles%2C%20Design%20Requirements%20and%20Testing%20Approaches.md) — Preserve protection families; detailed platform route in [DT-16](../../applications/web-and-mobile/experience-application.md); authority/safety not inferred from wording.
- [SRC-MM04 — Inclusive-Multimodal-UX / Structural Accessibility and Semantic Design for Multi-Modal Experiences.md](https://github.com/Double-FW/Inclusive-Multimodal-UX/blob/48a2f1dd42dd0abc69fa416908a7fad5cb5468c6/Structural%20Accessibility%20and%20Semantic%20Design%20for%20Multi-Modal%20Experiences.md) — Use structural semantics as meaning lens; detailed structural asset later.
- [SRC-ED16 — Inclusive_and_Effective_Design / Multimodal_UX_Design.md](https://github.com/Double-FW/Inclusive_and_Effective_Design/blob/b3b3b89ba85d191b66158d8220a4dfad76b5a67d/Multimodal_UX_Design.md) — Routing metadata only; follow MM03/MM04 and retain distinct future assets. **Routing only.**
- [B2-REF-03 — Cognitive-UX-Design / Cognitive Design Principles.md](https://github.com/Double-FW/Cognitive-UX-Design/blob/4b6190eca7a89b03f6ce13ed59683e784559004f/Cognitive%20Design%20Principles.md) — Owning specialist links; preserve CP identities.
- [B2-REF-04 — Terminology-and-Principles / glossary/foundations.md](https://github.com/Double-FW/Terminology-and-Principles/blob/2cda0c2457e5283b38b7fadd1100ce3e0aa276ec/glossary/foundations.md) — Scoped terminology, not blanket adoption.
