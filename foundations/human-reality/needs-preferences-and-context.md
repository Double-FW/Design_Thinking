---
asset_id: DT-03
title: "Needs, preferences and the reality of use"
version: "0.1.1"
content_type: design_foundation
status: draft_for_review
owner: Double FW
language: en-GB
license: MIT
default_retrieval: false
scope: "Human and contextual variability; authored perspectives, not participant data or demographic prediction."
source_map: ../../sources/batch-01-source-map.json
source_ids: ["SRC-PD03","SRC-PD06","SRC-KB01","SRC-KB06","SRC-ED03","SRC-ED11","SRC-MM03","REF-08"]
editorial_decisions: ["ED-01","ED-04","ED-08","ED-10","ED-11","ED-14","ED-16"]
framework_references: ["DFW-T0008","DFW-T0009","DFW-T0014","DFW-T0019","DFW-T0020","DFW-T0021"]
evidence_status: source_grounded_guidance_not_validated_outcome
---

# Needs, preferences and the reality of use

**Draft for review · DT-03** — Understand people, context and constraints before choosing features, formats or interactions. This is proposed consolidated guidance, not validated experience evidence or adopted policy.

## Start with the person, not the interface

What is someone trying to achieve, understand, express or enjoy? What do they bring to that encounter, and what conditions does the design create? A person is not a fixed configuration of capabilities. The same person may read, listen, use speech or touch, change devices, ask for help, work under pressure, or use a combination of strategies. The world they live in is as relevant to design as the immediate interaction.

An access need (DFW-T0008) describes what enables a person to participate in a specified activity and context. More generally, design needs include what is necessary to achieve a person's intended outcome. A preference is a person's chosen or desired way of experiencing or acting. A preference may be essential to that person's access; do not treat a preference as inherently dispensable. The distinction depends on the person, task and circumstances, not the designer's assessment of the importance of a setting. A barrier arises from the relationship between the person, the demands of the task and the environment. A diagnosis can be relevant if volunteered for a legitimate research purpose; it is not a specification or a reliable prediction of how someone wants to use a product.

Design for the widest possible audience by investigating variability, rather than imagining one universal customer or building a different product for every diagnostic label.

## Describe human reality

| Dimension | Questions for discovery |
| --- | --- |
| Intent and meaningful outcome | Is this information, participation, practical action, entertainment, a relationship or something else? What would the person regard as success? |
| Functional needs | What needs to be perceived, understood, controlled, communicated or sustained? Which demands are essential to the purpose? |
| Preferences and strategies | How do people choose to perceive and interact? What settings, technologies, combinations, pace or assistance matter? |
| Physical and sensory environment | What light, sound, space, motion, background activity, privacy or interruption conditions change the task? |
| Language, literacy and culture | What language, conventions, reading expectations and cultural interpretations matter? Does the person need to translate, listen or ask for clarification? |
| Economic and technological circumstances | What devices, data, connectivity, affordability, shared access and services can people actually use? |
| Time and fluctuation | Do energy, concentration, dexterity, sensory capacity or circumstances vary over time? Can people pause, resume or change their method? |
| Emotional and social context | What does this interaction mean to the person? Do they expect trust, privacy, independence, companionship, delight, professional credibility or discretion? |

These dimensions interact. For example, a person may have a preference for larger text, need a low-data route while travelling and need to avoid spoken content in a shared room. Design should retain meaningful choices rather than guess the person's identity from any one of those behaviours.

## Two analytical perspectives, not two populations

The first-person source guides make distinct design demands visible without claiming to represent everyone who sees or does not see. They are authored analytical perspectives, not transcripts, research participants, quantified personas or exhaustive descriptions of blindness and sight. Use both to ask what the design communicates through each mode. People use mixed routes, and characteristics vary within and between groups.

### Working without visual overview

- Protect the core outcome: the same opportunity to complete the task, act independently or choose assistance, make an informed decision, know the result, recover and retain work.
- Provide purpose before detail, an overview that does not require seeing a whole screen, a stable meaningful sequence, object identity, state rather than appearance, and explicit boundaries.
- Move the point of interaction or attention appropriately; communicate significant changes proportionately; avoid unexpected interaction mode changes.
- Reduce accumulated interaction cost: bypass repetition, provide direct routes and finite, countable sets, put important words early, and keep speech concise without losing context. Minimise unnecessary form entry and correction. Explain waiting and progress rather than leave silence unexplained.
- Preserve the meaning of images, findings and questions answered by charts, relationships in tables, routes and destinations on maps, explicit comparisons and the narrative and experience of media. A substitute must convey what matters, not merely describe appearance.
- Leave choices in the person's control: speech, Braille or both; desktop or mobile; speed, detail, punctuation, shortcuts and whether to accept automation. Do not prescribe one mode or assume that a nonvisual experience cannot be rich.

### Working with visual overview

- Respect scanning, satisficing (choosing a sufficiently useful option) and trying things out, rather than assuming a person reads all instructions and takes an optimal route.
- Make the purpose self-evident where possible. Use meaningful hierarchy, recognisable areas, unmistakable actions and concise language.
- Reduce visual noise without removing necessary information or expressive quality. Navigation should make location, choices and destinations understandable; a homepage often has competing tasks.
- Avoid universal statements about what users like. People's tolerance for wasted effort and uncertainty is finite. Repeated friction and unwanted demands deplete goodwill.

These perspectives can reinforce each other: meaningful structure supports visual scanning and sequential navigation; concise language helps a person scan or listen, but omissions can undermine either. They can also diverge: spatial overview can be efficient visually but require a different representation nonvisually. Compare outcomes, not uniformity.

## Interaction obstacles and preferences

The recurring obstacles below are prompts for inquiry from the Double FW source. They are not mutually exclusive user segments, a full list of human variation or evidence that any individual experiences them.

1. Visual access when sound is unavailable.
2. Nonvisual or spoken access.
3. Reduced or variable visual acuity.
4. Reduced or disrupted hearing.
5. Language and phonological processing.
6. Cognitive load and executive function.
7. Colour perception.
8. Colour or brightness tolerance.
9. Target accuracy and movement.
10. Fatigue and fluctuating capacity.

Investigate strategies that people actually use. The source describes fifteen: larger text; spoken text; high contrast or forced colours; magnification or zoom; dark or alternative colours; pointer; keyboard; touch; voice; captions or visual equivalents to audio; reduced or absent client-side scripting where applicable (an advanced workaround, not a replacement for accessible interactive design); game controllers; remapping; combined input; and assistance or adjustable challenge.

Do not make the list a set of mandatory features for every product. Determine the meaningful capabilities required and offer appropriate routes without making someone disclose disability to unlock them. Respect device and user settings, preserve choices across changing circumstances, and allow adjustment or refusal of automation.

## Technology, resources and the world outside the interface

A polished experience on a recent device is not proof of availability to the wider audience. Investigate the cost of devices, assistive software, data, connectivity and the environment in which people use them. Language coverage, culturally appropriate information and local infrastructure can constrain a person's options. Shared devices and public environments can change privacy and the suitability of voice or persistent settings.

Design a reasonable path through interruptions and constrained services: lower-bandwidth presentation, retained progress, alternatives that do not depend on streaming or a new device, and where appropriate offline, phone, SMS, print or television routes. Consider whether communication has a return path and whether a person can receive, respond, resolve and complete the same meaningful outcome. A fallback is not automatically comparable just because it exists. Investigate how people actually access an organisation and what cost and waiting it transfers to them.

The socioeconomic source advocates measuring these inequalities and addressing them through planning, graceful degradation and representative research. It also contains contextual statistics, policy discussion and example metrics that are not verified here for current use. Do not apply those numbers as universal demographic estimates, targets or legal obligations. The source migration notice explicitly withdraws earlier age-related estimates; do not recreate them or substitute an invented percentage. Use appropriately scoped, approved, current evidence from the indicated demographic owner in a later research stage.

## Turn discovery into design knowledge

Record the intended outcome, conditions, needed capabilities, preferred strategies, uncertainty, observed barriers and meaningful emotional expectations. Name the evidence and its scope. Describe observable relationships rather than infer a diagnosis, assume that a device identifies a person or collapse overlapping needs into one average user. Respect privacy: collect only the information justified by the question, with appropriate consent and governance; consider whether small or intersecting segments could identify people.

Functional performance requirements can help organise needs-based evaluation, including the EAA Annex I Section VII framework where relevant to the research. They are not a taxonomy of identities or a reason to collect sensitive data indiscriminately. A needs-based sample and an appropriate demographic lens answer different questions. If evidence is missing, record the gap and plan accessible research.

Under ED-16, designer-authored scenarios and simulated interactions help test hypotheses; research-informed personas may synthesise real findings; a collective persona may express the documented opinions of a group when grounded in suitable quantitative and qualitative evidence, defensible needs segmentation and relevant experience measures. Require adequate sample coverage and appropriate statistical analysis for each quantitative collective claim. A descriptive distribution is not a significance test. Where a confirmed statistical difference is asserted, require evidence that supports the specified hypothesis, including statistical significance when that method is appropriate; do not impose significance on descriptive, qualitative or equivalence questions without the appropriate analysis. Document segmentation by relevant functional performance requirements in EAA Annex I Section VII where appropriate. The measures may include navigation, task completion and accuracy, task time, content consumption or engagement, expected UX behaviours, preference support and satisfaction with specific aspects of the experience. Report uncertainty, effect sizes and coverage rather than assuming significance alone establishes representativeness. Generated responses add no new participant evidence. Do not turn a first-person source essay into a statistically representative group.

## Design execution handoff

Ask a designer or agent to produce a need-and-context record, not to choose components prematurely:

- Intended outcome and relevant context.
- Functional capability, meaningful choice and emotional expectation.
- Evidence with source, population, conditions and limits; label assumptions.
- Design alternatives and the demands or constraints they introduce.
- Comparison and research questions, including who may be missing.

Use [barriers and comparable experience](barriers-opportunities-and-comparable-experience.md) to evaluate the proposed routes and [the three dimensions of experience quality](../experience-quality/three-dimensions-and-pours.md) to keep human outcomes, brand relationship and implementation visible. The proposed [multimodal design method](../../methodology/multimodal-design/meaning-input-output-and-continuity.md) and [research and co-design guidance](../../methodology/research-and-co-design/research-planning-and-participation.md) develop the questions they must answer.

## Sources and provenance

The [section-level source map](../../sources/batch-01-source-map.json) records the exact source revisions, blob identities and line ranges; the [editorial decisions](../../planning/Editorial_Decisions_and_Resolutions.md) govern the treatment of the source content. The linked materials retain their own scope, author and review status. The five source repositories remain unchanged.

- [SRC-PD03 — Inclusive-Product-Design-Principles / Nonvisual_User_Expectations_Needs_Preferences_and_Outcomes.md](https://github.com/Double-FW/Inclusive-Product-Design-Principles/blob/bf53256476ebd69ef3403b45be317f5401466f68/Nonvisual_User_Expectations_Needs_Preferences_and_Outcomes.md) — Retain the distinct nonvisual perspective; no participant claims.
- [SRC-PD06 — Inclusive-Product-Design-Principles / Principles_First_Person_Sighted_Perspective.md](https://github.com/Double-FW/Inclusive-Product-Design-Principles/blob/bf53256476ebd69ef3403b45be317f5401466f68/Principles_First_Person_Sighted_Perspective.md) — Preserve visual perspective; research methods 13–23 developed in [DT-07](../../methodology/design-practice/from-intent-to-design.md) and [DT-08](../../methodology/research-and-co-design/research-planning-and-participation.md).
- [SRC-KB01 — Accessibility-and-Inclusive-Design-Knowledge-Base / Accessibility Is Not Always Equal.md](https://github.com/Double-FW/Accessibility-and-Inclusive-Design-Knowledge-Base/blob/afb911d2e33094491040604fffc83e1de052f39d/Accessibility%20Is%20Not%20Always%20Equal.md) — Transfer context and planning implications, not dated numbers or unverified targets.
- [SRC-KB06 — Accessibility-and-Inclusive-Design-Knowledge-Base / UX_and_Accessibility_as_Connected_but_Distinct_Disciplines.md](https://github.com/Double-FW/Accessibility-and-Inclusive-Design-Knowledge-Base/blob/afb911d2e33094491040604fffc83e1de052f39d/UX_and_Accessibility_as_Connected_but_Distinct_Disciplines.md) — Preserve all ten obstacles and fifteen preferences; later research and governance assets expand methods.
- [SRC-ED03 — Inclusive_and_Effective_Design / Age_Related_Inclusion_Data.md](https://github.com/Double-FW/Inclusive_and_Effective_Design/blob/b3b3b89ba85d191b66158d8220a4dfad76b5a67d/Age_Related_Inclusion_Data.md) — Retain withdrawal and interpretation boundary.
- [SRC-ED11 — Inclusive_and_Effective_Design / Inclusive_Design_Practice.md](https://github.com/Double-FW/Inclusive_and_Effective_Design/blob/b3b3b89ba85d191b66158d8220a4dfad76b5a67d/Inclusive_Design_Practice.md) — Need-led creative opportunity.
- [SRC-MM03 — Inclusive-Multimodal-UX / Multimodal_UX_Design.md](https://github.com/Double-FW/Inclusive-Multimodal-UX/blob/48a2f1dd42dd0abc69fa416908a7fad5cb5468c6/Multimodal_UX_Design.md) — Human variability lens; detailed modality method in [DT-06](../../methodology/multimodal-design/meaning-input-output-and-continuity.md).
- [REF-08 — Terminology-and-Principles / glossary/foundations.md](https://github.com/Double-FW/Terminology-and-Principles/blob/2cda0c2457e5283b38b7fadd1100ce3e0aa276ec/glossary/foundations.md) — Follow scoped definitions without treating draft registry entries as universally approved.
