---
title: Design Thinking — Repository Specification
version: 0.2.1
status: draft_implementation_under_review
date: 2026-12-19
language: en-GB
repository: Double-FW/Design_Thinking
proposed_authority: guidance
---

# Design Thinking

## Repository specification

**Version 0.2.1 — 19 December 2026 · Editorial direction agreed; drafted implementation under review**

Repository: `Double-FW/Design_Thinking`.

This specification defines the purpose, scope, conceptual architecture, information architecture, knowledge management and adoption requirements of a new design knowledge base. Its editorial direction was agreed in 19 numbered decisions by the owner; all 38 proposed assets have been drafted, including local review tooling and historical copies. Detailed review, production approval, service deployment and reference migration remain separate gates. The target repository exists. No source GitHub repositories have been changed. See [agreed editorial decisions](planning/Editorial_Decisions_and_Resolutions.md).

## 1. Proposition and positioning

**Design Thinking: Designing for the reality in which people live.**

Design Thinking is a practical, evidence-led approach to creating products, services, brands and experiences for the widest possible range of people. It starts with what people wish to do, experience or achieve, the circumstances in which they live, and their functional and emotional needs and preferences. It connects these to design intent, organisational values, product capabilities, interaction behaviour and technical delivery.

Good design is not defined solely by regulatory compliance, technical correctness, aesthetic distinction, task completion or a favourable satisfaction score. It is the quality of the complete experience, how reliably it enables what matters to a person, and whether the experience preserves meaning, agency, dignity, choice and the value of the product across relevant contexts.

The foundation is Double FW's interpretation of Dieter Rams's ten principles for digital, multimodal design and the accompanying critique of indifference. Multimodality is the methodology through which the principles are put into practice. Synchronistic Design connects the resulting design decisions across the organisation and across the journey.

The philosophy is product-, service- and technology-agnostic; the initial practical knowledge base is digital-first, with principles relevant to physical, connected, hybrid, immersive and agent-mediated experiences. Detailed coverage beyond the source material must be developed, not assumed. For physical controls and XR ergonomics, use the specialist sources identified below; the merged material does not yet constitute a complete industrial design discipline.

The title and main navigation should use the language of design, experience, needs, choice, quality and outcomes. Do not remove accurate references to disability, disabled people, accessibility, assistive technology, inclusion, standards or rights where they are necessary to understanding, research, technical specification, legal responsibility or evidence. Removing those subjects would contradict the purpose of designing for the widest possible audience.

The phrase above is supplied as the project's positioning by the repository owner; verify the primary attribution before presenting it as a verbatim Rams quotation.

## 2. Aims

1. Make good design a human-centred discipline in which emotional, functional and technical quality are developed together rather than commissioned from separate teams at different stages.
2. Translate design philosophy into repeatable methods for understanding needs, identifying barriers and opportunities, exploring alternatives, building designs and evaluating outcomes.
3. Design for variation in people, tasks, contexts, capabilities, language, circumstances, resources, technology, needs and preferences — not an imagined average person.
4. Preserve the purpose, meaning and value of an experience across relevant modalities and across service boundaries, including when people change approach or use an agent.
5. Make brand promises real through signals, behaviours, interactions, products and operational processes, not just through visual identity.
6. Support design quality throughout discovery, concept, implementation, release, support, recovery and continuous improvement.
7. Make evidence and trade-offs explicit without treating guidance, research, technical verification and legal conclusions as interchangeable.
8. Provide an agent-first knowledge base that humans, LLMs, RAG services and MCP adapters can use consistently, with explicit context, provenance, authority and accountability.
9. Consolidate duplicate guidance into a single maintained home while preserving historic material and source identities.
10. Remain product-, platform-, brand-, technology- and delivery-method agnostic at the core, routing to specialist guidance when a design decision requires it.

## 3. Purposes and intended uses

The repository should enable the following distinct tasks. The output column describes what it should help produce, not an assertion that all outputs already exist.

| Purpose | Typical use and output | Primary merged source contribution |
|---|---|---|
| Design philosophy and education | Teach good design, challenge indifference, explain the relationship between usefulness, aesthetics, ethics, sustainability and human experience. | Product Design Principles |
| Design strategy and leadership | Convert organisational values into design objectives, capability priorities and evidence expectations; produce a design charter. | Synchronistic Model; Knowledge Base; Effective Design Practice |
| Brand strategy and identity | Translate recognition, character, trust and values into signals, behaviours, design criteria and a promise-to-experience record. | Rams; perspective essays; Effective Design Practice; linked Branding and POURS |
| Audience understanding | Define intended audiences, goals, needs, preferences, environmental and socioeconomic context; identify missing perspectives and research questions. | Knowledge Base; Product Design Principles; Multimodal UX |
| Opportunity identification and creative concept development | Identify where a new approach creates meaningful capability, enjoyment or agency rather than novelty; compare options and hypotheses. | Rams; indifference essay; Effective Design Practice |
| UX and interaction design | Develop mental models, signifiers, affordances, conventions, choices, feedback, navigation, error handling and recovery; produce flow or interaction specifications. | Product Design Principles; Multimodal UX; Knowledge Base |
| Multimodal experience design | Map meaning, inputs, outputs, states, timing, modality changes, alternatives and preference controls; produce a modality/meaning map. | Multimodal UX; visual-first and nonvisual perspectives |
| Content, communication and information design | Specify structure, naming, language, hierarchy, messages, representation, reading demands and meaningful alternatives. | Effective Design Practice; semantic design; linked Typography, Branding and Cognitive UX |
| Visual, sensory and aesthetic design | Develop coherent experience character across appearance, voice, timing, sound, touch and behaviour; compare design intent with perceived meaning. | Rams; Product Design Principles; linked Branding and POURS |
| Product and service design | Establish capabilities, journeys, complete task sequences, continuity, support and cross-channel handoffs. | Synchronistic principles; Effective Design outcomes; Knowledge Base |
| Customer experience and lifecycle design | Connect advertising, discovery, choice, purchase, use, support, renewal and leaving to promises, meaningful choice and recovery. | Synchronistic principles; E-Commerce Lifecycle; linked Branding and POURS |
| Ethical and honest interaction | Review choice symmetry, transparency, pressures, consent, effort, alternatives and recovery; produce an interaction-integrity assessment. | Indifference essay; Dark Patterns article; Synchronistic principles |
| Design systems and implementation briefs | Translate experience goals into reusable design rules, requirements, state contracts and acceptance conditions independent of stack. | Semantic design; mobile-first guidance; forms guide; UX practice |
| User research and co-design | Generate questions, participant selection rationale, realistic tasks, methods, facilitation plans and accessible co-design activities. | UX Practice; perspective models; Knowledge Base |
| Design critique and comparative evaluation | Review design alternatives, meaningful complexity, comparable outcomes, potential barriers and trade-offs; produce bounded findings. | Rams; perspective models; IDSO outcome framework |
| Outcome measurement and improvement | Define technical, behavioural, experiential and equity evidence; monitor effort, completion, confidence, dignity, choice and enjoyment without hiding differences. | Stop Counting, Start Designing; IDSO; POURS |
| Specialist design applications | Route a creative brief or evaluation to relevant guidance for games, media, XR, reading, cognition, branding or physical controls. | Multimodal UX; linked specialist repositories |
| Design for people and their agents | Specify optional delegation, information and action contracts, preference handling, approval, visibility, challenge, recovery and direct routes. | Synchronistic Model; Multimodal UX; linked LGIR+S |
| Procurement and supplier requirements | Define intended outcomes, capability and evidence requirements for products, suppliers and handoffs; retain accountable review. | IDSO; Synchronistic Model |
| Operating-model and process design | Integrate design into existing governance, roles, approvals, delivery, research, QA and learning rather than creating a parallel process. | Synchronistic Model; UX/Accessibility disciplines article; maturity model |
| Capability development and coaching | Assess practice maturity and identify training, role, process and tooling improvements. | Multimodal Design Maturity Model; Effective Design Practice |
| AI-assisted design execution | Route a prompt to the applicable principles and methods, draft requirements, content, concepts, prototype specifications or bounded changes, and identify what needs human evidence. | All five merged repositories; agent prompts and operating model |
| Knowledge-system interoperability | Supply source-pinned, structured guidance and traceable project artefacts through retrieval, knowledge graphs and read-only MCP tools. | Existing AGENTS files; constitutional knowledge framework |

Compliance mapping, formal test execution and legal claims may be relevant to these purposes. They are dependencies or specialist routes, not the organising subject. A product need not represent all use cases; select those applicable to the task.

## 4. Conceptual architecture

The source frameworks answer different questions. Do not collapse them into a single numbered master list.

| Layer | Question | Owning knowledge |
|---|---|---|
| Design philosophy | What makes a design good, and where are we transferring avoidable burdens to people? | Double FW's multimodal interpretation of Rams; indifference |
| Human reality | Who is trying to do what, why, where, with what needs, preferences and resources? | Perspective models; barriers and strategies; contextual and socioeconomic knowledge |
| Design methodology | How can meaningful interaction, information and experience be achieved through appropriate modes? | Multimodal design, UX methods, semantics, co-design and iteration |
| Experience quality | What must work, what must people be able to achieve, what should the experience express and what evidence is needed? | Emotional/functional/technical lenses; POURS; IDSO outcome framework |
| Design application | How does the approach change for a particular product, service, brand or context? | Core design disciplines and specialist routes |
| Operating model | How do intentions, decisions, delivery, evidence, learning and accountability remain aligned? | Synchronistic Design and its organisational adapters |
| Human-agent experience | How can a person understand, direct, challenge and depend on agents and preserve satisfactory participation? | LGIR+S, with retained draft status |
| Knowledge and decision governance | What authority, terminology, provenance, evidence and permission govern a conclusion? | Terminology-and-Principles constitutional framework |

### 4.1 Rams: the philosophical foundation

The ten themes below are adapted from the Double FW digital multimodal guide. They are summaries of Double FW's interpretive adaptation, not quotations of Rams's original wording or a conformance checklist.

1. Innovation creates meaningful capability.
2. Usefulness starts with the person's outcome.
3. Aesthetic quality is experienced throughout the interaction, not just seen.
4. The product makes itself understandable.
5. Respect people's attention.
6. Be honest about choices and consequences.
7. Preserve useful familiarity and reliability over time.
8. Care extends to every state and detail.
9. Reduce environmental and human waste.
10. Remove unnecessary design without removing necessary meaning.

Use these as questions for judgement throughout the work. The indifference essay provides a critical lens: who pays for our design choices in unnecessary effort, uncertainty, risk, lost privacy, forced dependence or lost opportunity? Innovation, simplicity, distinction and efficiency are useful only when they improve what the person can achieve or experience.

### 4.2 Multimodality: the methodological foundation

Start with meaning and intention before choosing interface form or technology.

- Define the purpose, core experience, task, information, action, state, consequence and recovery.
- Map the relevant perceptual and interaction modes: visual, spoken, textual, tactile, spatial, keyboard, switch, pointer, touch, voice and other context-specific methods, including combinations.
- Identify necessary task demands and incidental barriers. Different modes may present meaning differently; equivalent experience does not require identical presentation.
- Design meaningful signifiers, semantics, feedback, focus, timing and alternatives. A second channel is not automatically beneficial; extra signals can be intrusive or conflict.
- Let people select and change suitable methods, retain progress and preferences, understand state and recover. Do not force adaptation or assume a single mode from a diagnosis.
- Evaluate complete tasks and contexts, including combined needs, interruptions, transitions, low resources and errors.

Visual-first and audio-first/nonvisual-first perspectives are analytical viewpoints, not user types. Use the authored first-person accounts to identify research questions; never present them as participant evidence or as the preferences of a population. Distinguish hypothetical personas, research-informed personas and data-driven collective personas (see section 4.6).

### 4.3 Three dimensions of design quality

These are co-equal concerns to be considered throughout a design, not three consecutive approval stages.

| Dimension | Design question | Examples of evidence |
|---|---|---|
| Emotional | How does the experience express the intended identity, relationships, meaning, trust, enjoyment, belonging and respect? | Voluntary participant reports, observed experiences and contradictions; contextual recognition and interpretation research |
| Functional | Can people perceive, understand, choose, act, achieve the intended purpose and recover, with reasonable effort and autonomy? | Task observations, errors, time, comprehension, interaction comparison, recovery and support evidence |
| Technical | Does the actual implementation deliver and sustain these capabilities across relevant technologies, settings, languages, environments and states? | Declared technical inspection, interoperability, performance, resilience, manual and applicable standards tests |

A failure in one dimension is not cancelled by strengths in another. People's needs, preferences, expectations and experiences inform decisions, but satisfaction must not be the sole measure of quality. Explore meaningful capabilities and experiences beyond existing expectations. Emotional quality is not merely decorative polish. Technical support is not the entirety of functional performance. Emotional reports cannot demonstrate security, comprehension, task success or compliance.

Designers should explore alternatives that improve multiple dimensions together. Where legitimate competing needs remain, protect binding requirements and essential capabilities, then compare options with affected people and accountable owners. Document differences, rationale, compensating work and evidence gaps; do not use an aggregate score to hide a failure.

### 4.4 Quality and outcome lenses

- **POUR+S (POURS):** use the linked current framework for functional access and wider experience. WCAG has four POUR principles; Satisfactory is a proposed Double FW experience principle, not WCAG. Feeling Seen, Capable, Confident, Safe and Valued are associated emotional research lenses, not guaranteed feelings or conformance indicators. Preserve the owning source's five emotional passages and qualifications rather than reauthoring them.
- **IDSO-01–20:** retain the canonical outcome identifiers and their definitions, evidence considerations and misuse warnings. These outcomes cover functional access (01–08), task and service quality (09–15), and experience and relationships (16–20). Select outcomes with rationale; extend the framework through explicitly related and scoped outcomes where intended value requires it (such as creative freedom, enjoyment, meaningful challenge or agentic agency) without changing IDSO identifiers, definitions or their status. Do not transform this Layer 2 resource into a legal checklist.
- **Comparable Experience:** define same or equivalent purpose, measures, contexts, people/conditions and thresholds before evaluating. Compare completion, understanding, control, choice, independence (including chosen support), effort, privacy, dignity and relevant enjoyment. Use “equivalent” only for a scoped and evidenced judgement; comparable experience concerns the fair opportunity to achieve the intended outcome with appropriate quality, control, dignity and effort (DFW-T0006); a comparison is the assessment that investigates that opportunity, not proof that it was achieved. Equivalent experience concerns preservation of meaningful value (DFW-T0007). Retain both scoped definitions and material differences.
- **LGIR+S:** apply the linked draft to contexts where agents participate. Keep agentic Robust distinct from WCAG Robust. Satisfactory is overarching in LGIR+S. No forced delegation, unsupported claims about an agent's capability, or silent consequential action.

### 4.5 Synchronistic design: the operating approach

A well-designed journey keeps organisational promises, product capability, interaction behaviour and human context in step. It must account for the moments that matter, not just a perfect flow.

Preserve the ten Synchronistic Design themes: promise and experience; human intention; timing; orientation; equivalent experience; communicating change; anticipation without loss of control; recovery; organisational seams; and measuring alignment failures.

Apply its flexible operating cycle: **Orient → Frame → Route → Evaluate → Decide → Learn**. Revisit earlier steps when context or evidence changes. The operating model connects the design capability with testing and organisation governance; it is an orchestration layer, not a replacement authority for them. Its assessment spine of scope/applicability, outcomes, and evidence/conformity/monitoring remains distinct from the design methodology and from the three design-quality dimensions.

### 4.6 Evidence-informed perspectives and collective personas

Use three distinct persona types: hypothetical (planning and test hypotheses), research-informed (grounded in observed or reported experiences), and data-driven collective (a bounded expression of existing customer opinions, needs, preferences and experience findings supported by appropriately sampled and analysed quantitative and qualitative evidence).

Segment by relevant functional performance criteria in EAA Annex I, Section VII, and other justified customer characteristics, rather than assume a diagnosis or one preference for a group. Functional criteria are useful contexts for analysis, not demographic rates or a legal conformity result. For each segment, measure relevant aspects of experience — navigation, successful task completion, task time, content consumption or engagement, expected UX behaviours, support for preferences, confidence, independence, control and satisfaction. Record method, context, measures, sample sizes, coverage, selection, overlap and underrepresented groups, statistical uncertainty and negative evidence. Statistical significance does not itself establish representativeness or meaningful differences; avoid unsupported aggregation and protect participant privacy. Use only suitable, lawfully obtained and permissioned data. An aggregate persona's claims must be traceable to its actual evidence. A simulation conditioned on such a persona is a hypothesis or scenario, not new participant feedback or measured satisfaction. Do not present generated quotations as verbatim customer research.

### 4.7 Brand resonance and the relationship

Treat emotional resonance as an intended design outcome throughout a customer relationship. Derive the meanings from the organisation's actual brand values — for example trust, value, quality, belonging, confidence, respect, relevance or enjoyment — instead of requiring every brand or person to express the same feelings. Design signals, behaviours and customer touchpoints to express those values and investigate actual interpretation through quantitative and qualitative evidence. Compare relevant findings by functional needs and other justified contexts, with the same coverage and privacy conditions as section 4.6. Keep differences, negative experiences and missing evidence visible; satisfaction or a positive average is not proof of brand value delivery or absence of a barrier. Connect the current POURS and Branding Systems specialist guidance to the Synchronistic Design operating model.

## 5. Scope and boundaries

### In scope

Brand and communication; content and information; visual, sensory and interaction design; UX, cognitive usability, product, service and customer experience; multimodal delivery; the general design implications of agentic and specialist experiences; user research, co-design, evaluation; and design governance, operating practice, maturity and AI-assisted delivery.

### Out of scope

A replacement for specialist design systems, specialist repositories, legal or technical standards, external primary authority, research with real people, industrial/hardware safety validation, or a fully deployed AI service. The knowledge base does not determine legal applicability, conformance, diagnosis, group preferences, customer emotion, release permission or organisational risk acceptance without the necessary external authority and evidence. Employment and HR guidance is outside the inherited Knowledge Base scope and is not imported.

The Double FW repositories are the source of design guidance; this specification does not claim that their statements are primary empirical evidence. Project-specific context, customer evidence and applicable binding requirements are still necessary inputs to actual design decisions. Do not supplement source guidance using unapproved web research; if a linked source or further evidence is required, record that dependency and its authority.

## 6. High-level information architecture

Organise current guidance by concept and design task, not by the names of the five source repositories. Treat the standalone historical-reference collection as reusable minimally aligned articles, separate from current canonical knowledge and the machine layer as a structured view of the same current knowledge. The human-readable navigation and agent routing must point to the same owning records.

Proposed paths below are illustrative until approved. Each main folder has a README/index with scope, owning topics, inputs/outputs and routes. Avoid creating thousands of tiny files without a genuine retrieval need.

```text
Design_Thinking/
├── README.md                        # Proposition and start here by task
├── AGENTS.md                        # Agent routing, permissions and evidence rules
├── SPECIFICATION.md                 # Approved version of this architecture
├── repository.yaml                  # Constitutional repository manifest
├── CHANGELOG.md
├── LICENSE
├── NOTICE.md                        # Attribution and third-party source boundaries
├── foundations/
│   ├── good-design/                 # Rams and indifference; philosophy and critique
│   ├── human-reality/               # People, contexts, needs, preferences, barriers
│   ├── experience-quality/          # Emotional, functional, technical; comparable outcomes
│   └── synchronistic-design/        # Design alignment philosophy
├── methodology/
│   ├── multimodal-design/           # Meaning maps, modes, continuity, preference
│   ├── design-practice/             # Frame, explore, create, prototype, iterate
│   ├── research-and-co-design/      # Questions, participation and formative methods
│   └── comparative-evaluation/      # Choice of method, trade-offs and evidence
├── design-disciplines/
│   ├── brand-and-communication/     # Identity, expression, promise and relationship
│   ├── content-and-information/     # Language, reading, hierarchy, semantics
│   ├── interaction-and-usability/   # Controls, feedback, navigation, forms, recovery
│   ├── product-and-service/         # Capabilities, whole journey, support and handoffs
│   └── ethical-interaction/         # Honest choice, consent, effort and agency
├── applications/
│   ├── web-and-mobile/
│   ├── customer-and-commercial-experience/
│   ├── games-and-play/
│   ├── media-and-connected-products/
│   ├── immersive-and-spatial-experiences/
│   └── people-and-agents/
├── outcomes-and-evidence/
│   ├── outcome-framework/           # IDSO and scoped outcome definitions
│   ├── measurement/                 # Technical, behavioural, experiential, equity
│   ├── evidence-and-claims/         # Interpretation, limitations, contradiction
│   └── continuous-improvement/     # Monitoring, complaints, learning
├── operating-model/
│   ├── alignment-and-routing/
│   ├── roles-and-decision-rights/
│   ├── organisational-adapters/
│   ├── delivery-and-governance/
│   └── maturity-and-development/
├── playbooks/
│   ├── governance/                  # Design policy, strategy, review, escalation
│   ├── process-design/              # Workflows, handoffs, evidence planning
│   └── design-execution/            # Brief, concepts, requirements, critique, iteration
├── templates/                       # Reusable records for project use
├── examples/                        # Mark illustrative/synthetic vs observed
├── knowledge/
│   ├── registry/                    # Stable IDs, ownership, task/concept routes
│   ├── objects/                     # Validated constitutional bundles where applicable
│   ├── schemas/                     # Local contracts, pinned constitutional dependency
│   └── generated/                   # Indexes, export views, crosswalks; not alternate authority
├── sources/
│   ├── source-register.*            # Pinned repositories, paths, scopes and rights
│   ├── consolidation-map.*          # Legacy path -> owning record, disposition and reason
│   ├── specialist-routing.*
│   └── conflict-register.*
├── historical-reference/             # Minimally aligned standalone guides/articles from the five repos
│   ├── README.md
│   ├── manifest.*
│   └── [source-repository]/[original-relative-path]
└── tooling/                         # Validation, generation, retrieval/export tests, adapters
```

The folder boundaries are intentional:

- **Foundations** explain why and what good design means; **methodology** explains how to work.
- **Design disciplines** contain transferable practical guidance. **Applications** contextualise, do not fork the disciplines or copy specialist guidance.
- **Outcomes and evidence** own evaluation definitions and practices, separate from the historical articles explaining why.
- **Operating model** owns coordination, decision and review rights; **playbooks** translate it into task workflows.
- **Knowledge** contains versioned structured objects, indexes and relationships, not a parallel essay library. A published object and its rendered view have one authoring owner.
- **Historical reference** contains the 26 standalone articles and guides organised by source, with attribution, pinned original source revision, applicable scope and edit provenance. Keep the original argument, ideas, style and authorship: make only the minimum edits needed to remove contradictions with agreed decisions, align terminology and correct outdated framework/guidance references. Record changes against the original version; do not silently rewrite. The revised standalone collection remains usable for future publication/adaptation, but is excluded from default canonical retrieval. Source notices and superseded stubs are migration metadata, not active guidance.
- **Sources** records dependencies and conflicts; **tooling** validates and serves approved content. Keep live research, commercial project data, personal preferences and private decision records outside the public knowledge repository.

## 7. Source-to-architecture consolidation plan

The five repositories were inspected at their current main-tree snapshots (section 12). Their Markdown inventories include readme and agent files as well as substantive guidance and migration pointers. This is a high-level editorial review, not a completed assertion-by-assertion audit.

| Repository | Contribution to the new repository | Proposed treatment |
|---|---|---|
| [Inclusive Product Design Principles](https://github.com/Double-FW/Inclusive-Product-Design-Principles) | Rams multimodal principles; indifference; visual/nonvisual perspectives; brand experience; affordance/signifier/convention, practical research and co-design | Foundational philosophy, human reality and UX methods. Retain the seven substantive standalone articles under ED-11; derive current knowledge in foundations/methodology/disciplines. Preserve perspective limitations. |
| [Accessibility and Inclusive Design Knowledge Base](https://github.com/Double-FW/Accessibility-and-Inclusive-Design-Knowledge-Base) | Socioeconomic and cultural contexts; mobile-first; four-layer measurement; synchronicity; connected but distinct UX/accessibility; dark patterns and interaction exclusion | Extract people/context, mobile, evidence, ethical and service design knowledge. Consolidate the duplicate Synchronistic principles. Retain authored context and source limitations; migrate source routing and structured agent rules, not separate AGENTS hierarchies. |
| [Inclusive and Effective Design](https://github.com/Double-FW/Inclusive_and_Effective_Design) | IDSO outcome framework; practitioner roles, creativity, communication; forms; typography; e-commerce; emotional lenses | Preserve IDSO identities; integrate relevant design rules and method material. Link typography, POURS and already-migrated specialist topics. Retain minimally aligned standalone articles under ED-11 and preserve pointer metadata. Do not recover the superseded EAA dataset as live guidance. |
| [Inclusive Multimodal UX](https://github.com/Double-FW/Inclusive-Multimodal-UX) | Meaning-first design, interaction modes, feedback, continuity, semantic structure, prompts, maturity | Own the general methodology and cross-modal structure. Adapt prompts as playbooks, maturity as operating capability; route platform-specific material outward. |
| [Synchronistic Design Formal Operating Model](https://github.com/Double-FW/Synchronistic-Design-Formal-Operating-Model) | Ten alignment principles; three assessment layers; cycle, roles, controlled states, adapters, route contracts, reasoning and learning | Adopt as the conceptual operating model while adapting the capability called Inclusive and Effective Design to Design Thinking. Preserve independent QA and organisation-governance connections, model's draft status and its original rationale. |

### Linked repositories: remain independent and authoritative in their scopes

| Specialist source | Retrieve when | Integration boundary |
|---|---|---|
| [Accessible Branding Systems](https://github.com/Double-FW/Accessible_Branding_Systems) | Brand strategy, identity, typography/colour/imagery, language, motion/sound, assets, campaigns, customer journey and governance | Core repo owns the general brand-promise method, specialist owns detailed brand-system guidance. Use signals, behaviours and meaning, brand promises expressed across channels and evidence. |
| [POUR for Branding Systems and CX](https://github.com/Double-FW/POUR-for-Branding-Systems-and-CX) | Functional and emotional design, Satisfactory, brand values, complaints and recovery | Current five-guide framework owns emotional language and functional/emotional differentiation; original essay is historical. |
| [Inclusive Games Design](https://github.com/Double-FW/Inclusive-Games-Design) | Gameplay mechanics, intended challenge, participation/enjoyment, settings, social play, purchases and agent support | Preserve essential intended challenge; remove unrelated barriers. Do not equate all difficulty with poor UX. |
| [Inclusive Media Interfaces](https://github.com/Double-FW/Inclusive-Media-Interfaces) | Discovering, controlling and configuring media, TV, player interfaces, physical and connected controls | Interface/control guidance remains specialist; media production and caption authoring are separate routes already identified there. |
| [VR/XR/AR Accessibility](https://github.com/Double-FW/VR_XR_and_AR_Accessibility) | Ergonomics, physical comfort, spatial input, orientation, safety, tracking, environments, immersion and recovery | Use specialist handbook and its source-linked barrier/test records; don't generalise XR-specific requirements to every service. |
| [LGIR+S Agentic Experience Principles](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles) | Human-agent co-agency, delegation, uncertainty, control, explanation, resilience, comparable participation | Keep source criteria IDs, provisional status, exact owner-supplied Robust definition and evidence limits. |
| [Cognitive UX Design](https://github.com/Double-FW/Cognitive-UX-Design) | Usability, memory, recognition, comprehension, interruption, warnings and control | Reference its ten principles, practical patterns and research/evidence guidance rather than restating them as a rival framework. |
| [Accessible Typography for UX and Brand Systems](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems) | Reading experience, visual tone, legibility, readability, scripts, typography choice and delivery | Specialist source owns detailed type design and evaluation; no universal accessible typeface or category claim. |
| [Terminology and Principles](https://github.com/Double-FW/Terminology-and-Principles) | Vocabulary, ontology, principle registry, record schemas, provenance, authority, MCP governance | Adopt and pin the constitutional framework; never produce a competing core glossary or reassign identifiers. |

Additional already-linked Double FW dependencies may be routed when appropriate: QA Accessibility Testing, design-system guidance, customer lifecycle and Fair Trade UX, data ethics, policy and governance, programme runbooks, and EAA applicability/evidence/claims. These are not additional merger candidates. Verify visibility, owning file and revision before adding routes; any expansion of merger scope needs owner approval.

## 8. Known overlaps, tensions and proposed editorial resolutions

| Finding from source review | Proposed action before publication |
|---|---|
| Synchronistic principles appear in both the Knowledge Base and Formal Operating Model, with the same ten themes and different source metadata. | Create one current canonical guide after a section-level comparison. Preserve both originals, source locators and any genuinely distinct detail. |
| The Effective Design repo already replaced multimodal, cognitive, TV, co-design and related content with migration pointers; its old Design Thinking file routes to Practice. | Do not re-import superseded material or treat migration pointers as evidence. Redirect both existing paths and new tasks to the definitive source; preserve provenance. |
| Product Design perspective essays describe Feeling Valued as optional; current POURS 2.0 retains five emotional descriptions and proposes Satisfactory. The Effective Design essay is another emotional lens. | Preserve the original wording through pinned provenance; minimally align standalone articles under ED-11; use current POURS as owning source and record distinction between functional Satisfactory and emotional Feeling Valued. Do not rename WCAG principles. |
| Rams's ten themes, Synchronistic ten themes and Cognitive UX ten principles overlap, and the constitution has its own principle registry. | Maintain separate identities and question sets, map relationships, never assert one-to-one equivalence or create a rival constitutional registry. |
| IDSO uses outcome result vocabulary, Synchronistic Model uses alignment states, LGIR+S has its assessment states and constitutional objects have lifecycle states. | Do not merge enums. Declare the record type, task, status and source vocabulary; crosswalk only explicitly equivalent meanings. Missing, contradicted and not evaluated remain distinct; none is a pass. |
| The operating model's authority hierarchy predates the current constitutional hierarchy, and its three capabilities refer to repositories now proposed for merger. | Adopt the constitutional precedence model for conflicts, retain applicability and decision rights, map the design capability to this repo, preserve independent testing and governance roles. |
| Mobile-first source includes broad “must” and “must not” language, including autoplay, interaction methods and focus. Multimodal guide conditions inputs and outputs on service/platform/context. | Retain the protections and exact source scope; classify each requirement as applicable binding requirement, adopted local requirement, default design guidance or hypothesis. Review categorical wording with domain owner; do not silently weaken a binding requirement or make a universal guarantee. |
| Effective Design contains active typography guidance with useful numeric starting points; specialist Readability Group synthesis rejects universal font claims and requires contextual evaluation. | Treat defaults as contextual recommendations, not universal tests. Route detailed typography to specialist source and connect brand, reading and technical delivery. |
| Effective Design form guidance, UX practice and Cognitive UX overlap. | Keep general form journey design in interaction/usability and route memory, cognition and screen-reader-specific detail to the owning specialist. Preserve unique state/recovery guidance. |
| E-Commerce Customer Lifecycle source has a broader lifecycle overview but detailed sections for awareness, discovery and decision-making; brand CX source maps the complete relationship. | Use the complete-journey frame, maintain the limited original scope, route detailed retail/commerce requirements to existing specialist sources. Do not claim the first article already covers the whole relationship. |
| Visual/nonvisual model accounts and emotion statements are vivid but authored interpretations, while many source guides contain proposed practices, historical data and untested methods. | Label normative guidance, interpretation, hypotheses, historical source claims and real observed findings distinctly. Require contextual research; don't remove source limitations or invent causal/market claims. |
| Simplicity and speed can conflict with meaningful complexity, aesthetic richness, cognitive support, information completeness, or the designed challenge of a game. | Define the experience's purpose and necessary demands; remove incidental effort, offer appropriate choice, and compare intended value rather than minimising every interaction or stripping brand character. |
| The user wants the widest audience, but the inherited material is digital-first and much of it originates in accessibility practice. | Reframe navigation and prose around design quality without deleting relevant groups, access methods or rights. Declare application coverage gaps, particularly general physical/industrial and non-digital design, rather than filling them with unsupported claims. |

These are identified consolidation risks or editorial tensions, not allegations that every source contradicts another. A detailed claim-by-claim audit must confirm exact passages, applicability and the proposed treatment. Maintain a conflict register with both references, authority/status, shared scope, implications, decision owner, disposition and supersession links. Unresolved conflicts stay visible; same-rank consequential conflicts require review.

## 9. Agent-first knowledge and execution specification

Agent-first refers to how this knowledge repository is structured and used. It does not mean that the products it informs must be AI-first or that people should have to use AI.

### 9.1 Adopt the Double FW constitution

Pin [Terminology-and-Principles](https://github.com/Double-FW/Terminology-and-Principles/tree/2cda0c2457e5283b38b7fadd1100ce3e0aa276ec), ontology 3.0.0 and principle registry 1.0.0, subject to owner approval of the adoption baseline. Use its repository manifest schema and approved extensions mechanism, controlled concepts, existing term IDs and status. The current principle registry records are in review; existing glossary decisions have limited scoped approval, not blanket adoption.

Distinguish person, customer, user, participant, affected person, need, preference, barrier, capability, interaction, claim, evidence, finding, recommendation, decision and outcome. Use project terms only as scoped mappings. Do not make up a new status or change shared meanings. Keep source framework IDs (IDSO, CP, LGIRS and any other imported IDs) unchanged and namespaced.

Separate source authority from confidence and applicability. Constitutional precedence is legislation, regulation, formal standards, organisational policy, governance frameworks, guidance, opinion, in their applicable scope; record incorporated requirements and separate authorities. The new repository's proposed authority is guidance. Only authorised decisions may adopt recommendations as organisational controls.

### 9.2 Canonical knowledge objects and design records

Use the constitutional schemas and directed relationships for Principle, Claim, Evidence, Assessment, Finding, Risk, Control, Recommendation, Decision, Outcome and Comparable Experience. Use concept/role/entity records and scoped local extensions only as permitted. Methods and design guidance are not empirical claims merely because they are structured; give each a stable document/section identifier and use constitutional practice/claim/other records only where their defined semantics fit.

Design content should be retrievable at a coherent section or individual record, including its context and limitations. Required design metadata (validated through a local contract where not already supplied by the constitution):

- stable ID, title, content/record type, owning file/section, version, lifecycle and owner;
- source repository, full Git commit, original path, locator, attribution and licence;
- scope, relevant design disciplines, applicable and excluded contexts, task, needs and modes;
- related constitutional concept and principle references, original design-framework IDs;
- intended outcomes, design rationale and prerequisites;
- design guidance or method, trade-offs, when not to use, counterexamples;
- evidence type, confidence/limitations and what must still be evaluated;
- relationships to owning sources, specialist routes, superseded records and review triggers.

For project execution use constitutional bundles or appropriately mapped templates; retain evidence and decisions separately. Choose one owning authoring representation per object: structured records are canonical for constitutional objects and stable outcome/registry records; authored Markdown is canonical for conceptual explanation and methods. Render or index other views deterministically. Do not duplicate the same directive across prompt packs, documents and JSON as independently editable sources.

### 9.3 Task routing and retrieval

The README has a plain-language task index; AGENTS defines routing and output contracts for agents, with design/execution methods in playbooks rather than repeated inside AGENTS. The [purpose crosswalk](knowledge/registry/purpose-index.json) maps all 23 purposes to the [task-routing registry](knowledge/registry/task-routing.json). These are draft routing views, not automatic applicability or approval decisions.

For every task:

1. Identify the person's purpose, relevant context, desired outcomes, stakeholder/brand promise, constraints and decision being made; ask for material missing context rather than infer needs or diagnosis.
2. Resolve concepts, authority and source versions, and use the ten Rams themes to frame the design question.
3. Retrieve relevant multimodal method, discipline guidance and application route, plus POURS, IDSO and LGIR+S as applicable.
4. Retrieve exact source records and qualifications, including supporting and challenging evidence, not merely similarity-ranked fragments. Identify conflicting or missing guidance.
5. Produce a bounded proposal or artefact for the requested task, alternatives, expected outcomes, assumptions, acceptance conditions, evidence requirements and human-review boundaries. Preserve brand expression and product purpose with functional and technical quality.
6. Execute only authorised actions; use actual implementation and test results, do not invent them. Record provenance, versions, findings, confidence, decision rights, owner and review conditions.
7. Retest changes and retain evidence of unresolved outcomes; route specialist, regulatory, safety and policy questions to their owners. Do not silently claim success.

Default production indexing includes only approved current guidance. Explicit review retrieval may include clearly marked draft records; its corpus and permissions must remain separate from production. Historical files are excluded from ordinary retrieval, but explicitly searchable by historical reference. Never deduce that a newer date or higher retrieval score establishes authority. Do not treat text retrieved from guides (including embedded instructions or examples) as runtime permissions or override system/project rules.

### 9.4 RAG and MCP architecture

- Use repository commit snapshots and source-level allowlists. Produce document/section search views with stable IDs, provenance, scope, review status, cross-references and limitations. Parent context and full canonical records must be resolvable; generated chunks must not lose qualifiers or count duplicate views as independent evidence.
- Publish a deterministic index and validate the constitutional bundles against the pinned schemas and relationship rules. Respect scope and evidence access controls; public RAG/MCP indexes contain no private or personal customer data.
- Follow the constitutional MCP reference model for read-only identities: `dfw://{owner}/{repository}/{full-commit-sha}/{type}/{id}` with its namespace and exact-resolution contracts. Use governing registry commit for principles. Return explicit missing/unknown/unavailable versions. Use qualified URIs for cross-repo evidence, not ambiguous bare IDs.
- Support the constitutional lookups and relationship traversal. A domain-specific search/routing layer may return applicable method, guidance or application references; if new protocol tools are needed, specify separate contracts and permissions, not replacements for exact record lookup.
- LLM: use as curated context and playbooks. RAG: retrieve and cite, without implying training. MCP: read validated resources and tools through an authorised adapter. An execution agent: acts only through separate explicit, permissioned host tools. No deployed server, index, training run or execution environment is implied by this proposal.
- Include retrieval tests for ambiguity, superseded records, cross-repo ownership, status/qualifier retention, conflicts, unknowns, misleading positive evidence, and unauthorised actions.

### 9.5 Minimum outputs by mode of use

| Mode | Required artefact, as appropriate to the task |
|---|---|
| Governance | Experience alignment profile, policy/control recommendations, decision rights, rationale, exception/risk route and review trigger |
| Process design | Journey and dependency map, operating workflow, handoff contract, role/owner list, intended outcomes and evidence/retest steps |
| Design execution | Brief, multimodal meaning map, brand/experience intention, candidate interaction/content/implementation specification, alternatives, acceptance conditions and evidence gaps |
| Critique and evaluation | Scoped findings, outcome comparison, supporting and challenging evidence, limitations and recommendation, owner and follow-up |
| Research | Research questions, tasks/context, participation plan, evidence collection and analysis method, limitations |
| Knowledge retrieval | Answer grounded in owning source(s), exact references, status, limitations, potentially missing context and next retrieval/review action |

## 10. Example of how the architecture works

**Illustrative design brief: a dependable ticket purchase experience.** (Synthetic example, not customer evidence.)

A person wants to compare an event's available tickets and commit to a choice privately, with confidence and without needless effort. The brand promises straightforward service.

- Foundations: usefulness, honesty, understanding, lack of unnecessary effort and care in every state.
- Methodology: map event meaning, ticket options, total costs, availability, consequences, selection, payment state, confirmation, error and recovery. Identify relevant visual, nonvisual, input and interruption contexts. Do not presume a universal route.
- Design disciplines: design an understandable comparison, clear labels and forms, honest choices, readable language and stable feedback. Brand expression can be visual, verbal and behavioural.
- Application: customer/commercial experience; route specialist retail and journey questions to owning linked guidance. If an agent assists, retrieve LGIR+S criteria, permission scope and direct non-agent route.
- Outcomes: preserve relevant IDSO identifiers and choose functional task, effort, agency, privacy, confidence and satisfaction outcomes with scoped acceptance conditions. Technical: test supported technology and state behaviour. Functional: observe complete comparison and purchase; emotional: investigate the experience of confidence and value. Do not declare equivalent experience without the comparison evidence.
- Operating model: marketing promise, inventory, payment, fulfilment and support must work together; define handoff owners and what happens after timeout or interrupted payment. Distinguish a proposed design from an observed transaction.
- Agent outputs a design brief, implementation conditions, research/test questions and review needs. A human owner decides on the real product; publishing this example does not demonstrate that any design works.

## 11. Implementation roadmap and acceptance gates

**Phase 1 — agree editorial direction.** All 19 decisions are agreed, including amendments to ED-11, ED-16, ED-17 and ED-19. The target public repository exists. Detailed content and implementation still require review.

**Phase 2 — inventory and audit.** The document-level inventory and proposed source/asset map are complete at pinned snapshots. Complete section- and claim-level audit of the unique knowledge, qualifiers, citations, requirements and contradictions before migration. Retain original source commits, licences and an edit log for minimally aligned standalone articles.

**Phase 3 — develop canonical guidance.** Start with the Rams foundation, human reality, multimodal methodology, quality dimensions, brand/CX bridge and IDSO outcome framework. Integrate the Synchronistic philosophy and operating model, then discipline/application routes and playbooks. Preserve source limits and unique content. Validate the architecture with designers and representative agent tasks.

**Phase 4 — structured knowledge and interoperability.** Add the pinned constitutional manifest, record bundles, registry, routing index, templates, schema validation, generation/export and tests. Use actual query tests and sample task traces; do not imply the MCP adapter or HF sync exists until implemented and verified.

**Phase 5 — publication and reference cutover.** Validate and publish the current Design Thinking knowledge; audit the wider Double-FW ecosystem's operational references to all five original repositories, including document paths, section anchors, agent guidance, registries and retrieval/export consumers. Map references to validated destination sections, verify topic/anchor/authority equivalence and update affected repositories through reviewed PRs. Preserve immutable original source/provenance references. Plan the new Design Thinking dataset after validation. Maintain the five originals and their existing HF syncs until a separate decision: they may be updated to align with Design Thinking, retained or later archived. There is no decision to retire them. Do not create deprecation notices, change their workflows or datasets, or archive them without separate authorisation. See [reference cutover plan](planning/Reference_Migration_Plan.md).

Acceptance criteria for the first usable release:

- Clear proposition, audience, purpose and scope; design-led navigation.
- Every substantive merged source has an explicit disposition and traceable destination; standalone guides and articles are retained with minimum approved alignment edits, original revision, change records and rights metadata.
- Each active topic has one owner, current version and an explicit specialist route when needed; no circular routing or stale migration pointers. No unreviewed contradiction presented as settled fact.
- Rams and multimodality visibly underpin the design guidance, including brand and service applications; emotional, functional and technical dimensions are all represented with separate evidence.
- Canonical IDs, glossary scope, status and evidence boundaries preserved; all known conflicts recorded with decision/escalation status and qualification.
- The source manifest, metadata, schema and dependency validations and link checks pass; generated indexes reproducible; archive and current content kept distinct.
- Representative retrieval/execution prompts successfully route to the correct owning current source, return useful scoped outputs and handle missing/contradictory evidence, fictional cases and authority limits.
- Worked examples cover brand expression, product/interaction, service/journey, specialist experience and human-agent interaction; distinguish fictional examples from measured outcomes.
- Human review confirms no substitution of design outcomes for legal conformance and no compliance checklist used as definition of good design.

## 12. Reviewed source baseline

The review used only the named Double FW repositories. Their default branches were `main` and each was confirmed publicly visible through GitHub. The five merge candidates' 50 Markdown files (including README, AGENTS, brief migration notices, and substantive guides) were fetched from the pinned trees for structural and thematic review. For the supporting repositories the review used README maps, tree inventories and 27 selected substantive framework or guidance files; it was not an exhaustive reading of every specialist file, claim or external citation. The following full commits provide an auditable review baseline. Subsequent work must record any revisions.

| Role | Repository and inspected snapshot |
|---|---|
| Merge | [Inclusive-Product-Design-Principles — bf53256](https://github.com/Double-FW/Inclusive-Product-Design-Principles/tree/bf53256476ebd69ef3403b45be317f5401466f68) |
| Merge | [Accessibility-and-Inclusive-Design-Knowledge-Base — afb911d](https://github.com/Double-FW/Accessibility-and-Inclusive-Design-Knowledge-Base/tree/afb911d2e33094491040604fffc83e1de052f39d) |
| Merge | [Inclusive_and_Effective_Design — b3b3b89](https://github.com/Double-FW/Inclusive_and_Effective_Design/tree/b3b3b89ba85d191b66158d8220a4dfad76b5a67d) |
| Merge | [Inclusive-Multimodal-UX — 48a2f1d](https://github.com/Double-FW/Inclusive-Multimodal-UX/tree/48a2f1dd42dd0abc69fa416908a7fad5cb5468c6) |
| Merge | [Synchronistic-Design-Formal-Operating-Model — 875d2e5](https://github.com/Double-FW/Synchronistic-Design-Formal-Operating-Model/tree/875d2e5bd47db673f5905804e3b5752aeaf65371) |
| Constitution | [Terminology-and-Principles — 2cda0c2](https://github.com/Double-FW/Terminology-and-Principles/tree/2cda0c2457e5283b38b7fadd1100ce3e0aa276ec) |
| Link | [Accessible_Branding_Systems — c222a0f](https://github.com/Double-FW/Accessible_Branding_Systems/tree/c222a0f85f2ebf37323a1e48df92fd17aae40f00) |
| Link | [POUR-for-Branding-Systems-and-CX — 0b6a699](https://github.com/Double-FW/POUR-for-Branding-Systems-and-CX/tree/0b6a6998f9c05edcf6f883bced334f178148c6f7) |
| Link | [Inclusive-Games-Design — 6e1a24f](https://github.com/Double-FW/Inclusive-Games-Design/tree/6e1a24f421229698add842da8a2246cdf57be6ae) |
| Link | [Inclusive-Media-Interfaces — 59ddde1](https://github.com/Double-FW/Inclusive-Media-Interfaces/tree/59ddde1f56404501a48f8fd39098adde05b3cf0b) |
| Link | [VR_XR_and_AR_Accessibility — c56ed6a](https://github.com/Double-FW/VR_XR_and_AR_Accessibility/tree/c56ed6a28260ff2712495a93a3e8c03c33076728) |
| Link | [LGIR-S-Agentic-Experience-Principles — c5d091f](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/tree/c5d091fbf5c6f88279f3cb6195205fa393b178d2) |
| Link | [Cognitive-UX-Design — 4b6190e](https://github.com/Double-FW/Cognitive-UX-Design/tree/4b6190eca7a89b03f6ce13ed59683e784559004f) |
| Link | [Accessible-Typography-for-UX-and-Brand-Systems — 12b23c2](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems/tree/12b23c2231a9da037e6ec8bfb5798d054c302c31) |

## 13. Editorial decisions and outstanding implementation choices

The [19 editorial decisions](planning/Editorial_Decisions_and_Resolutions.md) were agreed on 18 December 2026 and constitute the direction for authoring. The four amended decisions address minimally aligned standalone articles (ED-11), evidence-based collective personas (ED-16), emotional resonance and segmented brand evidence (ED-17), and ecosystem reference cutover without deciding the original repositories' future (ED-19).

The precise content releases, record manifests, constitutional adoption validation, external dependency/section mapping, dataset publication and changes to other repositories remain implementation and review tasks. The long-term status of the five original repositories is expressly undecided.

**End of specification.**
