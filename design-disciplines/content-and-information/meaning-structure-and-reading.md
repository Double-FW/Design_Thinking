---
asset_id: DT-11
title: "Content and information design: meaning, structure and reading"
version: "0.1.0"
content_type: design_discipline
status: draft_for_review
owner: Double FW
language: en-GB
license: MIT
default_retrieval: false
scope: "Information architecture, editorial design, semantic structure and reading; specialist typography and content-delivery requirements remain with their owners."
source_map: ../../sources/batch-03-source-map.json
source_ids: ["SRC-PD03","SRC-PD06","SRC-PD07","SRC-KB02","SRC-ED01","SRC-ED11","SRC-ED17","SRC-ED20","SRC-MM04","B3-REF-06","B3-REF-07","B3-REF-13","B3-REF-14"]
editorial_decisions: ["ED-01","ED-07","ED-08","ED-09","ED-10","ED-14","ED-15","ED-16"]
framework_references: ["Rams (interpretive adaptation)","POURS (proposed)"]
evidence_status: source_grounded_guidance_not_validated_outcome
---

# Content and information design: meaning, structure and reading

**Draft for review · DT-11** — Design the information, hierarchy, language and reading experience independently of visual arrangement while retaining rich expression. This is proposed consolidated guidance, not validated experience evidence or adopted policy.

## Reading is a human experience, not a presentation setting

Identify the information or story a person wants, the decision or expression it supports and the circumstances of use. Design content and its relationships before choosing layout. Reading includes navigating, scanning, listening, Braille, interpreting a diagram, comparing and comprehending, not only seeing text. Brand character, meaningful expression, language, functional reading and reliable technical delivery all matter.

## Information architecture and semantic design

The source structural module is consolidated here. Its purpose is to support understanding, orientation and interaction beyond visual placement. Start with conceptual outline, page/screen purpose, meaningful groupings and progressive disclosure of relevant complexity. Visual and semantic grouping should preserve the same meaningful relationships, without requiring identical representation.

| Design object | Requirement to investigate | Review |
| --- | --- | --- |
| Headings | Describe the section, establish logical main/subtopics; distinguish structure from visual font size. | Read headings alone; can someone understand the outline and find what matters? |
| Containers and grouped items | Define real functional areas, boundaries, shared labels and relationships; avoid nesting or regions only for decoration. | Inspect visual and programmatic grouping; confirm logical task flow. |
| Landmarks and orientation | Establish distinguishable, consistent regions and primary content; support direct routes around repetition. | Make an orientation map and test navigation without visual scanning. |
| Reading and interaction order | Preserve meaningful sequence, context before action, names and grouping when layout reflows or uses another mode. | Examine the actual sequence, not just a desktop screenshot. |
| Navigation and transitions | Communicate location, choices and progression; preserve context and provide return/recovery. | Deep-link, navigate, switch, return and examine attention and state. |
| Roles and states | Name the actual control and role; expose current selected, expanded, unavailable, pending and other material state; result must agree with cue. | Inspect behaviour and semantics; check names in isolation and with context. |

Stable hierarchy, direct routes, finite sets, boundaries, purposeful headings and concise action names enable someone to construct a sequence without reconstructing the entire interface. Visual scanning also benefits from clear hierarchy and meaningful regions. Use [interaction design](../interaction-and-usability/interaction-controls-and-recovery.md) for actual affordance, signifier, focus and state behaviour. Semantic structure helps but is not proof of accessibility or conformance.

## Meaning, language and editorial decisions

Write for purpose, audience, language, literacy and context. Put important words early, use persistent helpful names, clear instructions, familiar and consistent terms, plain language as appropriate to the subject and precise language where needed. Preserve specialist concepts, cultural expression and important conditions. Remove needless repetition, not context needed for understanding. Provide definitions, examples and progressive detail; distinguish an unresolved condition from a confirmation. Do not use a visual position, shape or colour as the only instruction. Identify language and language changes using applicable platform mechanisms; design for translation, script direction and expansion.

Voice and tone are brand expression. Clarity need not erase humour, character, narrative or identity. Use the [branding language guidance](https://github.com/Double-FW/Accessible_Branding_Systems/blob/c222a0f85f2ebf37323a1e48df92fd17aae40f00/guidance/07-language/voice-tone-and-comprehension.md) to investigate tone and comprehension separately. Microcopy is interaction: anticipate uncertainty, convey action, consequences, error, recovery and what matters.

## Represent the meaning rather than the pixels

- Identify the purpose of an image, diagram, chart, icon, animation, map or media in context. If purely decorative, apply appropriate platform treatment; empty alternative is different from missing meaning. A redundant cue should not create repeated speech.
- Meaningful imagery needs appropriate textual or other representation: convey purpose, content and relevant identity/context, without guessing sensitive personal characteristics. If the image is interactive, name the action or destination.
- A chart may need a summary of question, relationship, salient values, trends, exceptions and available data; a map may need routes, destinations, distances or spatial relationships; a table is useful where relationships justify it, with meaningful headers and navigation. A long linear description is not always the best equivalent. Use alternate structured data and interaction where useful.
- Audio and moving media carry speech, sound, visual action, narrative and expressive information. Appropriate captions, transcripts, description or other alternatives must preserve relevant meaning and timing. Use [media application guidance](../../applications/media-and-connected-products/experience-application.md) and the specialist owner.
- Test actual meaningful information and decisions in each relevant representation, not simply the existence of an alternative. Do not infer that identical emotional response follows.

The [branding text-alternative decision process](https://github.com/Double-FW/Accessible_Branding_Systems/blob/c222a0f85f2ebf37323a1e48df92fd17aae40f00/guidance/06-text-alternatives/decision-process.md) owns detailed asset treatments and review; it is not a reason to narrate every visual element.

## Reading and typography as emotional, functional and technical design

Legibility concerns identifying characters; readability concerns reading connected text; comprehension and experience depend also on context, structure, language, motivation, familiarity, effort and purpose. Evaluate typography as an expressive system, not merely a font file. A font that works for a short heading may not serve sustained reading or compact control labels. The specialist [Accessible Typography for UX and Brand Systems](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems) owns principles, evaluation and technical considerations.

Use contextual starting points from the original typography guide, not universal thresholds: it offers a common baseline of 16px for body text, often 50–75 characters per line, and generous line, paragraph and word spacing. These are illustrative defaults for some Latin-script digital reading contexts; validate against content, language/script, typeface metrics, device, distance, age, reading strategy, zoom and user preference. Do not apply them as fixed rules for signage, games, XR, other scripts or every audience. No named typeface, dyslexia font, sans-serif or setting is universally best.

- Choose distinguishable characters, appropriate weight, meaningful hierarchy, left alignment for relevant left-to-right reading contexts and avoid arbitrary all-capitals, long italics, justified spacing or text over busy imagery that creates undue effort. Preserve meaningful artistic expression in context and provide readable alternatives where needed.
- Support user-controlled size, spacing, reflow, contrast and colour preferences, appropriate font fallback and system modes; avoid clipping, overlap, loss of function and loss of brand meaning. Use real text rather than images of text when possible; support linked text purpose and distinguish actions without colour alone.
- Test representative content, different languages/directions, long words, numeric content, error states, low vision/zoom and varied reading approaches. Icons, emoji and Unicode can have unexpected pronunciation or meaning; provide clear context rather than assume a universal reading.
- Test emotional character and perceived quality separately from observed reading and comprehension and technical rendering. Review changes over time; retain brand equities through naming, structure, tone and behaviour as visual settings adapt.

## Design handoff

Provide an information outline, content purpose and audience, structure/role map, meaningful alternatives and context, visual and nonvisual reading order, language/direction, typography roles and variants, interaction and state copy, relevant authority and implementation requirements, evidence questions and owner. For research use [DT-08](../../methodology/research-and-co-design/research-planning-and-participation.md), [DT-09](../../methodology/comparative-evaluation/comparing-design-approaches.md) and [DT-21](../../outcomes-and-evidence/measurement/meaningful-measurement.md). Inspect semantic implementation and real task behaviour before claiming success; a screenshot or outline cannot establish actual use.

## Source and evidence boundaries

Consult the [pinned section-level source map](../../sources/batch-03-source-map.json) for exact source identifiers, section locators, use and ownership. The specialist repositories retain their own decision rights and source statuses; this local asset is a proposed synthesis. No new participant, legal, conformance or live operational result is claimed. Exclude this draft from default production retrieval.
