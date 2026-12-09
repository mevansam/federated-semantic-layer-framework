# Specifications

## Overview and reading guide for the semantic layer governance specifications

This folder holds the specifications of a domain-neutral framework for an enterprise ontology-based semantic governance repository. With the framework, an enterprise in any industry builds a federated enterprise ontology, and the automation that validates and governs it under a federated ownership model. The documents follow ASD-STE100 Simplified Technical English.

**Status:** Version 4.2. The documents are drafts for review. Nothing is built. Version 4.2 corrects the findings of the peer review of version 4.1 and adds the missing file formats (see the [decision register](./decisions.md), Section 6). Version 4.1 adds the agent skills and agents of the template ([agent skills and agents design specification](./agent-skills-design-spec.md)). Version 4.0 makes the framework domain-neutral, splits the work into two tracks, defines the common tooling layer, and moves the financial-services content of version 3.2 into a domain pack. No prior content is lost: the [decision register](./decisions.md), Section 5, maps each moved item to its new place.

## 1. What the distribution contains

```mermaid
flowchart LR
  subgraph DIST["Distribution: federated-semantic-layer-framework"]
    SPEC["Framework specifications<br/>domain-neutral"]
    DEC["Decision register<br/>framework decisions and<br/>enterprise decision catalog"]
    BB["bootstrap-build template<br/>tools, CLIs, workflows,<br/>reference adapters,<br/>agent skills and agents (Track A)"]
    PACK["Domain packs<br/>Phase 0 builds, e.g.<br/>financial services"]
  end
  BB -->|onto-gov init --pack| ENT["Enterprise repository"]
  PACK --> ENT
  ENT --> P0["Phase 0"] --> P1["Phase 1 and later<br/>enterprise plans (Track B)"]
```

- **Framework specifications.** What the model is, how it is governed and tested, and where files live. They are domain-neutral.
- **Decision register.** The framework decisions with their outcomes, and the decisions that an enterprise makes before each phase.
- **Bootstrap build plan (Track A).** The one-time build of the bootstrap-build template: the standalone validation tools and CLIs, the workflows with file-based reference adapters, the pipeline command `scripts/ci-run` with optional CI wrappers, the agent skills and agents, the standards vocabularies, the draft neutral core, and the reference fixture.
- **Adopter phase guide (Track B).** How one enterprise uses the template, phase by phase, with a generic Phase 0 and a phase plan template.
- **Domain packs.** The industry decisions and content for Phase 0. The distribution ships the financial-services pack.

Phase 1 and later builds are specific to each enterprise. They are not in the distribution.

**License.** Copyright Mevan Samaratunga. The whole distribution (specifications, template, and domain packs) is licensed under the Apache License, Version 2.0 (Q32). The license does not apply to the content that an enterprise makes with the template: the enterprise owns its ontologies, rules, bindings, and decisions. Third-party components and external ontologies keep their own licenses. The distribution does not contain external ontology files: `onto-gov init` gets the pinned releases. Contributions are accepted under the Developer Certificate of Origin (`CONTRIBUTING.md`).

## 2. Document index

| Document | Question it answers | Size |
|---|---|---|
| [glossary.md](./glossary.md) | What does a term, acronym, or identifier mean? | Reference |
| [decisions.md](./decisions.md) | Which framework decisions are in force? Which decisions must an enterprise make before each phase and stage? | Large |
| [ontology-design-spec.md](./ontology-design-spec.md) | What is in the ontology, and how is it structured? | Large |
| [governance-tooling-design-spec.md](./governance-tooling-design-spec.md) | How do teams govern, check, build, load, and release the ontology? Which tools, CLIs, workflows, and adapters do this? | Large |
| [test-design-spec.md](./test-design-spec.md) | How does each module test its meaning, rules, and bindings? | Medium |
| [repository-design-spec.md](./repository-design-spec.md) | What is the layout of the distribution and of an enterprise repository? Who owns each folder? | Short |
| [agent-skills-design-spec.md](./agent-skills-design-spec.md) | Which agent skills and agents does the template give? How do they work in Claude Code, Grok Build, and GitHub Copilot, and headless in CI? | Medium |
| [bootstrap-build-plan.md](./bootstrap-build-plan.md) | How is the bootstrap-build template built (Track A)? | Medium |
| [adopter-phase-guide.md](./adopter-phase-guide.md) | How does an enterprise build its repository, phase by phase (Track B)? | Medium |
| [domains/financial-services/fs-domain-spec.md](./domains/financial-services/fs-domain-spec.md) | Which foundation, industry ontologies, core extension, domains, baseline rules, and fixture does the financial-services pack give? | Large |
| [domains/financial-services/phase-0-build.md](./domains/financial-services/phase-0-build.md) | What is Phase 0 for an enterprise that uses the financial-services pack? | Short |
| [domains/financial-services/decisions.yaml](./domains/financial-services/decisions.yaml) | Which decisions does the financial-services pack make (machine-readable)? | Short |
| [open-items-readout.md](./open-items-readout.md) | Which corrections, build scope, and companion-document changes are deferred? | Short |

### 2.1 Content of each document

**Ontology Design Specification**

- Parts A and B: purpose, layered architecture, namespaces, and dependency rules.
- Part C: the standards layer: the neutral enterprise core, the foundation and industry ontologies (three layers, selection criteria, modes of use), and the vocabularies RTV, CRV, and TLV.
- Part D: the taxonomy hub.
- Part E: templates for canonical domain, sub-domain, and rule catalog modules.
- Part F: the domain-neutral reference fixture.
- Part G: what the enterprise release gives to agents.
- Appendix F: a short retail sample that shows portability.

**Governance and Tooling Design Specification**

- Parts A to C: principles, roles, decision rights, lifecycle, versioning, and the release process.
- Part D: the publication pipeline, the validation checks (V-nn), and conflict detection.
- Part E: governance workflows, Ontology Decision Records (ODR), and impact analysis.
- Part F: platform components, repositories, the governance metadata model, and integrations.
- Part G: build order and work packages (WP-Gn), with their Track A and Track B parts.
- Part H: metrics, roadmap, risks, and the common tooling layer (Section 25): standalone tools and CLIs, workflows, adapters, and the phase gate.
- Appendices F and G: graph build and load; the decision file schema.

**Agent Skills and Agents Design Specification**

- Ground rules: the CLIs and the pipelines are the gate; skills and agents propose, people decide.
- Neutral sources of skills and agents, generated for Claude Code, Grok Build, and GitHub Copilot; ownership of skills.
- The contract of each Tier 1 and Tier 2 skill, and the agents that use them.
- Ontology candidates from source code (SQL, OpenAPI, GraphQL, Protocol Buffers, dbt, Java, Python, JavaScript, and TypeScript).
- Headless runs from the `agents` pipeline (any scheduler; optional wrappers for GitHub Actions and Jenkins), and acceptance cases.

**Financial-services domain pack**

- The decisions that the pack makes: OMG Commons as the foundation ontology and FIBO as the industry reference ontology.
- The core extension, the candidate domains, the baseline rule types, the lineage requirement, and the runtime design notes.
- The worked example (household wealth planning), which is the fixture of its Phase 0 build.

## 3. How to read the documents

### 3.1 Recommended order

1. Read this README.
2. Skim the [glossary](./glossary.md). Return to it when you find an unknown term.
3. Read the [Repository Design Specification](./repository-design-spec.md). It is short and gives you a map of the distribution and of an enterprise repository.
4. Read the [Ontology Design Specification](./ontology-design-spec.md), Parts A, B, and D first.
5. Read the [Governance and Tooling Design Specification](./governance-tooling-design-spec.md), Parts A to C first.
6. Read the [Test Design Specification](./test-design-spec.md), Parts A to C.
7. Read the [bootstrap build plan](./bootstrap-build-plan.md) (Track A) and the [adopter phase guide](./adopter-phase-guide.md) (Track B).
8. Read the [decision register](./decisions.md) before you approve or build.
9. If a domain pack exists for your industry, read the pack and its Phase 0 build.

### 3.2 Reading paths by role

| Role | Read first | Then read |
|---|---|---|
| Framework owner | This README, decision register (Section 2), bootstrap build plan | Open items read-out |
| Enterprise adopter | Adopter phase guide, decision register (Section 4), the domain pack | Repository spec, governance spec Section 25 |
| Ontology designer | Ontology spec, Parts B to E | Test spec, Part C. Governance spec, Sections 7 and 12 |
| Domain or product-domain owner | Repository spec, ontology spec Sections 15 and 16 | Test spec, Sections 8 and 9. Governance spec, Sections 5 and 14 |
| Taxonomy owner | Ontology spec, Section 14 | Governance spec, Appendix F |
| Tool and platform developer | Bootstrap build plan, governance spec Section 25 and Parts D and G | Test spec, Part F. Repository spec |
| Agent or retrieval developer | Ontology spec, Part G | Governance spec, Appendix F (query patterns) |
| Test author | Test spec, Parts B and C and Appendix B | Ontology spec, Part F (reference fixture) |

### 3.3 How the documents connect

```mermaid
flowchart TD
  G["Glossary"] -.-> O
  G -.-> V
  G -.-> R
  G -.-> T
  O["Ontology spec<br/>what the model is"] --> V["Governance and tooling spec<br/>how it is governed and built"]
  O --> R["Repository spec<br/>where files live"]
  V --> R
  O --> T["Test spec<br/>how it is tested"]
  V --> T
  R --> B["Bootstrap build plan<br/>Track A"]
  V --> B
  T --> B
  DR["Decision register"] --> B
  DR --> AG["Adopter phase guide<br/>Track B"]
  B --> AG
  P["Domain packs<br/>Phase 0 builds"] --> AG
```

The ontology spec is the source for the model. The other documents depend on it. If two documents differ, the ontology spec is correct for model content. The governance spec is correct for process, checks, and work packages.

## 4. Navigation conventions

| Convention | Meaning |
|---|---|
| Parts (A, B, C ...) | Groups of numbered sections. Each Part has one theme. |
| Section numbers | Numbered sections are stable. Other documents cite them, for example "Section 12.2". |
| `D-nn`, `D-Tn` | A design decision. Numbers are unique across the set. The decision register holds the status. |
| `Qnn`, `Q-Onn`, `Q-Tn` | A question for an owner. The decision register holds the question and the answer. |
| `PH-nn` | A placeholder. Its value is not decided. Do not assume a value. The decision register lists them. |
| `{name}` in an IRI or path | A pattern variable, for example `{base}` or `{subdomain}`. The pattern defines it. |
| `{{...}}` in a template or example | A value to fill in. Check V-30 blocks a candidate module that still contains `{{`. |
| `P-nn` | A parameter. Its value is set by the named owner. The decision register lists them. |
| `REQ-xx-n` | A requirement. The word SHALL marks a mandatory requirement. |
| `V-nn` | A validation check run by the tools. |
| `GL-nn` | A check run when the graph is loaded. |
| `WP-Gn`, `WP-On` | A work package for governance tools or ontology content. |
| `REQ-FIBO-n`, `REQ-FSCORE-n` | A requirement of the financial-services pack. |
| `TC-...`, `T-xx-n` | A test case in a module, or an acceptance test of a tool. |
| Mermaid diagrams | Diagrams are in `mermaid` code blocks. View them in an editor or a viewer that renders Mermaid. |

Each specification has a table of contents near the top. Use it to jump to a Part or a Section. Use the glossary Section 10, "Identifier conventions" to decode an identifier.

## 5. Common questions and where to find the answer

| Question | Go to |
|---|---|
| What is the folder structure? | Repository spec, "Distribution repository layout" and "Enterprise repository layout" |
| Who owns a shared or a domain resource? | Repository spec, "Resource ownership" |
| How do I add a new domain or sub-domain? | Ontology spec, Sections 15 and 16. Governance spec, Section 14 |
| How do SKOS taxonomies link to the ontology? | Ontology spec, Section 14 |
| How is the model loaded into a knowledge graph? | Governance spec, Appendix F |
| What does a validation check do? | Governance spec, Section 12 |
| How do I write a test for my module? | Test spec, Sections 4 to 8 and Appendix B |
| How do I record a decision? | Governance spec, Section 15 and Appendix A |
| What is the build order? | Bootstrap build plan (Track A); adopter phase guide (Track B) |
| Which tools and CLIs exist, and which need enterprise systems? | Governance spec, Section 25 |
| How do I use the framework in my industry? | Adopter phase guide; the domain pack of your industry |
| Which framework decisions need the framework owner? | [Decision register](./decisions.md), Section 2 |
| Which decisions must my enterprise make before a phase? | [Decision register](./decisions.md), Section 4 |
| Which framework decisions are in force? | [Decision register](./decisions.md), Section 3 |
| What work is deferred? | [Open items read-out](./open-items-readout.md) |

## 6. Open items that affect all documents

- The framework owner decided Q25, D-43, D-42, D-44, Q32, and Q26 in the framework decision review of 2026-12-03, and D-45 (agent skills and agents), D-46 (packaging for more than one coding agent), D-47 (headless runs), D-48 (source types and extractors), and D-49 (publication of the template repository and the toolkit image) in version 4.1, and D-50 (framework vocabulary IRI space) and D-51 (provenance of payload mapping output) in version 4.2. No framework record is open. Each enterprise decides the records of the enterprise decision catalog (decision register, Section 4) before each phase.
- Every enterprise value stays undecided until the enterprise records it in its decision file. The tools fail closed. They do not use a default that is not in the register.
- The reference fixture and the pack fixtures are in the reserved namespace `{base}test/`. They never enter a release (D-23).
- The [open items read-out](./open-items-readout.md) lists the deferred work.

## 7. Maintenance rules

- Write all text in ASD-STE100 Simplified Technical English. Use short sentences, and use one term for one meaning.
- Add each new term to the glossary.
- When you add a document, add it to the index in Section 2 and to the list at the top of the glossary.
- Record every framework decision and every enterprise decision record in the decision register only. Do not copy it into a specification. Use the next free number, and do not reuse a number.
- Keep industry content in a domain pack. The framework specifications stay domain-neutral.
- When a record becomes Decided, write the decision into the specification section that it affects, and add a link to that section in the record.
- Put each new working version of the set in a new timestamped folder, `docs/tmp/MMDDYYYY-HHMM/`. Put a review next to the set that it reviews. Copy the approved version in place to `docs/` and commit it.
- When you add or renumber a section, update the table of contents and the citations in other documents.
- Keep the specifications consistent. A change in one document can need a change in another.
