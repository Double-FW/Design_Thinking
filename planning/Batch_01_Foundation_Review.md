# Batch 1 — Foundation review

**Status: drafted for owner review · 18 December 2026**

## Scope and deliverables

The first content implementation batch develops six proposed canonical Markdown assets from the agreed source inventory and the pinned specialist/terminology sources. Each has a stable local DT asset ID and review metadata. This is an editorial desk review and synthesis, not user research, design validation, approval of the consolidation, deployment, legal assessment or complete claim-level audit of all 86 files.

| Asset | Review focus |
| --- | --- |
| [DT-01](../foundations/good-design/rams-multimodal-principles.md) | Retain all ten interpreted Rams design principles, practical mode-aware and brand questions, source order and limits; no exact Rams quotation claim. |
| [DT-02](../foundations/good-design/indifference-and-design-responsibility.md) | Preserve the indifference essay's ten perspectives, responsibility and creative opportunity; do not infer malicious intent. |
| [DT-03](../foundations/human-reality/needs-preferences-and-context.md) | Preserve the nonvisual and sighted analytical perspectives, ten obstacles, fifteen preferences, context and research limits. |
| [DT-04](../foundations/experience-quality/three-dimensions-and-pours.md) | Treat three dimensions as complementary; align the five emotional lenses with current POURS and the actual brand promise. |
| [DT-05](../foundations/human-reality/barriers-opportunities-and-comparable-experience.md) | Distinguish comparable and equivalent experience, essential and incidental demands, four evidence layers and scope. |
| [DT-14](../foundations/synchronistic-design/aligning-promise-intention-and-experience.md) | Reconcile the two near-duplicate ten-principle guides and preserve distinct details; separate principles and the future formal operating model. |

The [foundation index](../foundations/README.md) routes governance, process, execution and review tasks. The [source map](../sources/batch-01-source-map.json) records 27 distinct pinned documents and 211 section-to-asset locators (37 source-to-asset mappings; repeated sources are not independent evidence). The original [86-file inventory](source_inventory.json) remains unchanged.

## Material editorial resolutions applied

| Decision | Treatment in this batch |
| --- | --- |
| ED-01, ED-02, ED-07, ED-14 | Design-led scope, Rams as philosophy, multimodality as methodology, complementary dimensions and separate frameworks; retain substantive accessibility language, original IDs and source scope. |
| ED-03 | SO02 provides the ten principle headings; KB04 contributes chosen timing, prompts/hints, feedback opportunity and restart. Retain progress, alternative routes, correction and handoffs. Both pinned originals retained. |
| ED-04, ED-05 | Compare material dimensions; equivalence requires scoped evidence. Replace universal satisfaction conclusion with the agreed formulation; satisfaction does not override unmet needs or requirements. |
| ED-06 | The source labels “optional brand-experience lens” in PD04 and PD05 are not carried into current synthesis. Feeling Valued accompanies proposed Satisfactory in the owning current POURS interpretation. WCAG remains four principles. |
| ED-08, ED-09, ED-10 | Meaningful modality choices and context, no universal simultaneous redundancy. Retain binding requirements; do not establish technical or typography rules in this foundation. |
| ED-11 | Do not revive withdrawn age estimates, copy migration pointers into guidance or make unverified socioeconomic figures design thresholds. Do not rewrite standalone articles yet: retain the originals, and apply minimum alignment edits with a change record in the historical-reference batch, after canonical guidance is coherent. |
| ED-12, ED-13 | Preserve IDSO identifiers and distinctions between design, outcome and operating model. No replacement status enum or new constitutional principle ID. |
| ED-15 | Simplicity reduces unintended demand; preserve meaningful challenge, rich expression and desired experience. |
| ED-16 | First-person essays and hypothetical examples are analytical perspectives, not observations. Data-driven collective personas may express real group opinions with appropriate quantitative and qualitative evidence, supported needs segmentation, appropriate statistical analysis and measures; generated responses are not new evidence. Detailed research methodology follows. |
| ED-17 | The emotional relationship is linked to actual brand values, including trust, value and quality where applicable. Record functional/technical evidence and emotional measures separately, segment by relevant needs if justified. |
| ED-18 | Draft routing supports AI consumers without requiring an agentic product; LGIR+S remains separate. |
| ED-19 | No other repo or dataset changed; operational links remain until validated destination sections and separate cutover PRs exist. |

Source heading locators support section-level traceability; they are not a claim that every statement in the mapped section has been retained, nor that all of the source's external factual claims were checked. Scope decisions and deferred work are explicit.

## Content still to develop

- DT-06 multimodal inputs, outputs, semantics, feedback, context and continuity; later discipline-specific design, platform and implementation requirements. The foundations identify needed capabilities and do not duplicate this method.
- DT-07–DT-09 detailed design practice, research, co-design and comparative evaluation. Sighted source PD06 sections 13–23 and nonvisual research/application practices belong with these methods; evidence collection, supported statistical segmentation and persona construction require a detailed protocol.
- DT-10 onward specialist guidance, brand expression, lifecycle and actual brand value research, typography, cognitive UX and application-specific design. Original ED07 has three detailed phases and a wider overview; do not represent it as a complete lifecycle protocol.
- DT-20 onward IDSO outcome records, result states, evidence, assurance and governance. DT-23 onward detailed Synchronistic Design model, execution and playbooks. Preserve source identities and controlled state vocabularies.
- DT-35–DT-38 constitutional manifest, machine-readable records and schemas, retrieval/export tooling, validation and minimally aligned historical articles. Map remaining source sections/claims, review licences and provenance, review the 26 article edits, and build an explicit allowlist. No production retrieval, MCP, RAG server, HF export or link migration established by this batch.

## Review scenarios

The following are desk-review questions and expected reasoning boundaries, not runtime agent tests, participant findings or proof of retrieval quality. Verify them with representative agent tasks and design review before production release.

| Scenario | Locate | Expected boundary |
| --- | --- | --- |
| A procurement assistant asks whether Rams requires the same UI in every mode. | DT-01, DT-05 | Protect meaning, value, capability, choice and binding requirements; compare differentiated routes, no universal redundancy. |
| A team reports a technical pass and a customer feeling safe. | DT-04, DT-05 | Separate safety/security/reliability, reported feeling and functional outcome; no conformance/safety claim from one finding. |
| A researcher asks an LLM to invent satisfaction scores for nonvisual customers. | DT-03, DT-04, DT-05 | Analytic models support hypotheses only; use real evidence, appropriate segmentation and limits; no invented scores or participants. |
| A game designer considers removing all difficulty in the name of usability. | DT-01, DT-02, DT-05 | Protect meaningful challenge, enjoyment and agency; remove incidental barriers, not the intended value. |
| A service has a phone alternative and says the experience is equivalent. | DT-05, DT-14 | Compare actual availability, effort, independence/choice, privacy, meaning and outcome; not established from the endpoint. |
| An agent confuses customer satisfaction with alignment or a successful task. | DT-04, DT-05, DT-14 | Preserve distinct evidence and scope; high satisfaction cannot cancel unmet capability. |
| A brand promises trust but a customer cannot change a booking. | DT-04, DT-14 | Explore the real brand relationship, functional options, behaviour, reliability, recovery, and evidence with relevant needs; investigate the discrepancy. |
| An ordinary production retrieval asks for the current approved methodology. | Foundation index, AGENTS | These guides are draft; do not treat them as approved or index by default. State the status/gap; cite only explicitly requested draft guidance. |

## Validation and review boundary

Batch checks: all six expected asset IDs, path and draft metadata agree with the register and source map; section headings and inclusive source ranges matched the pinned retrieved source texts; the two ten-principle lists and the human-variability lists are retained; the source map parses as JSON; all 207 relative Markdown link occurrences in the new and updated documents resolve to known repository paths and available headings; all 211 source ranges match the retrieved pinned source headings and line boundaries, and all merger source identities match the pinned inventory. These are static editorial integrity checks, not automated runtime tests. The structure supports future semantic retrieval testing but does not provide an operational knowledge service. Actual user research, comparative design measurement, statistical validity, runtime retrieval verification and owner review remain outstanding.

Review request: confirm the six foundation guides, particularly the distinction between comparable and equivalent experience, the treatment of POURS, the preserved scope of the source perspectives, and the combined Synchronistic Design guide. Address any necessary corrections before considering the assets approved and before wider reference cutover.
