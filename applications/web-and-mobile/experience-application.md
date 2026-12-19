---
asset_id: DT-16
title: "Web and mobile experience design"
version: "0.1.0"
content_type: design_application
status: draft_for_review
owner: Double FW
language: en-GB
license: MIT
default_retrieval: false
scope: "Web and mobile applications; source protection families and test intent, not a complete standards assessment, platform API guide or legal claim."
source_map: ../../sources/batch-03-source-map.json
source_ids: ["SRC-KB02","SRC-MM03","B3-REF-38"]
editorial_decisions: ["ED-04","ED-07","ED-08","ED-09","ED-10","ED-14","ED-16"]
framework_references: ["Rams (interpretive adaptation)","POURS (proposed)"]
evidence_status: source_grounded_guidance_not_validated_outcome
---

# Web and mobile experience design

**Draft for review · DT-16** — Apply human-centred multimodal design through native/platform behaviour, responsive structure, media, context, preferences and evidence-based validation. This is proposed consolidated guidance, not validated experience evidence or adopted policy.

## Start with the task and mobile reality

Web and mobile experiences must support people's intentions in changing contexts: device, orientation, available input/output, light, noise, mobility, reach, fatigue, shared space, network and assistive technology. A mobile-first layout is not automatically a mobile-first experience. Map the whole task, including arrival, discovery, authentication, reading, action, confirmation, support, interruption and recovery. Use [multimodal design](../../methodology/multimodal-design/meaning-input-output-and-continuity.md), [content and information](../../design-disciplines/content-and-information/meaning-structure-and-reading.md) and [interaction and usability](../../design-disciplines/interaction-and-usability/interaction-controls-and-recovery.md).

Build on standard web or platform elements and accessibility mechanisms as intended. Prefer native controls where they deliver the required affordance, semantics and behaviour; verify custom ones rather than assume equivalent implementation. Respect native accessibility features, system settings, appropriate input combinations and preference choices. Avoid disabling a platform capability merely to preserve appearance.

## Retain the mobile-source protections and test intent

The pinned mobile guide uses local "must", "must not" and "should" labels. The table preserves those source labels as provenance and design/test intent, **not a declaration of applicability, exact WCAG criterion or external obligation**. Establish authority and scope before adopting each local requirement; keep binding requirements. These review activities do not constitute a comprehensive conformance assessment.

| Source topic (source label) | Context-sensitive design and evaluation |
| --- | --- |
| Alternatives for audio and visual content (must) | Identify material sound, speech and visual content; provide appropriate alternatives preserving essential meaning and timing; evaluate synchronisation and availability. |
| Autoplay (must not) | Prefer user-initiated playback. Identify automatic audio, warnings and immediate control; respect applicable limits, preferences and assistive speech. |
| Metadata (should) | Provide meaningful duration, format and access-service availability; check accuracy and discoverability. |
| Volume control (should) | Where appropriate and supported, independent control of audio layers; test adjustment and mute. |
| Audio conflict (should not) | Check whether media obscures speech or other meaningful output; provide appropriate control and coordination. |
| Colour contrast (must) | Choose readable role combinations and states under relevant conditions; measure against the selected applicable baseline, not aesthetic judgement alone. |
| Colour and meaning (must not) | Do not depend solely on hue for essential information; test labels, patterns, icons or other effective cues. |
| Styling and readability (must) | Separate presentation from meaning; evaluate ordinary content, controls and structure with relevant style overrides or failures. |
| Touch target size (must) | Size controls for realistic precision/reach and applicable platform/standard thresholds; inspect actual interactive area, not just drawn icon. |
| Spacing (should) | Prevent unnecessary adjacent activation; review target spacing in context. |
| Content resizing (must) | Support system scaling/zoom and reflow as relevant; test content, controls, hierarchy, overflow and state, not only text size. |
| Actionable elements (must) | Actual action, visible/nonvisual cues, names and role agree; test findability and activation. |
| Visible focus (must) | Identify focus at supported keyboard/remote/other relevant interaction states; preserve distinction and actual sequence. |
| Consistency (should) | Reusable layout, naming, controls and behaviour; test learnability and familiar patterns. |
| Choice (must) | Support relevant input methods and combinations; test alternative approaches for essential tasks, not every hypothetical platform mode. |
| Adjustability (should) | Useful presentation, speed, sound, timing and contextual preference controls; verify discovery, effect and persistence. |
| Flicker (must not) | Source flags more than three flashes per second. Avoid hazardous flashing; evaluate actual content against applicable technical safety criteria, including their full scope/conditions. Do not treat warnings or controls as proof of safety or a substitute for a required limit. Never expose participants to known hazardous stimuli. |
| Consistent labelling (should) | Shared, persistent and meaningful labels; verify name and behaviour across routes. |
| Indicating language (must) | Specify relevant language and changes through platform mechanisms; inspect pronunciation and comprehension context. |
| Instructions (should) | Concise needed instructions and examples at point of use; avoid visual-only or positional instructions. |
| Focusable elements (must) | Verify operability and meaningful focus for relevant controls, not every decorative object. |
| Keyboard trap (must not) | Check entry, interaction, dismissal and exit; purposeful modal focus management must still allow suitable completion or dismissal, not an inescapable trap. |
| Content order (must) | Compare actual reading/semantic sequence with intended meaning. |
| Focus order (must) | Check sequential and dynamic movement at relevant states, dialogs and transitions. |
| Headings and structure (must) | Inspect logical outline and meaningful hierarchy/landmarks. |
| Grouped elements (must) | Preserve programmatic group/label relationships and meaningful boundaries. |
| Alternatives for non-text content (must) | Inspect context and purpose, equivalent material meaning and interactive destination/action. |
| Decorative content (must) | Use appropriate platform treatment to avoid meaningless announcements; distinguish decorative from missing meaning. |
| Roles, traits and properties (must) | Validate actual name, role, state, value and behaviour with applicable tools and real interaction. |

The source's "Outcome-Based Validation" describes intended outcomes, not a conformance rule. Retain task success, understanding, supported interaction methods, assistive-tech behaviour and adaptability as evaluation questions. Exact numeric requirements and technical methods depend on the applicable standards, platform and design scope; use the owning assurance and platform guidance before declaring a result.

## Responsive and resilient design

Define information and actions before breakpoints, preserve orientation and important choices at narrow/wide layouts and text enlargement. Test real devices, touch exploration, one-handed use, pointer, keyboard, screen reader, voice or other relevant access approaches; inspect the actual implemented state. Account for route changes, overlays, loading, interruptions, offline/poor network, timeouts, input persistence, feedback and safe recovery. Use progressive enhancement where appropriate, with essential functional behaviour and meaningful fallbacks. Do not override system preferences for decorative effects. No requirement to deliver every optional notification channel concurrently.

## Application evaluation

Identify supported product/version, devices and environments, relevant people and needs, applicable requirements and selected outcomes. Combine technical checks, manual interaction, task research, actual end-state evidence and reported experience. Verify no inaccessible route or missing subgroup is hidden by overall completion. Include preference changes, interruptions and alternate channels; assess cumulative effort, actual brand quality, confidence and dignity. Record what is not tested. Route detailed retail controls to [Fair Trade UX Design System](https://github.com/Double-FW/Fair_Trade_UX_design_system), media to [media guidance](../media-and-connected-products/experience-application.md), and generic platform obligations to applicable competent assurance. This is a design application, not a new technical test suite.

## Source and evidence boundaries

Consult the [pinned section-level source map](../../sources/batch-03-source-map.json) for exact source identifiers, section locators, use and ownership. The specialist repositories retain their own decision rights and source statuses; this local asset is a proposed synthesis. No new participant, legal, conformance or live operational result is claimed. Exclude this draft from default production retrieval.
