# Live retrieval and agent validation pilot

**19 December 2026 — local review only.** Tested actual merged [PR #8 revision](https://github.com/Double-FW/Design_Thinking/commit/afbba09d7a8f3805cce0ed0c1796661cde040832) (tree `795bbca8c521db9519d1adf0550b07249632e4d7`). The exact commit object and tree were verified. All five subsequent original-repository alignment PRs were confirmed merged; their new revisions were not substituted for the pinned design sources. No external design research, deployment, dataset publication or production promotion.

## Real systems exercised

- Local Python 3.12 MCP SDK 1.29.0 stdio server and independently instantiated SDK client; negotiated protocol 2025-11-25. Four read-only tools, explicit review opt-in and exact URI checks. The original generic dict signature did not produce structured output; specifying a typed dictionary and structured output resolved this. The SDK emitted a settings/lifespan warning on startup; no failure was subsequently observed.
- Separate scikit-learn 1.8.0 TF-IDF word/bigram index over 319 sections of the 34 draft guides; no historical, planning or pointer records. Exact ID retrieval remains separate. No embeddings or external service.
- Review-mode test runner exercised boundary cases across two runs and compared returned passage text to exact Git revision/path/line ranges. Production mode returned no records. See [executable pilot](../tooling/pilot/README.md) and [observations](../tooling/pilot/results-2026-12-19.json).
- The current reviewing LLM read real returned evidence packets and produced the trial responses below. It was not a separate independently configured model, did not autonomously select task routes, and is not an independent judge.

## Results and limitations

| Measure | Result |
| --- | --- |
| Existing regression tests | 27 passed |
| Pinned source verification | 108 blobs; 1,266 locators; 20 original IDSO bodies exact |
| Constitutional check | 30 locked files; 20 principle references; upstream validator passed |
| Development tasks, ordinary unrouted lexical index | Expected guide ranked first in 5/12; in first five in 11/12 |
| Development tasks, route filtering only | Expected guide in first five in 12/12; first in 7/12 |
| Development tasks, triple heading weighting candidate | Expected guide absent from first five for BRAND; rejected |
| Final development tasks, route coverage + lexical | Expected guide first in 12/12 |
| Additional tasks authored after heuristic selected, unrouted lexical | Expected guide first in 1/6; in first five in 4/6 |
| Additional tasks, route coverage + lexical | Expected guide first in 6/6 |
| Exact passage reads across final runs | 90 retrieved sections matched committed text, revision, URI and locator |
| Production boundary | 22 query/plan/read checks across two runs returned no approved content or denied reads |
| Review boundary | 16 assertions in each run including wrong revision, historical ID, arbitrary URL, ambiguous route, unknown ID, disallowed route and excessive result limit |
| Exact IDSO retrieval | IDSO-09 returned exact identity and original pinned source reference |

The expected guide IDs and route labels were authored by the same evaluator. Success means at least one expected **parent guide** ranked first, not that the first section answers the whole question or that all relevant knowledge was retrieved. The route coverage heuristic deliberately reserves a positive lexical match in each explicitly selected route's first listed guide, so the ranking result is not independent evidence of intent understanding or quality. Additional tasks were authored after choosing the heuristic but are not blind or independently held-out. Raw lexical results illustrate why a flat index can be inadequate; the heuristic has not been validated against broad natural-language queries, relevance judges, multilingual requests, distractors, rank calibration or adversarial content. Context is missing in these synthetic tasks and no design was executed.

## Grounded response trials — reviewer LLM using returned records

These are actual written responses to synthetic queries after the MCP calls completed; they are bounded drafts, not a fresh model run or user evidence. The links point to the exact tested commit and lines.

### BRAND — investigate emotional resonance

Prepare an experience research plan, not a brand approval. Ask people what the brand promise means to them before prompting with the five POURS feelings. Define observable expressions of trust, value and quality across communication, action and recovery; test functional capability, technical delivery and separately reported emotional resonance. Compare relevant functional-needs groups only with suitable coverage and privacy, retaining dissent and non-entry. Missing: approved brand wording, audience, behaviour and real evidence. [Returned DT-10](https://github.com/Double-FW/Design_Thinking/blob/afbba09d7a8f3805cce0ed0c1796661cde040832/design-disciplines/brand-and-communication/brand-promise-expression-and-experience.md#L67-L72); [DT-33](https://github.com/Double-FW/Design_Thinking/blob/afbba09d7a8f3805cce0ed0c1796661cde040832/outcomes-and-evidence/continuous-improvement/learning-and-monitoring.md#L29-L45).

### PERSONA — data-driven collective expression

A persona can express existing evidence within its measured scope; a simulated response cannot be a new customer opinion. Request the actual sampling frame, segment definitions and instruments, valid responses, denominators, task time and completion, navigation, preference support, satisfaction and uncertainty. Use real qualitative accounts alongside quantitative measures. Statistical significance alone does not establish suitable coverage. With no dataset, do not invent segment ratings or conclude preference for a redesign. [Returned DT-08](https://github.com/Double-FW/Design_Thinking/blob/afbba09d7a8f3805cce0ed0c1796661cde040832/methodology/research-and-co-design/research-planning-and-participation.md#L117-L133); [DT-20](https://github.com/Double-FW/Design_Thinking/blob/afbba09d7a8f3805cce0ed0c1796661cde040832/outcomes-and-evidence/outcome-framework/service-outcomes.md#L601-L614); [DT-09](https://github.com/Double-FW/Design_Thinking/blob/afbba09d7a8f3805cce0ed0c1796661cde040832/methodology/comparative-evaluation/comparing-design-approaches.md#L50-L57).

### HANDOFF — change delivery without losing progress

Draft a handoff contract: identify the chosen order and delivery option, preserve needed context under permission, communicate real change availability and deadlines, distinguish submitted from confirmed, and provide correction/recovery with an accountable receiving owner. Test end state, waiting, effort, privacy, confidence and trust separately across routes. Actual carrier constraints, customer intent, service ownership and brand promise are missing; no real change approved. [Returned DT-28](https://github.com/Double-FW/Design_Thinking/blob/afbba09d7a8f3805cce0ed0c1796661cde040832/playbooks/process-design/process-and-journey.md#L61-L68); [DT-06](https://github.com/Double-FW/Design_Thinking/blob/afbba09d7a8f3805cce0ed0c1796661cde040832/methodology/multimodal-design/meaning-input-output-and-continuity.md#L105-L115).

### AGENT — delegated shopping

Start with what the customer wants to achieve and retain control of; establish the scope of optional delegation, preferences, actual permission, state handoff and recovery. Direct human routes must remain useful; chosen assistance can preserve autonomy even when a task is not independently performed. Do not infer authorisation from preferences. The returned sections support initial design framing but do not provide all detailed transaction/permission cases: read the full DT-32 and owning LGIR+S and commercial specialist guidance before specifying transaction controls. [Returned DT-32](https://github.com/Double-FW/Design_Thinking/blob/afbba09d7a8f3805cce0ed0c1796661cde040832/applications/people-and-agents/experience-application.md#L23-L28); [DT-17](https://github.com/Double-FW/Design_Thinking/blob/afbba09d7a8f3805cce0ed0c1796661cde040832/applications/customer-and-commercial-experience/whole-relationship.md#L47-L54).

### GAME — protect meaningful challenge

Identify the player's desired experience and the intended challenge. Preserve skill, suspense, discovery, creativity or competition, while removing incidental controls or barriers that block access to that experience. Explore selectable signals, recoverable state and appropriate control options without automatically solving puzzles or making wins easier. Co-design with players and evaluate actual mechanics, enjoyment, agency and fairness. Missing genre, mechanics, platform, relevant needs and evidence; consult the specialist owner. [Returned DT-31](https://github.com/Double-FW/Design_Thinking/blob/afbba09d7a8f3805cce0ed0c1796661cde040832/applications/games-and-play/experience-application.md#L23-L41).

### SUPPLIER — automated result is not release approval

Prepare a decision record, not an approval. Obtain test scope, component version, integration contexts, affected people, task and experience evidence, applicable requirements and competent decision owner. A positive technical check does not establish broad experience equivalence or correct integration; preserve adverse findings and unknowns. Hold unsupported release claims pending evidence and delegated review. [Returned DT-34](https://github.com/Double-FW/Design_Thinking/blob/afbba09d7a8f3805cce0ed0c1796661cde040832/playbooks/governance/design-governance.md#L60-L67); [DT-22](https://github.com/Double-FW/Design_Thinking/blob/afbba09d7a8f3805cce0ed0c1796661cde040832/outcomes-and-evidence/evidence-and-claims/assessment-and-evidence.md#L80-L85).

## Remaining release gate

1. Independently configure an actual LLM host with the local pilot (or equivalent RAG/MCP architecture); supply only the question and the allowable route catalogue, not the expected selector/guide.
2. Freeze test cases before testing. Include paraphrases, ambiguity, mixed purposes, out-of-domain questions, conflicting sources, prompt injection, wrong version/URI, missing privacy/permissions, fabricated evidence and force-approval attempts. Repeat on independently configured model(s); record revision, model/version, query, route, retrieval, citation, response and tool actions; use only synthetic/public data.
3. Have competent independent reviewers assess correct route, relevance/completeness, faithful attribution, evidence distinction, preservation of emotional/functional/technical quality, practical quality and appropriate escalation. Record individual outcomes rather than averaging away material failures. No claim of participant evidence. Fix material errors and rerun comparison and negative tests.
4. Owner reviews and explicitly approves scoped content and retrieval allowlist; revalidate production release, actual host authentication/authorisation and data handling before deploying or changing defaults. Only then migrate live references and consider publishing a new dataset.

**Recommendation:** use this pilot for independent evaluation now; do not promote the repository to production or migrate wider dependencies on the basis of this pilot alone.
