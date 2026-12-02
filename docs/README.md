# Specifications

## Overview and reading guide for the semantic layer governance specifications

This folder holds the design documents for the federated enterprise ontology and for the repository, tools, and tests that govern it. The documents follow ASD-STE100 Simplified Technical English.

**Status:** Version 3.2. The documents are drafts for review. Nothing is built. This set includes the corrections of the peer reviews of sets 12022026-0900 and 12022026-1302. Build work starts only after the owners approve the documents and the proposed decisions (see [Build Phase 0](./build-phase-0.md) and the [decision register](./decisions.md)).

## 1. What these documents describe

The enterprise ontology is a federated model. A shared layer holds the common ontologies, taxonomies, and rules. Domain, sub-domain, and product-domain teams add their own modules on top of the shared layer. The specifications explain:

- what the model contains and how it is structured;
- how teams govern, validate, build, and release it;
- where each file lives in the repository;
- how each module proves that it is correct;
- the order in which to build the platform.

## 2. Document index

| Document | Question it answers | Size |
|---|---|---|
| [glossary.md](./glossary.md) | What does a term, acronym, or identifier (RTV, CRV, TLV, ODR, and others) mean? | Reference |
| [ontology-design-spec.md](./ontology-design-spec.md) | What is in the ontology, and how is it structured? | Large |
| [governance-tooling-design-spec.md](./governance-tooling-design-spec.md) | How do teams govern, check, build, load, and release the ontology? | Large |
| [repository-design-spec.md](./repository-design-spec.md) | Where does each file live, and who owns it? | Short |
| [test-design-spec.md](./test-design-spec.md) | How does each module test its meaning, rules, and bindings? | Medium |
| [build-phase-0.md](./build-phase-0.md) | In what order do we build the first release, and what must we approve first? | Short |
| [decisions.md](./decisions.md) | Which decisions, questions, parameters, and placeholders are decided, need review, or are open? Who decides, how critical is it, and which section specifies it? | Medium |
| [open-items-readout.md](./open-items-readout.md) | Which peer-review corrections, build scope, and companion-document changes are deferred? | Short |

### 2.1 Content of each document

**Ontology Design Specification**

- Parts A and B: purpose, decisions, layered architecture, namespaces, and dependency rules.
- Part C: the standards layer. This includes the enterprise core, the FIBO relationships, and the vocabularies RTV, CRV, and TLV.
- Part D: the taxonomy hub. This includes the SKOS intent and journey taxonomy and the data-concept taxonomy.
- Part E: templates for canonical domain, sub-domain, and rule catalog modules.
- Part F: a worked example (household wealth planning).
- Part G: what the enterprise release gives to agents.

**Governance and Tooling Design Specification**

- Parts A to C: principles, roles, decision rights, lifecycle, versioning, and the release process.
- Part D: the publication pipeline, the validation checks (V-nn), and conflict detection.
- Part E: governance workflows, Ontology Decision Records (ODR), and impact analysis.
- Part F: platform components, repositories, and the governance metadata model.
- Part G: build order and work packages (WP-Gn).
- Part H: metrics, risks, open questions (Q-nn), and parameters (P-nn).
- Appendix F: how the semantic model is built and loaded as triples into a knowledge graph.

**Repository Design Specification**

- The folder layout: `source/` for tools and libraries, `semantic-model/` for the RDF resources, and `docs/`.
- The split between `shared/` and `federated/` resources.
- Ownership, generated files, and module dependency rules.

**Test Design Specification**

- The test model: 13 test kinds, open-world and closed-world rules, and expected results.
- What each module level tests, and which parent tests a sub-domain re-runs.
- Execution levels, reasoning profiles, coverage gates, and change control.
- The `onto-test` runner design and work package WP-G14.

**Build Phase 0**

- The approval gate, the initial outcome, the work sequence, risks, and completion criteria.

**Decision register**

- The only register of design decisions, questions, parameters, and placeholders. The specifications do not keep a copy.
- For each record: status, criticality, the phase that needs it, owner, final or proposed decision, and the section that specifies it.

**Open items read-out**

- The deferred peer-review corrections, the deferred build scope, and the gaps in companion documents, each with the phase that needs it and the owner.

## 3. How to read the documents

### 3.1 Recommended order

1. Read this README.
2. Skim the [glossary](./glossary.md). Return to it when you find an unknown term.
3. Read the [Repository Design Specification](./repository-design-spec.md). It is short and gives you a map of the whole repository.
4. Read the [Ontology Design Specification](./ontology-design-spec.md), Parts A, B, and D first.
5. Read the [Governance and Tooling Design Specification](./governance-tooling-design-spec.md), Parts A to C first.
6. Read the [Test Design Specification](./test-design-spec.md), Parts A to C.
7. Read [Build Phase 0](./build-phase-0.md). It ties all the documents together as a plan.
8. Read the [decision register](./decisions.md) and the [open items read-out](./open-items-readout.md) before you approve or build.

### 3.2 Reading paths by role

| Role | Read first | Then read |
|---|---|---|
| Reviewer or approver | This README, Build Phase 0, decision register (pending decisions) | Open items read-out |
| Ontology designer | Ontology spec, Parts B to E | Test spec, Part C. Governance spec, Sections 7 and 12 |
| Domain or product-domain owner | Repository spec, ontology spec Sections 15 and 16 | Test spec, Sections 8 and 9. Governance spec, Sections 5 and 14 |
| Taxonomy owner | Ontology spec, Section 14 | Governance spec, Appendix F |
| Tool and platform developer | Repository spec, governance spec, Parts D and G | Test spec, Part F. Build Phase 0 |
| Agent or retrieval developer | Ontology spec, Part G | Governance spec, Appendix F (query patterns) |
| Test author | Test spec, Parts B and C and Appendix B | Ontology spec, Part F (worked example) |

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
  R --> B["Build Phase 0<br/>build order and approval gate"]
  V --> B
  T --> B
  DR["Decision register"] --> B
  B --> OI["Open items read-out<br/>later phases"]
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
| `WP-Gn` | A work package for governance tools. |
| `TC-...`, `T-xx-n` | A test case in a module, or an acceptance test of a tool. |
| Mermaid diagrams | Diagrams are in `mermaid` code blocks. View them in an editor or a viewer that renders Mermaid. |

Each specification has a table of contents near the top. Use it to jump to a Part or a Section. Use the glossary Section 10, "Identifier conventions" to decode an identifier.

## 5. Common questions and where to find the answer

| Question | Go to |
|---|---|
| What is the folder structure? | Repository spec, "Repository layout" |
| Who owns a shared or a domain resource? | Repository spec, "Resource ownership" |
| How do I add a new domain or sub-domain? | Ontology spec, Sections 15 and 16. Governance spec, Section 14 |
| How do SKOS taxonomies link to the ontology? | Ontology spec, Section 14 |
| How is the model loaded into a knowledge graph? | Governance spec, Appendix F |
| What does a validation check do? | Governance spec, Section 12 |
| How do I write a test for my module? | Test spec, Sections 4 to 8 and Appendix B |
| How do I record a decision? | Governance spec, Section 15 and Appendix A |
| What is the build order? | Governance spec, Sections 21 and 22. Build Phase 0 |
| What is not decided yet? | [Decision register](./decisions.md), section "Pending decisions" |
| Which decisions are in force? | [Decision register](./decisions.md), records with status Decided |
| What work is deferred? | [Open items read-out](./open-items-readout.md) |

## 6. Open items that affect all documents

- The base IRI for all artifacts is not decided (placeholder PH-01).
- The repository model is decided: one monorepository, `federated-semantic-layer-framework`, with folder-level code owners (Q10).
- Several decisions need review, and some are Critical for Build Phase 0. The decision register lists them in its section "Pending decisions".
- The worked example is a test fixture in the reserved namespace `{base}test/`. It never enters a release (D-23).
- Tools fail when a parameter is undecided. They do not use a default.
- The [open items read-out](./open-items-readout.md) lists all other open items.

## 7. Maintenance rules

- Write all text in ASD-STE100 Simplified Technical English. Use short sentences, and use one term for one meaning.
- Add each new term to the glossary.
- When you add a document, add it to the index in Section 2 and to the list at the top of the glossary.
- Record every decision, question, parameter, and placeholder in the decision register only. Do not copy it into a specification. Use the next free number, and do not reuse a number.
- When a record becomes Decided, write the decision into the specification section that it affects, and add a link to that section in the record.
- Put each new working version of the set in a new timestamped folder, `docs/tmp/MMDDYYYY-HHMM/`. Put a review next to the set that it reviews. Copy the approved version in place to `docs/` and commit it.
- When you add or renumber a section, update the table of contents and the citations in other documents.
- Keep the specifications consistent. A change in one document can need a change in another.
