---
asset_id: DT-21
title: "Meaningful measurement of design and experiences"
version: "0.1.0"
content_type: evidence_guidance
status: draft_for_review
owner: Double FW
language: en-GB
license: MIT
default_retrieval: false
scope: "Product, service, brand and experience measurement; no universal targets, validated questionnaire, legal assessment or market impact forecast."
source_map: ../../sources/batch-02-source-map.json
source_ids: ["SRC-KB03","SRC-KB01","SRC-KB06","SRC-ED14","B2-REF-02","B2-REF-01","B2-REF-07","B2-REF-05","B2-REF-12"]
editorial_decisions: ["ED-04","ED-05","ED-06","ED-07","ED-12","ED-16","ED-17","ED-18"]
framework_references: ["IDSO-01–20","SX01–SX09 (source local categories)","POURS (proposed)","Section VII functional lenses (research use)"]
evidence_status: source_grounded_guidance_not_validated_outcome
---

# Meaningful measurement of design and experiences

**Draft for review · DT-21** — Measure behaviour, technology, reported experience, actual brand values and equity with explicit definitions, coverage, uncertainty and evidence boundaries. This is proposed consolidated guidance, not validated experience evidence or adopted policy.

## Measure what a person is trying to achieve

Counting defects, features or completed journeys can be useful but cannot alone tell us whether a product works for the reality in which people live. Good measurement investigates meaningful opportunity, value and experience. Set the question, purpose, scope, version, decision owner and evidence needed before choosing a metric. Identify intended people, contexts, devices, channels, task, actual correct end state, values and consequences of failure. Use [experience quality](../../foundations/experience-quality/three-dimensions-and-pours.md), [the IDSO framework](../outcome-framework/service-outcomes.md) and [research planning](../../methodology/research-and-co-design/research-planning-and-participation.md). Choose contextual targets with evidence and authority; measures and thresholds below are practical prompts, not statutory clauses or universal acceptance standards.

## Four complementary evidence layers

| Layer | Examples | Boundary |
| --- | --- | --- |
| Technical and design | Requirement assessments, manual inspection, architecture, semantics, supported settings, input/output behaviour, compatibility, reliability and recovery checks. | An implementation result does not establish how people act or feel, legal conformity or every use context. |
| Behavioural | Correct completion, attempts, entry/exit, errors, navigation, wait/effort, support, consumption, control and voluntary participation. | An event or observed pattern does not establish motivation, disability, emotional experience or all absent users. |
| Experiential | Real participant accounts and appropriate measures of understanding, confidence, effort, dignity, satisfaction, control, enjoyment and brand interpretation. | Reported feelings and ratings do not prove technical reliability, safety, accuracy or causation. |
| Equity | Differences and distributions across relevant needs, preferences, contexts and routes, including cumulative costs, non-entry and abandonment. | Averages or a handful of users cannot establish fair opportunity for everyone. Intersectional groups cannot simply be added. |

The technical layer enables understanding of the design, behavioural measures show what people actually did, experiential questions reveal what mattered, and equity asks whose opportunities differ. All four answer different questions; use them in combination where material. Technical compliance does not mean a satisfactory experience, and neither favourable ratings nor independent success erase applicable failures.

## Operationalise specific outcomes

The table uses the owning POURS Satisfactory guide's **SX01–SX09** research categories as a reference, not a new outcome registry. IDSO references identify relevant existing outcomes (many-to-many, indicative—not an automatic status or legal crosswalk). Select the exact IDSO records for the task and keep their full definitions and warnings. Measures may have narrower scope than the full IDSO outcome.

| SX category | Define and observe | Related IDSO examples | Interpretation |
| --- | --- | --- | --- |
| SX01 Navigation and orientation | Finding a destination, recognition of location, backtracking, detours, ability to return without losing progress; satisfaction with navigation. | IDSO-04, IDSO-05, IDSO-15 | Page arrival alone is insufficient; distinguish discoverability from comprehension. |
| SX02 Correct task completion | Verified correct end state, attempts, inability to enter, independent/chosen/forced support, incorrect completion, abandonment, satisfaction with result. | IDSO-09, IDSO-12 | Clicks or a displayed success message may not prove outcome. |
| SX03 Acceptable time and effort | Active time, waiting, rest, retries, support queues, physical/cognitive demand and reported satisfaction with effort. | IDSO-10 | Do not treat speed as universal quality; retain non-completion and context. |
| SX04 Choice and preferences | Discoverability, availability, ability to use, change/decline, retain settings, switch modes and chosen support; reported satisfaction with preferences. | IDSO-03, IDSO-06, IDSO-12, IDSO-15 | A settings menu is not proof of effective choice; avoid identity inference. |
| SX05 Content consumption and understanding | Meaning obtained, read/listened/viewed in chosen mode; ability to understand relevant relationships and consequential decision; satisfaction with content. | IDSO-01, IDSO-02, IDSO-05 | Page views, playback or recall alone do not show meaningful understanding. |
| SX06 Voluntary engagement | Meaningful interaction, participation, collaboration, enjoyment, choice to pause/disengage/return; reported experience. | IDSO-19, IDSO-20, IDSO-12 | More clicks or longer sessions may signal friction; avoid strategies that force engagement. |
| SX07 Continuity and recovery | Interruption, lost work, known state, correction, resumption, transition, repeated disclosure and unresolved effects. | IDSO-11, IDSO-15 | A recovery route needs usable access and comparable quality. |
| SX08 Dignity, identity and support | Effective and respectful support, privacy, autonomy, appropriate support choices, participant account. | IDSO-08, IDSO-12, IDSO-13, IDSO-17 | Differentiate chosen support from dependency; don't demand diagnosis. |
| SX09 Satisfaction and expectation | Reported response to outcomes, process, recovery, expectations and priorities; record item, scale, response count and context. | IDSO-16, IDSO-17, IDSO-18 | Not a proxy for independently correct completion, loyalty, safety or conformance. |

Expected UX behaviours are also measurable: did an affordance, signifier, convention, grouping, state, control or feedback correspond with actual behaviour and expectation? Observe where it did not, errors and correction, then ask the participant why it mattered; do not infer a need or opinion from clicks. Use DT-07 for the action/cue record, and preserve actual cognitive-principle identities from the owning [Cognitive UX Design](https://github.com/Double-FW/Cognitive-UX-Design) source.

### Define denominators, units, timing and instrument

Before collection, define invitation/eligibility, participants, opportunities, attempted tasks, unable to start, correct end state, incomplete/incorrect result, abandonment, and valid/non-response. Choose mutually exclusive primary outcome categories and keep chosen/forced assistance, failure reason, technology/context and outcomes as attributes. Distinguish rates over all eligible opportunities from rates among defined attempts or respondents; explicitly label which question a denominator answers. Do not silently omit non-entry, people unable to respond or excluded cases.

For illustration only, a study that invites 20 eligible people, 2 unable to start, 15 completing correctly and 3 abandoning would report 15/20 (75%) correct among the 20 invited eligible study participants, and 15/18 (approximately 83%) among the 18 who started, if all 20 were asked and accounted for. Neither proportion is a population estimate, and the two people unable to start remain visible. Report chosen and forced support among those who complete rather than relabel all 15 independent. This arithmetic example is not real research.

For time, define start and stop events, task accuracy and conditions, active interaction versus waiting, pauses and interruptions, support and recovery. Show distributions or appropriately protected case detail and missing/non-completed tasks separately; the mean of successful cases alone can make exclusion invisible. Time to take in valuable information, enjoy a product or decide with confidence is not always undesirable. Compare like meaningful outcomes, not arbitrary universal timing bands.

For content and engagement, identify the intended information, value or participation and what evidence demonstrates it; people can consume meaning in different formats. Do not use time spent or attention capture as unconditional goals. Avoid unnecessary memory tests. For preferences, evaluate the actual operations and persistence under relevant changes. For surveys, state exact question, instrument version, scale direction and anchors, timing, context, valid count, missing-data codes and non-response; pilot accessible language and collection. A locally drafted item or scale is not automatically validated.

## Measure actual brand values and emotional resonance

Use the organisation's real, approved values and promise, their source/version and intended behaviour. Research the interpreted meaning, not only the perception of a mark or a list of designer-selected emotions. Trust, value, quality, care, identity or delight are examples, not mandatory brand values. An actual brand may emphasise something different. Connect signals, behaviours and resulting meaning across the relationship, including waiting, support, exit, complaints and recovery.

For each value specify the promise, observable design/service expectation, task and other relevant conditions, open question, potentially disconfirming evidence, separate functional and technical evaluation, and proposed appropriate reported measure. Ask open questions before introducing specific brand values and optional Feeling Seen, Capable, Confident, Safe and Valued lenses. Investigate participant language and differing interpretations. Ask about process, result and recovery separately; an unwelcome underlying outcome is not necessarily a poor service encounter. Keep feeling safe separate from safety, security and reliability.

For any rating report scope, response count, question, scale, distribution, uncertainty and limitations. Analyse material differences across relevant functional needs/preferences and contexts when adequately supported by sampling, evidence and privacy. Capture emotional quality in ordinary customer research, not only specialist testing. Investigate brand values rather than assume that feelings cause loyalty, purchase or market benefit. Use the [owning brand research guide](https://github.com/Double-FW/POUR-for-Branding-Systems-and-CX/blob/0b6a6998f9c05edcf6f883bced334f178148c6f7/Brand_Values_and_Inclusive_Experience_Research.md).

## Segmentation, statistics and data ethics

Select functional performance lenses in EAA Annex I Section VII when relevant to the question, separately from legal applicability, identity and demographics. Use the research protocol for individual a–k prompts, overlapping segments (privacy is cross-cutting), and actual context. The same settings and preferences can reflect many needs; do not infer sensitive attributes. Use credible benchmark and sampling rationale; document invited/responded, non-entry, non-response, coverage, weights and excluded contexts. Where data are inadequate for a group claim, record uncertainty and plan further research rather than fabricate a difference.

Predefine measures, hypotheses, comparison plan and practically relevant differences for confirmatory analysis. Appropriate sample and statistical method, effect sizes, uncertainty, assumptions, missing data, selection, group overlaps, repeated measurements and multiple comparisons may bear on the validity of the analysis. Have competent analysts review material conclusions. Statistical significance alone cannot establish representativeness or relevance; non-significance alone cannot prove equivalence. A small formative observation can identify a material barrier without making a population claim. Do not manufacture variance from means or treat correlation or a before/after difference as causation. Do not require statistical significance to act on a reproducible serious design issue. Keep negative cases.

Needs data should not discard demographics needed to understand whom an organisation serves, especially people excluded from current services, socioeconomic constraints and market opportunity. However, measuring access needs does not require surveillance, profiling or a permanent disability register. Data ethics guidance requires justified purpose, minimum necessary data, responsible handling, separate permissions for reuse, secure evidence and privacy-safe reporting. Aggregation and off-estate collection do not automatically anonymise. Retain adverse experiences in authorised evidence even when a breakdown cannot safely be published.

The metrics source discusses captions, market expansion, ROI and technology examples. Treat them as prompts to investigate value to people and the organisation, not verified numerical claims or guaranteed returns. Shared benefits beyond people who depend on a feature are opportunities to learn, not reasons to stop measuring those needs. Do not use withdrawn demographic estimates or unverified data targets from legacy documents.

## Use in collective personas and governance

A data-driven collective persona may represent documented opinions, distributions and themes for a defined group. It inherits evidence attributes, sample and limitations from the actual research. Follow DT-08's claim and permission gates; never treat generated responses as new measurements. For actual decisions use [comparative evaluation](../../methodology/comparative-evaluation/comparing-design-approaches.md). Set follow-up measures after change, inspect negative and conflicting results, and monitor real outcomes and brand experience across releases.

For a measurement record include: question/decision; service/task/version/context and relevant needs; selected IDs and source definitions; measure/instrument/unit/denominator and authority/threshold rationale; population/sampling/coverage; protected evidence refs; results, subgroup differences, uncertainty, negative cases and limitations; finding type and permitted claim; accountable owner, action and review. Blank methods and protected aggregates are suitable for repository publication only after review. This guide introduces no participant results, universal validated scales, benchmarks or automated data collection.

## Consolidation sources and provenance

The [section-level source map](../../sources/batch-02-source-map.json) records exact pinned revisions, Git blob identities, inclusive heading line ranges, source roles and retained scope. [Agreed editorial decisions](../../planning/Editorial_Decisions_and_Resolutions.md) govern source treatment. The five original repositories and independent specialist sources remain unchanged.

- [SRC-KB03 — Accessibility-and-Inclusive-Design-Knowledge-Base / Stop_Counting_Start_Designing_Rethinking_Accessibility_Metrics.md](https://github.com/Double-FW/Accessibility-and-Inclusive-Design-Knowledge-Base/blob/afb911d2e33094491040604fffc83e1de052f39d/Stop_Counting_Start_Designing_Rethinking_Accessibility_Metrics.md) — Four layers, meaningful needs/demographic analysis, privacy and warranted market hypotheses.
- [SRC-KB01 — Accessibility-and-Inclusive-Design-Knowledge-Base / Accessibility Is Not Always Equal.md](https://github.com/Double-FW/Accessibility-and-Inclusive-Design-Knowledge-Base/blob/afb911d2e33094491040604fffc83e1de052f39d/Accessibility%20Is%20Not%20Always%20Equal.md) — Context and coverage; no unverified targets or statistics.
- [SRC-KB06 — Accessibility-and-Inclusive-Design-Knowledge-Base / UX_and_Accessibility_as_Connected_but_Distinct_Disciplines.md](https://github.com/Double-FW/Accessibility-and-Inclusive-Design-Knowledge-Base/blob/afb911d2e33094491040604fffc83e1de052f39d/UX_and_Accessibility_as_Connected_but_Distinct_Disciplines.md) — Meaningful measures, context, safeguards.
- [SRC-ED14 — Inclusive_and_Effective_Design / Inclusive_Digital_Service_Outcome_Dataset.md](https://github.com/Double-FW/Inclusive_and_Effective_Design/blob/b3b3b89ba85d191b66158d8220a4dfad76b5a67d/Inclusive_Digital_Service_Outcome_Dataset.md) — Preserve evidence sufficiency and outcome scope.
- [B2-REF-02 — POUR-for-Branding-Systems-and-CX / Satisfactory_Customer_Experience_Outcomes.md](https://github.com/Double-FW/POUR-for-Branding-Systems-and-CX/blob/0b6a6998f9c05edcf6f883bced334f178148c6f7/Satisfactory_Customer_Experience_Outcomes.md) — Preserve all nine SX identifiers, original meanings; local relation to IDSO not replacement.
- [B2-REF-01 — POUR-for-Branding-Systems-and-CX / Brand_Values_and_Inclusive_Experience_Research.md](https://github.com/Double-FW/POUR-for-Branding-Systems-and-CX/blob/0b6a6998f9c05edcf6f883bced334f178148c6f7/Brand_Values_and_Inclusive_Experience_Research.md) — Actual brand values, emotional and functional evidence.
- [B2-REF-07 — European-Accessibility-Act-EAA-Compliance-Approach / guides/04-customer-outcomes-and-research.md](https://github.com/Double-FW/European-Accessibility-Act-EAA-Compliance-Approach/blob/5a1945a77f45c588596151f9d3ad02caa6aab4c9/guides/04-customer-outcomes-and-research.md) — Statistical validity, denominators and coverage.
- [B2-REF-05 — Terminology-and-Principles / glossary/experience.md](https://github.com/Double-FW/Terminology-and-Principles/blob/2cda0c2457e5283b38b7fadd1100ce3e0aa276ec/glossary/experience.md) — Terminology scope and measures.
- [B2-REF-12 — Data_Ethics_and_Disability / Nothing_About_Us_Without_Us.md](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/0286f4de6aac49de54260b6ebf7888a1c075d3c3/Nothing_About_Us_Without_Us.md) — Needs-based research coverage, ethical interpretation.
