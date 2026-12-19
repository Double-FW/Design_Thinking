---
asset_id: DT-27
title: "Design execution playbook: from brief to evaluation"
version: "0.1.0"
content_type: design_playbook
status: draft_for_review
owner: Double FW
language: en-GB
license: MIT
default_retrieval: false
scope: "Human- or AI-assisted design briefs, concepts, requirements, content, prototypes, critique and bounded implementation proposals; not authority to modify a live service or manufacture evidence."
source_map: ../../sources/batch-04-source-map.json
source_ids: ["SRC-PD07","SRC-MM02","SRC-KB02","SRC-KB06","SRC-KB07","SRC-ED11","SRC-ED16","SRC-ED20","B4-REF-08","B4-REF-17"]
editorial_decisions: ["ED-01","ED-02","ED-04","ED-07","ED-08","ED-09","ED-10","ED-14","ED-15","ED-16","ED-17","ED-18"]
framework_references: ["Rams (interpretive adaptation)","POURS (proposed)","Synchronistic Design (source v0.1 draft)","Terminology and Principles (pinned proposed adoption)"]
evidence_status: source_grounded_guidance_not_validated_outcome
---

# Design execution playbook: from brief to evaluation

**Draft for review · DT-27** — Give designers and agents a reusable task brief, topic-specific prompt components, design review, implementation handoff and bounded evaluation outputs. This is proposed consolidated guidance, not adopted policy or validated outcome evidence.

## When to use this playbook

Use it for a new design, redesign, critique, requirement, content brief, prototype, component or bounded change. Start with the person's goal and what makes the experience worthwhile. Do not ask an agent to generate code or a checklist before it knows that purpose. The aim is a justified design proposal and a meaningful evaluation plan, not a generic audit report.

## 1. Prepare the design brief

The person commissioning work supplies, or identifies as missing:

- What is being designed, for whom and why? Which people cannot currently enter or participate? What intentions, needs, preferences, contexts, resources, platforms, language and support approaches matter?
- What is the actual approved promise, brand character and intended functional, emotional and technical quality? Which experience details, creativity, challenge, convenience or learning are essential?
- What is the relevant service and complete journey, including enabling tasks, decisions, meaningful states, transitions, recovery and exit? What evidence, constraints, actual binding requirements and risks are known?
- Which source editions, existing system/pattern/brand assets, supported environments and decision owners apply? What may the agent inspect or change and where? What acceptance decision needs to be made?
- What is already observed, hypothesised or undecided? What evidence is appropriately available for use, with scope, limitations and privacy restrictions?

If key context or authority is missing, ask a focused question. Record missing evidence as missing; develop bounded options on explicit assumptions where useful. Do not assume an existing customer, screen, accessibility setting or fallback covers the relevant population.

## 2. Route to the owning guidance

Start with [foundation index](../../foundations/README.md), [multimodal method](../../methodology/multimodal-design/meaning-input-output-and-continuity.md), [design practice](../../methodology/design-practice/from-intent-to-design.md), and select [disciplines](../../design-disciplines/README.md) and [applications](../../applications/README.md) by task/context. Use [research and co-design](../../methodology/research-and-co-design/research-planning-and-participation.md) for evidence questions and [outcomes/evidence](../../outcomes-and-evidence/README.md) to select relevant IDs, methods, measures and result boundaries. Retain version, source ID, scope and section, review status and limits; default production retrieval excludes drafts. Where draft material is explicitly requested, label it.

Apply these source-derived prompt components only when relevant; they are practical instructions, not independently authoritative design requirements.

| Task | Ask the agent or design team to do |
| --- | --- |
| Content, semantics, navigation (DT-11) | Map meaningful structure, groups, headings, relationships, actionable labels, orientation and route-change feedback. Explain how meaning is preserved when visual placement is unavailable. |
| Input flexibility (DT-06/12) | Map each material action to relevant supported approaches. Identify precision, speed, gesture, timing and focus demands; propose choices and recovery without assuming unsupported methods. |
| Touch or physical interaction (DT-13/16/18/19) | Inspect control size/spacing, reach, posture, accidental activation, gesture dependency, actual device/environment and safety constraints. Route exact thresholds to owning specialist; propose suitable checks. |
| Keyboard, switch and focus (DT-12/16) | Describe operation and logical focus order, meaningful feedback and recovery when focus, content or dialogs change; identify actual platform assumptions. |
| Voice and conversation (DT-06/12/32) | Design clear choices, confirmation, interruption, repetition, correction and suitable non-voice route; examine memory, authority and privacy demands. |
| Icons, symbols and visual meaning (DT-10/11) | Identify culturally unfamiliar or ambiguous symbols and preserve essential meaning through appropriate named and perceivable cues; retain brand character. |
| Feedback and recovery (DT-12/33) | Map progress, warning, error, success, transitions, actual verified state and next action; use proportionate feedback and preserve progress appropriately. |
| Context and modality choice (DT-03/06) | Review noise, light, motion, fatigue, stress, interruptions, competing demands, shared space and preference changes. Offer user-directed choices; distinguish unknown context from observed need. |
| Interaction traps and agency (DT-12/15) | Examine overlays, deadlines, cancellation, repeated prompts and forced actions across modes; preserve refusal, exit, return, state and correction. Do not infer intent or legal breach. |
| Research and evaluation (DT-08/09/20–22) | Propose realistic tasks, evidence questions and comparison conditions; keep observations, reports, technical evidence, inference and hypotheses distinct. Identify missing groups and contexts; never invent results. |

These cover the ten task components in the source Multimodal UX Agent Prompt Guide. Route media, XR, games, cognitive design, typography, brand systems and agentic design to their owning specialists rather than assume generic web rules apply.

## 3. Explore designs and review choices

Make a meaning/action/state map before choosing delivery modes. Describe affordances (possible actions), signifiers (how a person recognises them), conventions and expectations, constraints, mappings and feedback. Ask whether the design enables or transfers work, preserves purpose under alternative modes and changes, and supports agency and recovery. Include the case where a person enters with a different strategy or leaves partway. Use paired perspectives as critique, not participant evidence.

Propose meaningful alternatives, not decorative variants. Explain emotional resonance and actual values, functional capability and technical feasibility/dependencies separately. Preserve expressive richness where intended; avoid unnecessary repetition or sensory/cognitive effort. Assess trade-offs against needs, contextual conditions, binding constraints, known evidence and the consequences of being wrong. Give the rationale for the recommended choice, alternatives and uncertainty. A constrained design is not automatically inadequate; document limitations, effective alternatives and unresolved gaps.

Produce reviewable forms appropriate to the task: content draft, interaction specification, annotated concept, design tokens/roles, service or component contract, storyboard, prototype or change set within actual permission. Include intended accessible semantic structure and behaviour, not only a visual depiction. For forms, map labels, groups, instructions, inputs, required/optional meaning, validation, errors, submission, confirmed state, CTA, resilience and recovery; see [interaction design](../../design-disciplines/interaction-and-usability/interaction-controls-and-recovery.md). For mobile, retain source protection topics and route applicable technical requirements without treating every local source label as external authority. Avoid proposing test exposures to known hazardous stimuli.

## 4. Handoff for implementation and evaluation

For each proposed change record affected assets and versions, owner and implementation dependencies, supported context, intended outcome, meaningful state/interaction, alternative approach, relevant source requirements, design rationale and verification steps. Agree which technical properties, task performance and actual participant responses are needed. Use exact source IDs for selected outcomes and tests; avoid turning a design intention into an achieved result. Test the rendered or actual implemented experience, affected systems and whole journeys. Where no working reference exists, label the gap and assign verification. QA has independent evidence ownership; evaluate creative or emotional objectives with real participant evidence where relevant, not automatically via technical checks.

Set acceptance conditions before evaluation: goal, criteria and comparison dimensions, supported contexts and approach, actual outcome/measure, method, evidence needs and review owner. A design proposal, mockup, synthetically generated participant or anticipated test fixture is not a result. Record observed evidence only when actually obtained, including unexecuted, blocked, contradictory and tool-error cases in source vocabulary. Check purpose, navigation, completion, time and effort, comprehension/consumption/engagement, preference support, expected behaviour, emotional experience and recovery as appropriate. Preserve group-specific findings, selection and uncertainty. No one score offsets a severe barrier.

Make the smallest effective change informed by consequences (not just frequency), test early and retest changed routes and dependent assets. Record who may decide release or acceptance; do not claim an approved design, legal/technical conformity or actual satisfaction unless separately supported and authorised. Update the [reasoning record](../../templates/design-and-evidence-records.md) and [learning](../../outcomes-and-evidence/continuous-improvement/learning-and-monitoring.md).

## Reusable instruction for a designer or agent

> Use the stated product, service, experience or brand context, purpose and affected people. Retrieve relevant reviewed knowledge and owning specialist guidance with source IDs/sections, authority, versions and limitations. Apply Rams's design judgement, multimodal methodology and the emotional, functional and technical quality dimensions. Establish the goal, needs/preferences, context, actual promise, meaningful action, state and choice. Propose alternatives including rationale and assumptions, implementation, relevant outcome/requirement identities and evaluation questions. Record missing evidence and counterexamples, privacy and support needs, what must be tested, owner, dependencies and review/approval conditions. Do not fabricate people, evidence, diagnoses, results, approvals or legal conclusions; do not execute outside the actual mandate.

Return: scope and unanswered questions; cited sources and route; intent and outcome profile; meaning/action/state map; alternatives with trade-offs; reviewable recommendation and specification or draft; separate technical, task and experience evaluation plan; gaps; owner, permission and review condition. If requested, produce the artefact or authorised bounded change as a separate deliverable. Use [DT-29 templates](../../templates/design-and-evidence-records.md).

## Source and evidence boundaries

Use the [pinned section-level source map](../../sources/batch-04-source-map.json) for source identity, use, scope and exact section locators. No new actual participant, legal, conformance, approval or live operational result is claimed. Keep specialist ownership and source status. Exclude this draft from default production retrieval.
