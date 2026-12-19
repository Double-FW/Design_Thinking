---
asset_id: DT-12
title: "Interaction and usability: control, understanding and recovery"
version: "0.1.1"
content_type: design_discipline
status: draft_for_review
owner: Double FW
language: en-GB
license: MIT
default_retrieval: false
scope: "Interaction design across digital, physical or hybrid products; detailed cognitive principles, implementation specs and conformance remain with their owners."
source_map: ../../sources/batch-03-source-map.json
source_ids: ["SRC-PD03","SRC-PD06","SRC-PD07","SRC-KB02","SRC-KB06","SRC-ED05","SRC-ED20","SRC-MM04","B3-REF-14","B3-REF-15","B3-REF-16"]
editorial_decisions: ["ED-02","ED-04","ED-07","ED-08","ED-09","ED-10","ED-14","ED-15","ED-16"]
framework_references: ["Rams (interpretive adaptation)","POURS (proposed)","Cognitive UX CP-01–CP-10 (owning specialist)"]
evidence_status: source_grounded_guidance_not_validated_outcome
---

# Interaction and usability: control, understanding and recovery

**Draft for review · DT-12** — Design discoverable actions, predictable behaviour, meaningful feedback, forms, preference choice, cognitive support and recoverable journeys. This is proposed consolidated guidance, not validated experience evidence or adopted policy.

## Make meaningful action possible

Usability concerns people pursuing real intentions in context, including how well they can learn, understand, act, choose and recover. It is neither visual simplicity nor technical conformance alone. Read [human reality](../../foundations/human-reality/needs-preferences-and-context.md), [the design cycle](../../methodology/design-practice/from-intent-to-design.md) and [multimodal design](../../methodology/multimodal-design/meaning-input-output-and-continuity.md).

### Interaction contract

For a material action define actual capability (affordance), perceivable cue (signifier), learned convention, name/role, supported inputs, relationship between control and result (mapping), current state, consequences, constraints, confirmation and recovery. A decoration that resembles a control, an available action with no cue, different spoken and visible names, or confirmation before a real system result creates uncertainty. Use standard elements and conventions where useful; a specialist or expressive control may need different behaviour, but explain it and test it.

Keep labels, roles, states, focus and behaviour coherent across modes. Use logical order, visible focus where appropriate, proportionate feedback, appropriate alternatives to complex gestures, clear location and direct routes. Avoid fine precision, speed, hovering or one mode alone where this creates an incidental barrier. Permit meaningful choices, compatible input combinations, setting adjustments, interruption and correction. Protect essential capability and applicable requirements.

## Cognitive design in the whole experience

The [Cognitive UX Design](https://github.com/Double-FW/Cognitive-UX-Design) repository owns CP-01–CP-10. Do not create new IDs or use these as a diagnostic test. The following questions are design applications; retrieve the original definitions and practical evidence when making detailed decisions.

| Existing identifier | Apply in interaction |
| --- | --- |
| CP-01 Standard elements | Familiar and interoperable controls; actual behaviour agrees with expectations. |
| CP-02 Affordances and signifiers | Discoverability, action, name, meaning, current state and expected effect. |
| CP-03 Simplicity | Remove unnecessary actions and decisions while retaining meaningful complexity, information and control. |
| CP-04 Clear communication | Understand purpose, instructions, terms, choices and consequences; use appropriate language and mode. |
| CP-05 Redundancies | Provide meaningful alternative or complementary cues, not a compulsory burst across all modes. |
| CP-06 Patterns | Learnable arrangement, grouping and behaviour; avoid unexplained changes. |
| CP-07 Recognition rather than recall | Make relevant context, options, previous information and progress available when needed. |
| CP-08 Variable stimuli and pop-out | Meaningful salience without unnecessary attention capture, surprise or movement. |
| CP-09 Feedback and notification | Understand pending, completion, warning, error and change at appropriate priority and timing. Avoid habituation or repeated demands. |
| CP-10 User control and choice | Pace, presentation, input, support, pause, correction and recovery; permit changing and refusing options. |

These questions concern capabilities, capacity and context, not assumed diagnoses. The specialist evidence guide distinguishes scientific rationale from claims that require actual evaluation. Learning an expert tool or solving a puzzle can be part of its value; cognitive support should not erase purposeful challenge.

## Forms as cognitive journeys

A form is a conversation with the person, not the organisation's database structure. Design understanding, participation, commitment and recovery across the whole task. Preserve the distinctive source form guidance rather than make every form a sequence of isolated inputs.

| Journey element | Design and validation question |
| --- | --- |
| Purpose and entry | Explain what the form is for, why information matters and what is needed, relevant effort and alternatives. Map the person's mental model. |
| Labels and accessible names | Persistent, nearby, understandable labels; name/role consistent with visual and spoken wording, meaningful out of visual context. Placeholder alone is insufficient. |
| Layout and grouping | Predictable alignment and sequence, labels close to controls, meaningful group titles, reading order and programmatic relationships; test zoom, reflow and alternate modes. |
| Instructions | Concise context and examples when needed, at the point of use and associated with input. Avoid redundant or late instructions. |
| Required/optional | Request only necessary information; communicate which fields are required or optional consistently rather than rely on symbols. Marking optional fields is useful where most are required; choose a clear convention suited to the context. |
| Input and controls | Match familiar control to intent, relevant keyboard/input behaviour and state; support alternatives and autofill where suitable and safe. No unexplained disabled action. |
| Validation | Prevent mistakes with clear conditions, proportionate timing and supportive feedback. Preserve valid data; do not punish partial input. |
| Errors and recovery | Identify the specific problem, relevant field, correction and route back; move attention meaningfully, keep context, don't expose private data or shame people. |
| Commitment | Clear explicit action, understandable consequences, review and correction before consequential changes; no undisclosed automatic submission. |
| Result and next steps | Distinguish submission, pending, failure and actual confirmed result. Say what changed, what remains and how to recourse. Provide usable return and recovery. |
| Resilience | Essential usable functionality, progressive enhancement where appropriate, preserve work across interruption and preference/device changes subject to privacy/security; explain any loss. |

Review complete forms, including long, conditional or interrupted journeys, errors, consent, help and successful or failed submission. Inspect actual system state, not simply an alert. A generated form design should specify purpose, journey, visual and semantic hierarchy, assistive interpretation, feedback and predictable interaction; test executable behaviour before asserting quality.

## Timing, memory, interruption and notifications

Make context and progress available across route changes; save appropriately and support resumption, correction and restart. Do not let a person reconstruct a task after an interruption or remember exact earlier input unnecessarily. Explain timeouts and material pending activity; allow pace or time adjustment as appropriate and retain privacy. A notification should identify what changed, why it matters, whether action is necessary and how to review or dismiss it. Coordinate visual, spoken and tactile feedback with actual state. Prioritise consequential changes; over-alerting, duplicates and rapidly changing cues may compete with attention or assistive technology. Provide preferences, suppression of nonessential prompts and appropriate repeat/review without hiding essential information.

Use [Interruption, recovery and task continuity](https://github.com/Double-FW/Cognitive-UX-Design/blob/4b6190eca7a89b03f6ce13ed59683e784559004f/Interruption_Recovery_and_Task_Continuity.md) and [Warnings and notification management](https://github.com/Double-FW/Cognitive-UX-Design/blob/4b6190eca7a89b03f6ce13ed59683e784559004f/Warnings_Habituation_and_Notification_Management.md) for detailed rationale and evaluation; avoid unsupported claims about cognition or emotional response.

## Review and handoff

Record each important journey's action, cues, state, expected and actual result, input/output and preference choices, error/recovery, requirement scope, design assumption and evaluation. Evaluate navigation, accurate completion, time/effort, preference support, expected behaviour, confidence, dignity and satisfaction across relevant needs. Use actual research and implementation checks, not a simulated person or a static screen. A problem once observed can be material; a successful route cannot cancel another failure. The [ethical interaction guide](../ethical-interaction/choice-integrity-and-agency.md) examines coercive or asymmetric design.

## Source and evidence boundaries

Consult the [pinned section-level source map](../../sources/batch-03-source-map.json) for exact source identifiers, section locators, use and ownership. The specialist repositories retain their own decision rights and source statuses; this local asset is a proposed synthesis. No new participant, legal, conformance or live operational result is claimed. Exclude this draft from default production retrieval.
