# Enterprise Ontology Governance and Tooling Design Specification
## Operating model, lifecycle, automated checks, conflict detection, workflows, and the common tooling layer for a federated enterprise ontology in any industry

| Item | Value |
|---|---|
| Document | Enterprise Ontology Governance and Tooling Design Specification |
| Version | 4.2 |
| Status | Draft for review. Version 4.0 makes the framework domain-neutral and defines the common tooling layer (Section 25). The financial-services content of version 3.2 is in the [financial-services domain pack](./domains/financial-services/fs-domain-spec.md). |
| Scope | How teams own, change, check, release, and govern the enterprise ontology, and the tools that do this |
| Companion documents | Decision register (`decisions.md`); Enterprise Ontology Design Specification v4.1 (the "Ontology Design Specification"); [Agent skills and agents design specification](./agent-skills-design-spec.md); [Bootstrap build plan](./bootstrap-build-plan.md); [Adopter phase guide](./adopter-phase-guide.md); domain packs, for example the [financial-services domain pack](./domains/financial-services/fs-domain-spec.md) |
| Replaces | Enterprise Ontology Governance and Tooling Design Specification v3.2 |
| Writing standard | ASD-STE100 Simplified Technical English. Technical names keep their standard form. |

---

## Table of contents

- [How to use this document](#how-to-use-this-document)
- [Key terms](#key-terms)
- [Part A – Purpose and principles](#part-a--purpose-and-principles)
  - [1. Purpose](#1-purpose)
  - [2. Governance principles](#2-governance-principles)
  - [3. Decisions](#3-decisions)
- [Part B – Operating model](#part-b--operating-model)
  - [4. Roles](#4-roles)
  - [5. Decision rights](#5-decision-rights)
  - [6. Governance scope](#6-governance-scope)
- [Part C – Lifecycle and release](#part-c--lifecycle-and-release)
  - [7. Lifecycle](#7-lifecycle)
    - [7.1 States](#71-states)
    - [7.2 Release criteria](#72-release-criteria)
  - [8. Versioning and change classification](#8-versioning-and-change-classification)
    - [8.1 Semantic versioning](#81-semantic-versioning)
    - [8.2 Runtime change class](#82-runtime-change-class)
    - [8.3 Deprecation](#83-deprecation)
  - [9. Release process](#9-release-process)
    - [9.1 Streams](#91-streams)
    - [9.2 Enterprise release train](#92-enterprise-release-train)
    - [9.3 Release contents](#93-release-contents)
    - [9.4 External standards intake](#94-external-standards-intake)
- [Part D – Automation](#part-d--automation)
  - [10. Publication pipeline](#10-publication-pipeline)
  - [11. Toolkit image](#11-toolkit-image)
  - [12. Validation checks](#12-validation-checks)
    - [12.1 Check catalog](#121-check-catalog)
    - [12.2 Competency questions](#122-competency-questions)
    - [12.3 Semantic diff](#123-semantic-diff)
    - [12.4 End-to-end fixture](#124-end-to-end-fixture)
    - [12.5 Checks for context schemes and output variants](#125-checks-for-context-schemes-and-output-variants)
    - [12.6 Checks for tool safety, fixtures, and data conformance](#126-checks-for-tool-safety-fixtures-and-data-conformance)
  - [13. Conflict and ambiguity detection](#13-conflict-and-ambiguity-detection)
    - [13.1 Finding types](#131-finding-types)
    - [13.2 Detection flow](#132-detection-flow)
    - [13.3 Rule overlap analysis](#133-rule-overlap-analysis)
    - [13.4 Tool and hint analysis](#134-tool-and-hint-analysis)
    - [13.5 Use of AI in detection](#135-use-of-ai-in-detection)
- [Part E – Workflows](#part-e--workflows)
  - [14. Governance workflows](#14-governance-workflows)
    - [14.1 Work item types](#141-work-item-types)
    - [14.2 Routing and response times](#142-routing-and-response-times)
    - [14.3 Forums](#143-forums)
    - [14.4 Conflict resolution sequence](#144-conflict-resolution-sequence)
    - [14.5 Resolution patterns](#145-resolution-patterns)
  - [15. Ontology Decision Records](#15-ontology-decision-records)
  - [16. Impact analysis](#16-impact-analysis)
- [Part F – Platform](#part-f--platform)
  - [17. Platform components](#17-platform-components)
  - [18. Repositories and access](#18-repositories-and-access)
    - [18.1 Repositories](#181-repositories)
    - [18.2 Access control](#182-access-control)
  - [19. Governance metadata model](#19-governance-metadata-model)
    - [19.1 Overview](#191-overview)
    - [19.2 Model and key queries](#192-model-and-key-queries)
  - [20. Integrations and configuration](#20-integrations-and-configuration)
    - [20.1 Enterprise integrations](#201-enterprise-integrations)
    - [20.2 Runtime feedback](#202-runtime-feedback)
    - [20.3 Documentation](#203-documentation)
    - [20.4 Governance configuration](#204-governance-configuration)
    - [20.5 Use-case register and maturity self-assessment](#205-use-case-register-and-maturity-self-assessment)
    - [20.6 Lineage evidence for risk and regulatory reporting](#206-lineage-evidence-for-risk-and-regulatory-reporting)
- [Part G – Implementation guide](#part-g--implementation-guide)
  - [21. Build order](#21-build-order)
  - [22. Work packages](#22-work-packages)
    - [WP-G1 Repositories, registry, and governance configuration](#wp-g1-repositories-registry-and-governance-configuration)
    - [WP-G2 Toolkit image](#wp-g2-toolkit-image)
    - [WP-G3 Module pipeline](#wp-g3-module-pipeline)
    - [WP-G4 Tool, hint, and formula checks](#wp-g4-tool-hint-and-formula-checks)
    - [WP-G5 Generators](#wp-g5-generators)
    - [WP-G6 Integration pipeline](#wp-g6-integration-pipeline)
    - [WP-G7 Detector](#wp-g7-detector)
    - [WP-G8 Impact analyzer](#wp-g8-impact-analyzer)
    - [WP-G9 Workflow integration](#wp-g9-workflow-integration)
    - [WP-G10 Taxonomy hub service](#wp-g10-taxonomy-hub-service)
    - [WP-G11 Release publisher, agent views, and catalog APIs](#wp-g11-release-publisher-agent-views-and-catalog-apis)
    - [WP-G12 Documentation portal](#wp-g12-documentation-portal)
    - [WP-G14 Test framework](#wp-g14-test-framework)
    - [WP-G15 Authoring converters](#wp-g15-authoring-converters)
    - [WP-G13 Graph build and load](#wp-g13-graph-build-and-load)
- [Part H – Measures, plan, and open items](#part-h--measures-plan-and-open-items)
  - [23. Metrics, roadmap, and risks](#23-metrics-roadmap-and-risks)
    - [23.1 Metrics](#231-metrics)
    - [23.2 Roadmap](#232-roadmap)
    - [23.3 Risks and anti-patterns](#233-risks-and-anti-patterns)
  - [24. Open questions and parameters](#24-open-questions-and-parameters)
    - [24.1 Open questions](#241-open-questions)
    - [24.2 Parameters](#242-parameters)
  - [25. Common tooling layer](#25-common-tooling-layer)
    - [25.1 Principles](#251-principles)
    - [25.2 Standalone tools and CLIs](#252-standalone-tools-and-clis)
    - [25.3 Workflows that need enterprise systems](#253-workflows-that-need-enterprise-systems)
    - [25.4 Adapter interfaces](#254-adapter-interfaces)
    - [25.5 What the distribution contains](#255-what-the-distribution-contains)
    - [25.6 Decision file and phase gate](#256-decision-file-and-phase-gate)
    - [25.7 Template versions and upgrade](#257-template-versions-and-upgrade)
  - [26. References](#26-references)
- [Appendices](#appendices)
  - [Appendix A. Ontology Decision Record template](#appendix-a-ontology-decision-record-template)
  - [Appendix B. SHACL meta-shapes](#appendix-b-shacl-meta-shapes)
  - [Appendix C. SSSOM crosswalk example](#appendix-c-sssom-crosswalk-example)
  - [Appendix D. Check implementation notes](#appendix-d-check-implementation-notes)
  - [Appendix E. Governance configuration template](#appendix-e-governance-configuration-template)
  - [Appendix F. Semantic model build and load design](#appendix-f-semantic-model-build-and-load-design)
    - [F.1 Purpose and scope](#f1-purpose-and-scope)
    - [F.2 What loads as triples](#f2-what-loads-as-triples)
    - [F.3 Build and load architecture](#f3-build-and-load-architecture)
    - [F.4 Named graph design](#f4-named-graph-design)
    - [F.5 Build procedure](#f5-build-procedure)
    - [F.6 Load procedure](#f6-load-procedure)
    - [F.7 Reasoning boundary](#f7-reasoning-boundary)
    - [F.8 Query patterns](#f8-query-patterns)
    - [F.9 Validation of the loaded graph](#f9-validation-of-the-loaded-graph)
    - [F.10 Things to be aware of](#f10-things-to-be-aware-of)
    - [F.11 Interfaces, configuration, and failure handling](#f11-interfaces-configuration-and-failure-handling)
    - [F.12 Acceptance tests](#f12-acceptance-tests)
  - [Appendix G. Decision file schema](#appendix-g-decision-file-schema)
  - [Appendix H. File formats of the decision catalog, the reference adapters, and the locks](#appendix-h-file-formats-of-the-decision-catalog-the-reference-adapters-and-the-locks)
  - [Appendix I. JVM runner protocol](#appendix-i-jvm-runner-protocol)

---

### How to use this document

This document has two readers: the people who govern the ontology, and AI coding agents that build the governance tools.

The [Glossary](./glossary.md) defines the acronyms, terms, and identifier patterns that this document uses.

**Conventions**

| Convention | Meaning |
|---|---|
| SHALL, SHOULD, MAY | Mandatory, recommended, optional |
| `REQ-xxx-n` | A requirement with a stable identifier |
| `V-nn` | A validation check (Section 12) |
| `C-xxx`, `A-xxx` | A conflict type or an ambiguity type (Section 13) |
| `P-nn` | A governance parameter. The [decision register](./decisions.md) lists them. This document does not set values for parameters. The named owner decides each value. |
| `WP-Gn` | A work package for an implementing agent (Section 22) |
| Ontology terms | Terms such as CRV, TLV, rule catalog, and provider binding module have the meaning that the Ontology Design Specification gives them. |

**How an implementing agent uses this document**

1. Read Parts B and C to learn who owns what and how items move through the lifecycle.
2. Read Part D to learn the checks and the conflict types that the tools implement.
3. Read Part F to learn the platform components and the metadata model.
4. Do the work packages of Part G in their numbered order.
5. Do not invent values for parameters. When a tool needs a parameter value, read it from the governance configuration (Section 20.4). When the value is not decided, the tool fails closed and reports the missing parameter.

### Key terms

| Term | Meaning |
|---|---|
| Enterprise Ontology Council | The forum that decides cross-domain conflicts and approves changes to the standards layer, the partitioning taxonomy, and rule overrides |
| Standards governance team | The team that owns the standards layer: core, RTV, CRV, TLV, annotation vocabulary, modeling standards, and the check catalog |
| Ontology platform team | The team that builds and runs the pipelines, the registry, the taxonomy hub, the detectors, the workflow integration, and the release publisher |
| Governed item | A term, rule type, hint type, rule instance, hint instance, tool descriptor, mapping, system-of-record claim, taxonomy version, or module |
| Module check | A check that runs on one module and its imports, on each pull request |
| Enterprise check | A check that runs on the integration build of all candidate modules |
| Finding | The result of a check or detector that needs action: a violation, a conflict, or an ambiguity |
| Work item | A tracked task with an owner and a due date, created from a finding or a request |
| Ontology Decision Record (ODR) | The record of a governance decision, kept in `governance/odr/` |
| Enterprise release | A signed, versioned assembly of approved modules |
| Product-domain view | A product or service view that composes published terms from canonical or sub-domain ontologies. It is not an ontology or ownership boundary. |
| Runtime change class | The effect of a change on the runtime: C1 cosmetic, C2 behavioral, C3 semantic |

---

# Part A – Purpose and principles

## 1. Purpose

This specification defines how an enterprise in any industry governs one enterprise ontology. Domain teams and data providers own and change their parts. They publish their parts to the enterprise ontology. Automation checks each change, finds conflicts and ambiguity, and starts governance workflows to resolve them. A signed enterprise release then feeds the AI agents and the semantic query platform.

**In scope**

- Roles, responsibilities, and decision rights.
- The lifecycle, versioning, and release process of every governed item.
- The publication pipeline and the check catalog.
- Conflict and ambiguity detection.
- Governance workflows, decision records, and impact analysis.
- The platform: repositories, registry, toolkit, services, and integrations.
- The common tooling layer: the standalone validation tools and CLIs of the bootstrap-build template, the workflows that need enterprise systems, and their adapters (Section 25).
- Work packages for the implementation.
- Metrics, roadmap, risks, and the pointers to open questions and parameters.

**Out of scope**

- The structure and content of the ontology. The Ontology Design Specification covers it.
- Runtime question processing. The runtime platform of the enterprise covers it.
- Industry content. Domain packs cover it.

## 2. Governance principles

| # | Principle | Meaning |
|---|---|---|
| G1 | Domain ownership of meaning | The team closest to a subject area owns its canonical ontologies and is accountable for their quality. |
| G2 | Central ownership of standards | The standards layer is owned centrally, because every domain depends on it. |
| G3 | One partition decides ownership | The partitioning taxonomy decides which domain owns a concept. Lens taxonomies never decide ownership. |
| G4 | Extend, do not redefine | A sub-domain specializes canonical meaning. It never changes it. |
| G5 | Meaning and rules are separate partitions | Entity Schemas hold meaning. Rule Schemas and rule catalogs hold business rules and reasoning hints. |
| G6 | Rules are governed data | Every rule and hint is an RDF instance with an owner and tests. Executables come from it. |
| G7 | Data providers own their bindings | Data providers own their tool descriptors, mappings, profiles, and system-of-record claims. They do not own meaning. |
| G8 | Global rules are code | Every global rule that a program can check is a pipeline check. Human review is for judgment. |
| G9 | Conflicts are work items | A detected conflict has an owner, a due date, and a decision record. It is never resolved silently. |
| G10 | Maturity gates consumption | Production AI agents use only Release-maturity content from an enterprise release. |

## 3. Decisions

The [decision register](./decisions.md) holds every design decision, open question, parameter, and placeholder of the specification set, with status, criticality, owner, and the section that specifies it. This document does not keep a copy.

This document specifies decisions D-05, D-06, D-08, D-09, D-18 to D-20, D-22, D-33 to D-38, D-42, and D-43. In version 3.0, this document used D-14 to D-16 for the decisions that are now D-18 to D-20. The register lists the renumbered identifiers.

---

# Part B – Operating model

## 4. Roles

```mermaid
flowchart TB
  EOC["Enterprise Ontology Council<br/>arbitrates cross-domain conflicts,<br/>approves standards-layer changes"]
  SGT["Standards governance team<br/>core, RTV, CRV, TLV, intake,<br/>modeling rules, check catalog"]
  PLAT["Ontology platform team<br/>pipelines, hub, registry,<br/>detectors, workflow, publisher"]
  TAX["Taxonomy owners"]
  subgraph DOM["Domain"]
    DO["Domain owner"]
    DS["Domain steward and<br/>ontology engineers"]
    RO["Business rule owners"]
  end
  SS["Sub-domain steward"]
  DP["Data providers<br/>tool descriptors, mappings,<br/>profiles, system-of-record claims"]
  AIP["AI platform lead"]
  CONS["Consumers"]
  GRC["Risk, compliance, privacy,<br/>model risk, security"]

  EOC --> SGT
  EOC --> DO
  SGT -->|standards, advice| DS
  PLAT -->|tools and pipelines| DOM
  PLAT --> SS
  PLAT --> DP
  DO --> DS
  DO --> RO
  SS -->|extends| DOM
  DP -->|binds tools through| SS
  TAX -->|feeds| PLAT
  AIP -->|reviews agent-visible changes| EOC
  CONS -->|requests, subscriptions| PLAT
  GRC -->|policy and review| EOC
```

**Table 4-1. Roles**

| Role | Responsibilities |
|---|---|
| Enterprise Ontology Council | Decides cross-domain conflicts. Approves changes to the standards layer, the partitioning taxonomy, and its overlay. Approves rule overrides and exceptions. Sets the governance parameters. Meets on the cadence of its charter (P-03). |
| Standards governance team | Owns the core, RTV, CRV, TLV, annotation vocabulary, modeling standards, pattern library, function library, check catalog, and external standards intake and alignment. |
| Ontology platform team | Builds and runs the pipelines, the toolkit image, the taxonomy hub, the registry, the generators, the detectors, the impact analyzer, the workflow integration, and the release publisher. |
| Taxonomy owner | Owns one source taxonomy in its source tool. Reviews ingestion diffs and crosswalks. |
| Domain owner | Accountable for the canonical ontologies of one domain. Approves sub-domains whose primary domain is theirs. Approves system-of-record claims for their scope. Represents the domain in the council. |
| Product or service owner | Owns the product-domain view and its integration context. Does not own or change canonical or sub-domain ontology terms. |
| Domain steward | Authors canonical modules and reasoning hints. Triages findings. Writes definitions and agent guidance. |
| Business rule owner | Accountable for business rule instances: parameter values, effective dates, authority, and test cases. |
| Sub-domain steward | Authors one sub-domain: both partitions, its rule instances with the rule owners, and its hints. |
| Data provider | Owns provider binding content: tool descriptors, payload mappings, provider profiles, and system-of-record claims. A product-domain folder may store the module, but the registry links it to its approved sub-domain scopes. |
| AI platform lead | Reviews changes that alter agent behavior: reasoning hints that apply always, tool descriptors, and runtime change class C3. |
| Consumer | Registers use of terms, rules, tools, and releases. Runs contract tests. Reports defects. |
| Risk, compliance, privacy, model risk, security | Review data classification, regulated definitions, rule authorities, and agent-visible changes. Security co-owns policy rules and owns authorization scopes. |

## 5. Decision rights

**Table 5-1. Who decides**

| Change | Decides | Council |
|---|---|---|
| Standards layer: core, RTV, CRV, TLV, annotation vocabulary, modeling standards | Standards governance team proposes | Approves |
| Enterprise function library | Standards governance team | Notified |
| New source taxonomy registration (LENS, REFERENCE, EXTERNAL) | Platform team, with the taxonomy owner | Notified |
| Change to the partitioning taxonomy or its overlay | Taxonomy owner proposes | Approves |
| New domain or new canonical ontology | Domain owner proposes | Approves |
| Additive change to a canonical Entity Schema (internal term) | Domain owner | No |
| Publish a canonical term | Domain owner | Notified; objection window P-07 |
| Breaking change to a published canonical term | Domain owner, after impact analysis | Yes if another domain or a production consumer is affected |
| New rule type or hint type in a canonical Rule Schema | Domain owner, with standards review of CRV conformance | No, unless it needs a new CRV kind |
| New or changed business rule instance | Business rule owner, with domain steward review | No, unless it overrides another rule or changes a regulated rule |
| New or changed reasoning hint | Domain steward | No. The domain owner and the AI platform lead approve hints with `crv:appliesAlways true`. |
| New or changed product-domain view | Product or service owner | Domain owners approve use of their published terms; consumer contract tests must pass |
| Rule override or relaxation by a sub-domain | Proposer | Approves |
| New sub-domain | Primary domain owner | Notified; approves if it has secondary parents in other domains |
| Change inside a sub-domain within the extension contract | Sub-domain steward | No |
| Promotion of a sub-domain term to canonical | Domain owner | Yes if cross-domain |
| New or changed tool descriptor or payload mapping in a product-domain binding | Data provider, with the product or service owner and sub-domain steward | No |
| New authorization scope on a tool descriptor | Data provider, with security | No |
| New or changed output variant of a tool | Data provider, with the product or service owner | No. The data classification owner reviews a variant that gives a client-confidential property. The sub-domain steward is notified. |
| New or changed context scheme or context concept | Context scheme owner | Notified. The council approves a new context dimension. |
| System-of-record claim for a sub-domain scope | Primary domain owner of the sub-domain | Yes if another provider claims the same property and scope |
| Policy rule instance | Business rule owner and security | Yes for changes in data access scope |
| External standards intake with breaking alignment changes | Standards governance team | Approves |
| Agent-visible behavior change (runtime class C3) | Domain owner and AI platform lead | Yes |

## 6. Governance scope

Every governed item has an owner, a lifecycle, automated checks, conflict detection, decision rights, and a place in the signed enterprise release.

**REQ-GOV-1.** The taxonomy hub, the rule catalogs, the reasoning hints, the provider binding modules, and the reference data SHALL follow the same lifecycle, check, conflict, and release processes as the TBox modules.

**Table 6-1. How each item is governed**

| Item | Lifecycle and release criteria | Automated checks | Conflict types | Who decides |
|---|---|---|---|---|
| Standards layer | Section 7; module criteria | V-01 to V-07, V-13, V-14, V-39, V-41, V-42 | C-LOG, C-STR | Council approves |
| Taxonomy hub | Section 7.2, taxonomy version | V-19, V-20 | C-TAX, C-OWN | Taxonomy owner; council for the partitioning taxonomy |
| Canonical and sub-domain ontologies | Section 7.2, term, rule type, hint type | V-01 to V-18, V-30, V-41, V-42 | C-LEX to C-OWN | Domain owner; sub-domain steward |
| Business rule instances and executables | Section 7.2, rule instance | V-09, V-10, V-11, V-29 | C-RUL | Business rule owner; council for overrides |
| Reasoning hint instances | Section 7.2, hint instance | V-28, V-31 | C-CUE, C-HNT | Domain steward; AI platform lead for always-applied hints |
| Product-domain views | Section 7.2, consumer view | V-02, V-22 | C-CON | Product or service owner; domain owners for their published terms |
| Provider binding modules stored in product domains | Section 7.2, tool descriptor | V-20, V-25, V-26, V-27, V-40 | C-MAP, C-SOR, C-TLV | Data provider with the product or service owner and sub-domain steward; primary domain owner for system-of-record claims |
| Output variants stored with provider bindings | Section 7.2, output variant | V-26, V-37, V-38, V-23 | C-TLV | Data provider with the product or service owner; data classification owner for client-confidential properties |
| Context schemes | Section 7.2, taxonomy version | V-19, V-36 | C-TAX, C-OWN | Context scheme owner; council for a new dimension |
| Reference data | Section 7.2, taxonomy version | V-19 | C-TAX | Reference data owner |

---

# Part C – Lifecycle and release

## 7. Lifecycle

### 7.1 States

The same lifecycle applies to every governed item.

```mermaid
stateDiagram-v2
  [*] --> PROPOSED: change request
  PROPOSED --> DRAFT: owner accepts
  PROPOSED --> REJECTED: owner or council declines
  DRAFT --> IN_REVIEW: pull request opened
  IN_REVIEW --> DRAFT: checks fail or changes requested
  IN_REVIEW --> PROVISIONAL: checks pass and owner approves
  PROVISIONAL --> IN_REVIEW: further change
  PROVISIONAL --> RELEASE: release criteria met
  RELEASE --> IN_REVIEW: change proposed
  RELEASE --> DEPRECATED: replaced or withdrawn
  DEPRECATED --> RETIRED: deprecation period ends, no active consumers
  REJECTED --> [*]
  RETIRED --> [*]
```

| State | Who can use it |
|---|---|
| PROPOSED, DRAFT, IN_REVIEW | Authors and reviewers only |
| PROVISIONAL | Development and test consumers. Not production AI agents. |
| RELEASE | All consumers |
| DEPRECATED | Existing consumers only. The pipeline blocks new use. |
| RETIRED | Nobody. The IRI resolves to a tombstone. |

### 7.2 Release criteria

**Table 7-1. Release criteria (all are required)**

| Item | Release criteria |
|---|---|
| Term | Required annotations present. At least one passing competency question uses it. At least one tool in a sub-domain provides it, or a recorded reason for none. No open High or Critical finding. Provisional for at least P-08. Domain owner approval. |
| Rule type or hint type | Subclass of one CRV kind. Template present and self-tested. Inputs and outputs are published Release terms. At least one instance, or a recorded reason. Domain owner approval. |
| Business rule instance | Conforms to its template. Authority recorded. Effective period set. Constants are parameters. All test cases pass on its executable. No unresolved overlap or drift finding. Rule owner approval. Compliance approval when the authority is a regulation. |
| Reasoning hint instance | Conforms to its template. At least one retrieval route. All retrieval tests pass. No open C-CUE or C-HNT finding. Domain steward approval. AI platform lead approval for always-applied hints. |
| Tool descriptor | Conforms to the TLV shape. Bound to an approved sub-domain. Inputs resolvable. Payload mapping passes its tests on sample payloads. Authorization scope registered by security. Data provider, product or service owner, and sub-domain steward approval. |
| Output variant | Narrows the tool contract. Unambiguous with the other variants of its tool. The tool has one default variant. Its tests pass on sample responses. Data provider and product or service owner approval. Data classification owner review when it gives a client-confidential property. |
| Product-domain view | References only published terms. Its consumer contract tests pass. Product or service owner approval. |
| Taxonomy version | Hub validation passes. Crosswalk review complete. Impact on classified items reviewed. Taxonomy owner approval. |

## 8. Versioning and change classification

### 8.1 Semantic versioning

Each module has its own semantic version.

| Version part | Entity Schema and Rule Schema | Rule catalog | Provider binding module |
|---|---|---|---|
| PATCH | Annotation-only change | Metadata-only change | Label or description change |
| MINOR | Additive: new term, subclass, rule type, hint type; loosened constraint | New rule or hint instance; new rule version with a future effective date; parameter value change | New tool descriptor; new provided property; new optional input |
| MAJOR | Breaking: removed or renamed term, changed definition, superclass, range, domain, or cardinality; changed rule type signature | Rule withdrawn; logic change of an effective rule; new override | Removed tool or provided term; new required input; changed invocation contract |

**REQ-VER-1.** The pipeline SHALL compute the change type from the semantic diff and SHALL reject a pull request whose declared version does not match.

### 8.2 Runtime change class

| Ontology change | Runtime class |
|---|---|
| PATCH that grounding does not use | C1 Cosmetic |
| PATCH that changes labels, synonyms, or retrieval cues; MINOR; rule parameter change; new tool descriptor | C2 Behavioral |
| MAJOR; any standards-layer change; new or changed rule logic; new or changed always-applied hint; changed tool invocation contract | C3 Semantic |

### 8.3 Deprecation

- A Release item stays Deprecated for at least P-09 before retirement.
- The deprecation names a replacement, or states that none exists and why.
- The registry notifies registered consumers.
- An item with an active production consumer is not retired until the consumer migrates or the council approves an exception.
- `crv:effectiveTo` ends the effect of a business rule. Deprecation withdraws it from use entirely.
- A deprecated term has `owl:deprecated true` and, when a replacement exists, `dcterms:isReplacedBy` (Ontology Design Specification Table 12-1). Ontology tools and agents read these standard annotations.
- At retirement, the owner removes the logical axioms of the term and keeps a tombstone: the IRI, labels, definition, `owl:deprecated true`, and `dcterms:isReplacedBy`. The IRI is never reused (OBO Foundry principle 19).

## 9. Release process

### 9.1 Streams

| Stream | Cadence | Content |
|---|---|---|
| Domain, sub-domain, product-domain, and provider releases | Continuous candidates on merge | Schemas, rule catalogs, hints, product-domain views, provider binding modules |
| Taxonomy hub | On source change, or on the refresh cadence of each taxonomy (P-15) | Taxonomy versions and crosswalks |
| Enterprise release train | P-01 | One tested, signed enterprise release |
| Rule effective-date lane | Inside the release train | Rule versions with future effective dates |
| Hotfix lane | As needed | Urgent fixes, with all automated checks and council chair approval |
| External standards intake | After each release of the foundation ontology or of an industry reference ontology | Extraction and alignment updates |

### 9.2 Enterprise release train

```mermaid
flowchart LR
  A["Candidates in registry"] --> B["Release cut-off P-02"]
  B --> C["Integration build"]
  C --> G["Generate executables<br/>SHACL, DMN, formula contracts,<br/>transition tables"]
  G --> D["Enterprise checks, rule tests,<br/>hint retrieval tests, tool checks,<br/>conflict and ambiguity detection"]
  D -->|blocking findings| E["Workflow: fix,<br/>or exclude the candidate"]
  E --> C
  D -->|clean| F["Impact analysis and<br/>consumer contract tests"]
  F --> H["Council sign-off for C3"]
  H --> I["Sign and publish"]
  I --> J["Runtime release bundle"]
  I --> K["Documentation and change notes"]
  I --> L["Consumer notifications"]
```

A candidate with a blocking finding at the cut-off is excluded. The previous approved version stays in the release. One domain cannot block the whole release.

**REQ-REL-1.** When the release excludes a candidate, the release publisher SHALL check that the remaining set is consistent. For example, a tool descriptor that provides a term from an excluded module version is also excluded.

### 9.3 Release contents

1. Standards modules, extraction modules, and alignment modules.
2. Taxonomy hub snapshot: taxonomy versions, partition overlay, crosswalks, reference schemes.
3. Canonical and sub-domain Entity Schemas and Rule Schemas.
4. The merged ontology and its OWL 2 RL runtime projection.
5. Rule catalogs with Release-maturity rule instances, their executables, and hashes.
6. Reasoning hint catalogs and question slots.
7. Provider binding modules: tool descriptors, payload mappings, provider profiles, system-of-record claims.
8. Product-domain views and their approved references to canonical and sub-domain modules.
9. Agent views (Ontology Design Specification, Section 19).
10. Governance metadata snapshot, generated documentation, and change notes.
11. Graph snapshot: the named graphs, the graph manifest, and the loader report (Appendix F).

### 9.4 External standards intake

1. The standards governance team gets the new release of the foundation ontology or of an industry reference ontology (Ontology Design Specification Section 8).
2. The pipeline computes a diff of the extracted and aligned terms.
3. Each changed or removed term creates a work item.
4. The team updates the extraction and alignment modules and tests the enterprise release with them.
5. Breaking changes go to the council for approval.

The enterprise SHOULD send gaps and defects back to the maintainers of the external ontology through their process.

---

# Part D – Automation

## 10. Publication pipeline

Checks run at two levels. **Module checks** run on each pull request. They see one module and its imports. **Enterprise checks** run on the integration build of all candidates, because most conflicts appear only when modules are combined.

```mermaid
sequenceDiagram
  autonumber
  actor S as Author
  participant G as Repository
  participant MCI as Module pipeline
  participant GEN as Generators
  participant R as Registry
  participant ECI as Integration pipeline
  participant CD as Detector
  participant IA as Impact analyzer
  participant WF as Workflow engine
  participant P as Release publisher

  S->>G: Pull request
  G->>MCI: Module checks
  MCI->>GEN: Generate executables for changed rule instances
  GEN-->>MCI: Artifacts and hashes
  MCI-->>S: Results and semantic diff as a comment
  S->>G: Merge after owner approval
  G->>R: Register candidate version
  R->>ECI: Start integration build
  ECI->>CD: Cross-module checks
  CD-->>ECI: Findings
  ECI->>IA: Affected consumers and contract tests
  IA-->>ECI: Blast radius and results
  alt Blocking findings
    ECI->>WF: Work items with owners and due dates
  else Clean
    ECI->>R: Candidate approved for the train
  end
  R->>P: Cut-off
  P->>P: Assemble, sign, publish
```

The integration build merges the candidates into a triple store. Appendix F defines how the semantic model is built and loaded as triples.

**Module pipeline stages**

| # | Stage | Checks |
|---|---|---|
| 1 | Parse and resolve imports | V-01, V-30 |
| 2 | Standards conformance | V-02, V-03, V-04, V-05, V-06, V-07 |
| 3 | Templates and instances | V-08, V-09, V-26, V-28 |
| 4 | Generate executables | Generators |
| 5 | Tests | V-10, V-11, V-17, V-29, V-31 (retrieval tests), V-32 to V-35, payload mapping tests |
| 6 | Extension and line of sight | V-12, V-25, V-27, V-37, V-38 |
| 7 | Reasoning | V-13, V-14 |
| 8 | Advisory | V-15, V-16 |
| 9 | Diff and version | V-18 |

## 11. Toolkit image

One versioned toolkit image runs in every pipeline. The OBO Ontology Development Kit is a reference design for this approach.

| Capability | Template component (D-43; Table 25-2 has the full list) |
|---|---|
| RDF and OWL parsing, merge, extraction, diff, profile validation, reasoning | RDFLib; ROBOT with ELK (fast profile) and HermiT (full profile, with explanations); ROBOT profile validation |
| SHACL validation | pySHACL (SHACL Core and SHACL-SPARQL constraints) |
| SKOS checks | SKOS validation rules |
| SSSOM | SSSOM tools |
| Expression and decision validation | FEEL-Scala and DMN-Scala |
| Mapping execution | A processor for the payload mapping language (D-42) |
| Generators | Enterprise generators for SHACL, DMN, formula contracts, transition tables |
| Pitfall scanning | OOPS! catalog rules and custom SPARQL |
| Retrieval test runner | Enterprise runner that applies the retrieval routes of Ontology Design Specification Section 10.6 to test questions |

**REQ-TK-1.** Every pipeline SHALL use a pinned version of the toolkit image. A change to the image is a release of the image, with its own tests.

## 12. Validation checks

### 12.1 Check catalog

The standards governance team owns the catalog. The council approves changes to the blocking rules.

**Table 12-1. Checks**

| ID | Check | Level | Method | Severity | Blocks |
|---|---|---|---|---|---|
| V-01 | Syntax of RDF, OWL, SHACL, SKOS, FEEL, DMN, YAML manifests | Module | Parsers | Critical | Yes |
| V-02 | Required annotations | Module | SHACL meta-shapes (Appendix B) | High | Yes |
| V-03 | Naming, IRI, and namespace ownership | Module | Meta-shapes, registry lookup | High | Yes |
| V-04 | Dependency rules DEP-1 to DEP-15 | Module | Import graph and axiom-location analysis | High | Yes |
| V-05 | Partition rules REQ-PART-1 to 3 | Module | Axiom and import analysis | High | Yes |
| V-06 | RTV conformance | Module | Property hierarchy analysis | High | Yes |
| V-07 | CRV conformance: one CRV kind per rule type and hint type; annotation-property use on classes | Module | Class hierarchy and property-kind analysis | High | Yes |
| V-08 | Template present and self-tested for every rule type and hint type | Module | SHACL with valid and invalid samples | High | Yes |
| V-09 | Rule and hint instances conform to their templates | Module | SHACL | High | Yes |
| V-10 | Business rule test cases pass on executables | Module | Engine runs | Critical | Yes |
| V-11 | Generated artifacts unmodified; linked artifact hashes match | Module | Hash comparison | High | Yes |
| V-12 | Extension contract, depth, and parent rules | Module | Axiom diff against parents, registry | High | Yes |
| V-13 | Logical consistency and unsatisfiable classes. At module level, the check runs on the EL closure and first tests that it is in OWL 2 EL when it uses the fast profile. At enterprise level, it runs on the full closure (Section 12.2) | Module and enterprise | OWL profile validator and OWL reasoner | Critical | Yes |
| V-14 | OWL 2 RL runtime projection conforms | Module and enterprise | Profile validator | High | Yes |
| V-15 | Modeling pitfalls | Module | Pitfall rules | Medium | No |
| V-16 | Definition quality | Module | Rules and assisted review | Medium | No |
| V-17 | Competency questions | Module and enterprise | SPARQL with expected results on test data | High | Yes |
| V-18 | Semantic diff matches declared version | Module | Diff and change-type classifier | High | Yes |
| V-19 | Taxonomy integrity and classification | Hub and enterprise | SKOS checks, registry rules | High | Yes |
| V-20 | Mappings and alignments valid | Module | SSSOM and mapping validation | High | Yes |
| V-21 | Cross-module conflicts and ambiguity | Enterprise | Detector (Section 13) | By finding | Critical and High block |
| V-22 | Consumer contract tests | Enterprise | Registered consumer tests | High | Yes |
| V-23 | Data classification consistency. For each output variant, the registry lists the classification of each property that the variant gives, for review by the data classification owner | Enterprise | Rules over `ent:dataClassification` | High | Yes |
| V-24 | Maturity release criteria | Enterprise | Registry rules | High | Yes |
| V-25 | Line of sight: product-domain bindings link to approved sub-domain scopes and use only their terms; canonical modules reference no sources | Module and enterprise | Registry and reference analysis | High | Yes |
| V-26 | Tool descriptor conforms to the TLV shape, including one `tlv:schemaDigest`; the recorded tool definition has the same digest; descriptor and recorded definition text has no instruction-like content | Module | SHACL (TLV shape), digest compare, text scan (Section 12.6) | High | Yes |
| V-27 | Tool inputs resolvable; no input dependency cycle; provided terms are in a bound sub-domain | Module and enterprise | SPARQL and graph analysis (Appendix D) | High | Yes |
| V-28 | Every knowledge rule has a retrieval route; route targets are published properties; cues are language-tagged | Module | SHACL and SPARQL | High | Yes |
| V-29 | Formula inputs resolvable. Part 1: each input property is a published term of the import closure of the module; constants are parameters; expressions use only the FEEL subset and the library functions (Ontology Design Specification Appendix H); aggregation only on linked and neighborhood inputs; no cycle in rule output dependencies. Part 2: each input of subject, linked, or neighborhood scope is provided by a tool in scope, except `core:asOfDate`, which the runtime provides (REQ-TLV-15); a rule output, a parameter, and a question slot need no tool | Module (part 1); provider binding module and enterprise (part 2) | Expression parser, registry, tool index | High | Yes |
| V-30 | No unresolved placeholder (`{{`) in a candidate module | Module | Text scan | Critical | Yes |
| V-31 | Hint retrieval tests pass: each test question retrieves or does not retrieve the hint as expected | Module and enterprise | Retrieval test runner | High | Yes |
| V-32 | Test manifest valid: required fields, every file listed, no placeholder in an active test | Module | Manifest schema and file scan (Test Design Specification) | High | Yes |
| V-33 | Test coverage: every published term, rule type, hint type, tool descriptor, mapping, and profile is used by a passing test (ratio set by P-19) | Module and enterprise | Test runner coverage analyzer | High | Yes |
| V-34 | Inherited tests pass: every inheritable parent test passes against each sub-domain closure | Module and enterprise | Test runner | High | Yes |
| V-35 | Negative tests present for each cardinality, disjointness, constraint rule, rule type, and tool descriptor | Module | Axiom and descriptor scan against the test manifest | Medium | No |
| V-36 | Context scheme valid: registered as `nav:ContextScheme` with one dimension and one owner; each concept in one scheme; labels and definitions; no `skos:broader` cycle; no OWL class or identity link | Hub and enterprise | SHACL, SPARQL, and SKOS checks (Section 12.5) | High | Yes |
| V-37 | Output variants unambiguous: one default variant per tool; no two variants with the same context set; at most one concept per scheme in a variant; one most-specific variant for each request context (limit P-21) | Module and enterprise | SPARQL and enumeration (Section 12.5) | High | Yes |
| V-38 | Output variant narrows the tool contract: every path and target class is in the tool contract; SHACL Core only; the module references sub-domain terms only. Advisory finding when the default variant is wider than a context variant (REQ-CTX-15) | Module | SPARQL and shape scan (Section 12.5) | High | Yes |
| V-39 | Test fixtures stay out of releases: no module with `test_only: true` and no IRI in `{base}test/` in a release candidate; no production module uses a `t-` prefix | Module and enterprise | Manifest and IRI scan (Section 12.6) | Critical | Yes |
| V-40 | Ontology and data conformance: recorded sample payloads of each tool, after the payload mapping, use only declared and published terms, have the range datatypes, respect functional properties, and respect domain and range under RDFS | Module | Mapping run, SPARQL, and SHACL on recorded samples (Section 12.6) | High | Yes |
| V-41 | OWL 2 profile split: the characteristics part holds only the axioms of REQ-PROF-2 about the properties of its own module and is in OWL 2 RL (blocking); the main part of the core, the RTV, and each Entity Schema is in OWL 2 EL, with data property ranges and literal datatypes left out (advisory) | Module | Axiom scan and OWL profile validator (Ontology Design Specification Section 9.3) | High (part 1); Medium (part 2) | Part 1 only |
| V-42 | Datatypes: each data property range is in the OWL 2 datatype map or in Ontology Design Specification Table 13-1; no datatype of Table 13-1 in a datatype restriction, a data range, or a class expression | Module | SPARQL scan (Ontology Design Specification REQ-DT-1, REQ-DT-2) | High | Yes |

### 12.2 Competency questions

A competency question is a business question that the ontology must answer. Each canonical ontology and sub-domain keeps a set as executable tests: the question in plain language, a SPARQL query, and the expected result on test data. Competency questions also become example queries for agents. The Test Design Specification ([test-design-spec.md](./test-design-spec.md)) defines the common test format, the test kinds, the tests that each module level owns, inherited parent tests, the reasoning profiles, and the checks V-32 to V-35. V-13 uses the fast reasoning profile at module level and the full profile at enterprise level. The fast profile uses an OWL 2 EL reasoner. Such a reasoner is complete only for OWL 2 EL. At module level, V-13 runs on the EL closure: the main parts of the module and its imports, without their characteristics parts (Ontology Design Specification Section 9.3). Before V-13 uses the fast profile, it tests that the EL closure is in OWL 2 EL. When it is not, V-13 uses the full profile on the full closure, inside the time budget of P-20. At enterprise level, V-13 runs on the full closure, so it finds an inconsistency that a characteristic causes. Every reasoner run uses the reasoner input of Ontology Design Specification REQ-DT-3, so that `xsd:date` does not stop a reasoner or a profile validator. A module owner cannot change this to a pass. Consistency is an absence claim. The other tests use the fast profile by the kind of claim (Test Design Specification Section 11).

### 12.3 Semantic diff

For each pull request and release, the pipeline lists the added, removed, and changed terms, definitions, superclasses, domains, ranges, cardinalities, rule type signatures, rule parameters, effective periods, retrieval routes, tool inputs, provided terms, invocation contracts, and inferred subclass relations. A classifier labels each change PATCH, MINOR, or MAJOR (Section 8.1).

### 12.4 End-to-end fixture

The reference fixture of the Ontology Design Specification (Section 18) is a permanent test fixture of the template. The fixture of each domain pack, for example the financial-services worked example, is a permanent fixture of that pack. Its modules use the reserved test namespace and have `test_only: true` (Ontology Design Specification REQ-NS-5). Every change to the toolkit image, a generator, or a check runs the full suite on the fixture. The fixture's `tool` test checks the tool order for its test question. When the generators (WP-G5) and the retrieval test runner (WP-G4) exist, the end-to-end test also checks the retrieved rules and the formula outputs. Check V-39 proves that no fixture module can enter a release.

### 12.5 Checks for context schemes and output variants

The Ontology Design Specification defines request context (Section 14.9), output variants, and the selection rules (Section 11.8). This section defines how the pipeline checks them.

Context schemes have the REFERENCE role (Ontology Design Specification D-24).

**V-36. Context scheme valid.** The check runs these tests on each context scheme:

1. The scheme has type `nav:ContextScheme` and exactly one `nav:contextDimension` value.
2. Each concept has one `skos:inScheme` value, a language-tagged preferred label, a definition, and at most one `skos:broader` value (REQ-TAX-17).
3. The `skos:broader` relation has no cycle.
4. No concept is an `owl:Class` or has an identity or SKOS mapping link to an OWL term (REQ-TAX-18). Check GL-03, GL-04, and GL-07 do the same on the loaded graph.

**V-37. Output variants unambiguous.** For each tool, the check does these steps:

1. Count the default variants. The count must be exactly one when the tool has any variant.
2. Compare the context sets of all variants. No two sets can be equal.
3. Check that each variant has at most one concept from each context scheme.
4. Build the set of request contexts. Use the concepts that the variants name and all their narrower concepts. Each request context has one concept (or none) from each dimension that the variants use.
5. For each request context, select the variant with the selection rules of Ontology Design Specification Section 11.8. When two variants tie, report a finding with the request context and the two variants.

When the number of combinations is more than P-21, the check stops and asks the owner to reduce the number of concepts or variants. The check does not skip the test.

**V-38. Output variant narrows the tool contract.** The check does these steps for each variant:

1. Get each `sh:path` and `sh:targetClass` of the response shapes. Each path must be a value of `tlv:providesProperty` of the tool. Each target class must be a value of `tlv:providesInstancesOf`, or a subclass of one.
2. Check that the shapes use SHACL Core only.
3. Check that the module references only sub-domain terms (REQ-LOS-2).
4. Compare the default variant with each context variant of the same tool. When the default variant gives a class or property that the context variant does not give, report an advisory finding to the data provider and the data classification owner (REQ-CTX-15).

**REQ-CTXG-1.** A candidate that has an output variant SHALL NOT be released when V-36, V-37, or V-38 fails.

**REQ-CTXG-2.** A change to a released context concept SHALL start an impact analysis (Section 16). The analysis covers the output variants that use the concept and the registered consumers of the concept.

**REQ-CTXG-3.** The pipeline SHALL NOT read or write entitlement data. No check, finding, or release item SHALL use a response shape as proof of an access decision (Ontology Design Specification Section 11.9).

**REQ-CTXG-4.** A check SHALL validate a response shape only with the data of its own variant. The pipeline SHALL NOT add response shapes to the constraint-shape bundle or to a release-wide SHACL run (Ontology Design Specification REQ-CTX-14).

### 12.6 Checks for tool safety, fixtures, and data conformance

**V-26 text scan.** The check reads the tool descriptor and the recorded tool definition of the data provider (the MCP `tools/list` entry or the OpenAPI operation). It reports a finding when a description or parameter text contains instruction-like content: an instruction to the model, a reference to other tools, a request for secrets or credentials, hidden or zero-width characters, or encoded text. The check also computes the digest of the recorded definition and compares it with `tlv:schemaDigest`. The list of patterns is part of the toolkit image and has its own tests. The scan is a guard only. The runtime rules REQ-TLV-9 and REQ-TLV-10 of the Ontology Design Specification are the main controls.

**V-39. Test fixtures stay out of releases.** The check runs on each module candidate and on each release candidate:

1. A release candidate SHALL NOT contain a module whose manifest has `test_only: true`.
2. A release candidate SHALL NOT contain an IRI that starts with `{base}test/`.
3. A production module SHALL NOT have a module prefix that starts with `t-`, and SHALL NOT import a module with `test_only: true`.

The graph loader repeats test 2 on the loaded graphs (GL-17).

**V-40. Ontology and data conformance.** For each tool, the check takes the recorded sample payloads of the provider binding (synthetic values only, GL-15), puts each one in a call envelope with synthetic call values (Ontology Design Specification REQ-TLV-13), and runs the released RML form of the payload mapping. It then tests the result:

1. Each predicate and class is declared in the sub-domain closure and is published.
2. Each literal has the datatype of the property range.
3. Each functional property has at most one value for each subject.
4. After RDFS inference, the domain and range of each property hold.
5. Each triple is inside the tool contract, and inside the variant when the sample names a variant.
6. Each triple is in the named graph of its call. That graph has the PROV-O pattern of Ontology Design Specification REQ-TLV-16, with every value taken from the `call` object of the envelope.
7. The mapping uses only the functions of the template function list (REQ-TLV-14).
8. The result has no `core:asOfDate`. The runtime adds the as-of date of the question (REQ-TLV-15).

The check writes a data profile for the tool: the classes and properties that the samples use, and their value counts. Research on ontology-based query checks found that most false alarms come from disagreement between the ontology and the data. V-40 finds this disagreement before release.

## 13. Conflict and ambiguity detection

### 13.1 Finding types

**Table 13-1. Conflict and ambiguity types**

| Code | Type | Example | Detection | Default severity |
|---|---|---|---|---|
| C-LEX | Label collision | Two classes labelled "Account" | Label index | High |
| C-SYN | Synonym overlap | "Client" is a synonym in one ontology and a preferred label in another | Label and synonym index | Medium |
| C-DUP | Probable duplicate concept | The same concept in two sub-domains | Definition embeddings, structure, mapped data | Medium; High if both published |
| C-DEF | Definition conflict | One term with incompatible definitions across an alignment | Similarity and contradiction scoring, logical tests | High |
| C-LOG | Logical conflict on merge | A class becomes unsatisfiable | Reasoner with explanations | Critical |
| C-STR | Structural conflict | Incompatible ranges or cardinalities on one property | Axiom analysis | High |
| C-EXT | Extension contract violation | A sub-domain adds a superclass to a canonical class | Axiom diff against parents | High |
| C-PAR | Multi-parent conflict | Two canonical parents constrain an inherited property incompatibly | Merged sub-domain analysis | High |
| C-OWN | Ownership conflict | A term classified only under another domain's nodes | Registry and classification rules | High |
| C-TAX | Taxonomy conflict | A crosswalk becomes one-to-many | Hub checks | Medium |
| C-RUL | Rule conflict | Two rules with overlapping scope and periods give different outcomes; drift of a linked artifact; override without a decision | Rule overlap analysis, hash checks | High; Critical for production rules |
| C-SOR | System-of-record conflict | Two providers claim authority for one property and scope | Registry rules | High |
| C-MAP | Mapping conflict | One source field mapped to two meanings | Mapping analysis | High |
| C-XSC | Cross-scope merge gap | Tools of two sub-domains of one canonical ontology provide the same property for the same canonical class, and no claim of canonical scope decides precedence (Ontology Design Specification REQ-LOS-7) | Tool index, registry | Medium |
| C-TLV | Tool binding conflict | Two tools in one sub-domain scope provide the same property with no system-of-record precedence; a tool provides a term outside its bound sub-domains | Tool index, registry | High |
| C-CUE | Retrieval cue conflict | One cue retrieves hints or rules of different domains with different guidance for the same scope | Cue index over the release | Medium; High if a rule is involved |
| C-HNT | Hint conflict | A hint contradicts a rule or a definition; a context gap names a fact that a tool in scope provides; a hint restates a calculation | Rule and tool index, assisted review | High |
| C-ALN | External alignment drift | An aligned term of an external ontology changes | Intake diff | Medium |
| C-CON | Consumer break | A change breaks a template, rule, mapping, tool, or agent test | Contract tests | High; Critical for production agents |
| C-POL | Policy conflict | Missing or inconsistent data classification | Policy rules | High |
| A-POL | Polysemy | "position" (holding or job); "order" (purchase order or sort order); "plan" (care plan or payment plan) | Cross-domain label index, frequency in user questions | Medium |
| A-VAG | Vague definition | Short, circular, or uses undefined terms | Definition rules, assisted review | Low |

### 13.2 Detection flow

```mermaid
flowchart TB
  B["Integration build"] --> L["Lexical: labels,<br/>synonyms, cues"]
  B --> S["Similarity: definitions<br/>and structure"]
  B --> R["Reasoner"]
  B --> A["Axiom analysis"]
  B --> RU["Rule analysis"]
  B --> H["Hint analysis"]
  B --> TI["Tool index"]
  B --> M["Registry rules"]
  B --> X["Mapping analysis"]
  B --> C["Contract tests"]
  L --> F["Findings"]
  S --> F
  R --> F
  A --> F
  RU --> F
  H --> F
  TI --> F
  M --> F
  X --> F
  C --> F
  F --> K{"Known?"}
  K -->|accepted exception| SUP["Suppress, keep in report"]
  K -->|open item| UPD["Update work item"]
  K -->|new| TRI["Triage: type, severity, owners"]
  TRI --> AF{"Auto-fix allowed?"}
  AF -->|yes| PR["Open fix pull request<br/>for owner approval"]
  AF -->|no| WI["Create work item"]
```

### 13.3 Rule overlap analysis

For decision rules, the detector selects the rules that apply to the same class and output, with overlapping effective periods and jurisdictions. It compares the conditions of their rows. It looks for an input combination that gets different outcomes from two rules. When it finds one, and no precedence or override resolves it, it raises C-RUL. The input combination is the evidence. For derivation rules, it flags two rules that derive the same output for the same scope.

### 13.4 Tool and hint analysis

- **Tool index.** The detector builds an index of (sub-domain, provided term, tool) from all provider binding modules. It raises C-TLV, C-SOR, and C-XSC from this index. C-XSC is advisory (REQ-UPG-6). It opens a work item for the primary domain owner, who either approves a claim of canonical scope or accepts that the runtime records an ambiguity when the values differ.
- **Context gap against tools.** For each context gap, the detector looks for a tool in the same scope that provides the missing fact. A match raises C-HNT. Either the gap is no longer true, or the tool binding is wrong.
- **Cue index.** The detector builds an index of retrieval cues to knowledge rules. A cue that retrieves rules of different domains for the same scope raises C-CUE.

### 13.5 Use of AI in detection

AI models help find probable duplicates, definition conflicts, polysemy, contradictions between hints and rules, and candidate crosswalks. They also draft definitions and resolutions.

- AI output is a suggestion. It opens or annotates a work item. It never changes a module.
- Each AI-assisted finding records the model, its version, and the evidence.
- The platform team measures the precision of AI-assisted findings against steward decisions (P-11). A detector below the acceptance threshold is tuned or turned off.

---

# Part E – Workflows

## 14. Governance workflows

### 14.1 Work item types

| Work item | Created by | Owner |
|---|---|---|
| Change request | Consumer, steward, rule owner, data provider | Owner of the target module |
| Rule change request | Rule owner, compliance, consumer | Business rule owner |
| Hint change request | Steward, AI platform lead, runtime feedback | Domain steward |
| Tool binding request | Data provider, product or service owner, sub-domain steward | Data provider |
| Conflict | Detector | Owners of the items involved; council if cross-domain |
| Ambiguity | Detector, runtime feedback | Domain steward |
| Missing tool or input | Runtime feedback (Ontology Design Specification REQ-AGT-4) | Data provider with the sub-domain steward |
| Consumer break | Impact analysis | Changing owner, with the consumer |
| Taxonomy change | Hub ingestion | Taxonomy owner; council if partitioning |
| Intake | External release | Standards governance team |
| Placeholder decision | Implementing agent or author (decision register) | Owner named in the decision register |
| Parameter decision | Tool that fails closed (Section 20.4) | Owner named in the decision register |
| Deprecation | Owner | Owner, with consumers |
| Exception or override | Owner | Council |

### 14.2 Routing and response times

The severity levels, routes, and release effects are part of this design. The response and resolution times are **not** defined here. They are parameter P-06.

| Severity | Route | Acknowledge | Resolve or decide | Release effect |
|---|---|---|---|---|
| Critical | Owners and standards team at once; council chair informed | P-06 | P-06 | Candidate excluded until resolved |
| High | Owners; council if cross-domain | P-06 | Next council session or P-06 | Excluded unless an exception is approved |
| Medium | Domain triage queue | P-06 | P-06 | Listed in release notes |
| Low | Backlog | none | Best effort | None |

Routing uses the governance metadata: the owners of each item, their domains, the primary domain of sub-domains, the product or service owner, the data provider of each tool, and the affected consumers.

### 14.3 Forums

| Forum | Cadence | Output |
|---|---|---|
| Domain triage | P-04 | Accept, assign, escalate |
| Rule and hint review | P-04 | Approved rule and hint changes, effective dates |
| Provider binding review | P-04 | Approved tool descriptors and system-of-record claims |
| Cross-domain working session | P-04 | Proposed resolutions and draft decision records |
| Enterprise Ontology Council | P-03, before each release cut-off | Decisions as ODRs |
| Expedited review | On request; response time P-05 | Decision for Critical items and hotfixes |
| Standards review | P-12 | External intake, standards changes, detector precision, metrics |

The workflow engine builds each forum's agenda from the open items. It sends reminders through the enterprise work-tracking and calendar tools.

### 14.4 Conflict resolution sequence

```mermaid
sequenceDiagram
  autonumber
  participant CD as Detector
  participant WF as Workflow engine
  participant OA as Owner A
  participant OB as Owner B
  participant WS as Working session
  participant EOC as Council
  participant G as Repositories

  CD->>WF: Finding, type, severity, items
  WF->>OA: Work item with due date
  WF->>OB: Work item with due date
  OA->>WF: Analysis and preferred option
  OB->>WF: Analysis and preferred option
  alt Owners agree and the change stays in their modules
    WF->>G: Pull requests with the agreed resolution
  else Disagreement, standards impact, or cross-domain
    WF->>WS: Add to agenda
    WS->>EOC: Proposed resolution and draft ODR
    EOC->>WF: Decision recorded
    WF->>G: Pull requests for owners
  end
  G->>CD: Next build verifies the resolution
  CD->>WF: Close work item
```

### 14.5 Resolution patterns

| Pattern | When | Result |
|---|---|---|
| Merge | Two terms mean the same thing | One survives. The other is deprecated with a replacement link. |
| Promote to canonical | Several sub-domains or domains need the same term, rule type, or hint type | It moves to the canonical ontology. Sub-domain items become subclasses or are deprecated. |
| Promote to standards | Several domains need the same core concept, relationship type, rule kind, or tool pattern | It moves to the core, RTV, CRV, or TLV after council approval. |
| Specialize | One is a narrower case of the other | Add a subclass or subproperty. Clarify definitions. |
| Qualify and rename | Same word, different meanings | Qualified names; shared word as synonym with a scope note; disambiguation entry in the lexicon |
| Split | One term covers two concepts | Two terms. The old term is deprecated. Providers re-map. |
| Align without merge | Related but not the same | SKOS mapping with SSSOM metadata |
| Role instead of type | A "type" is really a role | Party-in-role pattern |
| Re-partition | A statement is in the wrong partition | Move it between the Entity Schema, the Rule Schema, and the rule catalog |
| Rule precedence or override | Overlapping rules | Set `crv:precedence`, or record an approved `crv:overrides` |
| Set source precedence | Two tools provide one property in one scope | Add a system-of-record claim |
| Rebind tool | A tool provides terms outside its sub-domain | Bind the tool to the right sub-domain, or split the tool descriptor |
| Retire gap | A context gap is no longer true | Deprecate the context gap |
| Accept as context-specific | Real, limited difference | Keep both with scope notes. Record an exception with a review date. |

## 15. Ontology Decision Records

Every council decision, every approved override or exception, every placeholder decision, every parameter decision, and every resolution of a High or Critical finding has an ODR. ODRs are stored in `governance/odr/` of the repository (Repository Design Specification). Appendix A gives the template. The decision register (`decisions.md`) links each decided record to its ODR.

**REQ-ODR-1.** A parameter value or placeholder value SHALL enter the governance configuration only through an accepted ODR. The configuration records the ODR number.

## 16. Impact analysis

The registry keeps a dependency graph of every consumer of every governed item:

- modules that import or specialize them;
- rule types, rule instances, and hints that use them as inputs, outputs, or retrieval routes;
- tool descriptors that provide them, and tools whose inputs depend on them;
- output variants that use a context concept, or that give a property;
- mappings, provider profiles, and system-of-record claims;
- runtime templates, intents, golden queries, and agent configurations;
- data products and reports.

For each change, the analyzer:

1. finds the direct and transitive consumers;
2. runs their contract tests on the candidate build;
3. classifies the blast radius as none, internal, cross-domain, or production;
4. notifies the owners with the diff and the planned release;
5. raises C-CON when a test fails.

A MAJOR change that affects a production AI agent needs the consumer's confirmation or a deprecation path before release.

---

# Part F – Platform

## 17. Platform components

```mermaid
flowchart LR
  subgraph AUTH["Authoring"]
    ED["Ontology editor"]
    FORM["Forms and spreadsheet templates<br/>for terms, rules, hints, tools"]
    DMNM["DMN modeler"]
  end
  subgraph SRCS["Taxonomy sources"]
    EA["Enterprise architecture tool"]
    DC["Data catalog"]
    SS["Spreadsheets"]
    XS["External standards"]
  end
  subgraph GIT["Repositories"]
    RSTD["standards"]
    RDOM["domains and sub-domains"]
    RPROD["product domains and provider bindings"]
    RTAX["taxonomy hub"]
    RGOV["governance"]
  end
  subgraph PIPE["Pipelines"]
    IMG["Toolkit image"]
    MCI["Module pipelines"]
    ECI["Integration pipeline"]
  end
  subgraph SVC["Platform services"]
    HUB["Taxonomy hub service"]
    REG["Registry"]
    GEN["Generators"]
    DET["Detector"]
    IMP["Impact analyzer"]
    WFE["Workflow engine"]
    TS[("Integration triple store")]
    PUB["Release publisher"]
    CFG["Governance configuration"]
  end
  subgraph OUT["Consumption"]
    DOCS["Documentation portal"]
    LEX["Lexicon and agent views"]
    RCAT["Rule and hint catalog API"]
    TCAT["Tool catalog API"]
    BUN["Runtime release bundle"]
  end
  AUTH --> GIT
  SRCS --> HUB
  HUB --> RTAX
  GIT --> MCI
  MCI --> IMG
  MCI --> GEN
  MCI --> REG
  REG --> ECI
  ECI --> TS
  ECI --> DET
  ECI --> IMP
  DET --> WFE
  IMP --> WFE
  CFG --> MCI
  CFG --> ECI
  CFG --> WFE
  ECI --> PUB
  PUB --> DOCS
  PUB --> LEX
  PUB --> RCAT
  PUB --> TCAT
  PUB --> BUN
```

Section 25 assigns each component to the common tooling layer: a standalone tool of the bootstrap-build template, or a workflow that needs enterprise systems through an adapter.

**Table 17-1. Components**

| Component | Purpose |
|---|---|
| Authoring tools | Ontology editor for engineers. Forms and spreadsheet templates for stewards, rule owners, and data providers; the pipeline converts them to RDF. DMN modeler for linked multi-table decisions. |
| Taxonomy hub service | Adapters, SKOS normalization, validation, diff, crosswalk maintenance |
| Registry | Governance metadata (Section 19): modules, versions, owners, partitions, parents, product-domain views, provider-binding locations and sub-domain scopes, rule owners, tool descriptors, consumers, subscriptions |
| Generators | Generate SHACL, DMN, formula contracts, and transition tables from rule instances. Versioned and tested like code. |
| Detector, impact analyzer, workflow engine | Sections 13 to 16. The workflow engine uses the enterprise work-tracking tool. |
| Governance configuration | The versioned parameter values and placeholder decisions, each with its ODR (Section 20.4) |
| Release publisher | Assembles, checks the consistency of, signs, and publishes enterprise releases |
| Documentation portal | Generated pages for every term, rule, hint, tool, and taxonomy node, with owner, maturity, history, mappings, and consumers |
| Lexicon and agent views | Labels, synonyms, retrieval cues, disambiguation, guidance, and consumer views |
| Rule and hint catalog API | Read-only lookup of rule instances and hints by class, output, retrieval route, effective date, and jurisdiction |
| Tool catalog API | Read-only lookup of tool descriptors by provided class or property, sub-domain scope, and product domain |

## 18. Repositories and access

### 18.1 Repositories

The repository model is decided (Q10): one monorepository, `{enterprise-repository}`, with folder-level code owners. The Repository Design Specification defines its layout: `source/` for the governance tools and `semantic-model/` for the ontology content. The `semantic-model/` folder separates `shared/` content from `federated/` content. The names `onto-*` in the table are logical areas of the enterprise ontology. They are not separate repositories in the default model. The table gives the folder of each area.

| Logical area | Folder in the repository | Owner | Content |
|---|---|---|---|
| `onto-standards` | `semantic-model/shared/ontologies/` | Standards governance team | Core, RTV, CRV, TLV, `ent`, extraction modules, alignment modules, meta-shapes, function library, templates |
| `onto-taxonomy-hub` | `semantic-model/shared/taxonomies/` | Platform team with taxonomy owners | Taxonomy versions, partition overlay, crosswalks, mappings, adapter configuration |
| `onto-domain-{domain}` | `semantic-model/federated/domains/{domain}/canonical/` | Domain owner | Canonical ontologies, rule catalogs, hint catalogs, ontology tests |
| `onto-subdomain-{name}` | `semantic-model/federated/domains/{domain}/subdomains/{subdomain}/` | Sub-domain steward | Sub-domain ontologies, rule catalogs, and tests. A sub-domain that needs separate access control MAY move to its own repository. |
| `onto-product-{product}` | `semantic-model/federated/product-domains/{product-domain}/` | Product or service owner | Product-domain view, intent profiles, product- or service-specific provider binding modules, and tests. Each binding references its approved sub-domain scope or scopes. |
| `onto-governance` | `source/`, `governance/`, and `docs/` | Council and platform team | Governance tools and check catalog (`source/`); governance configuration and ODRs (`governance/`); decision register and council minutes (`docs/`) |
| `onto-release` | `build/` | Platform team | Release manifests and notes (generated). Do not commit generated content unless the release process requires it. |

In the monorepository, folder-level code owners and path-based pipeline rules replace the access boundary of a separate repository (Section 18.2). If Q10 decides on a polyrepository model, each logical area becomes one repository and the paths stay the same inside it. The module ownership and dependency rules do not change.

The Ontology Design Specification (Section 22) gives the logical folder layout. A product-domain view may compose modules from several domain repositories. A product-domain folder does not change module ownership or ontology scope.

### 18.2 Access control

- Code owners match registry owners: domain owners and stewards for `entity-schema/` and `rule-schema/`; business rule owners for their files in `rule-catalog/rules/`; domain stewards for `rule-catalog/hints/`; product or service owners for product-domain views and their integration contracts; data providers for provider binding content; sub-domain stewards approve the declared binding scope.
- The standards repository needs two standards-team approvals. A MAJOR change also needs a recorded council decision.
- The pipeline checks that each approver is a registered owner of every changed item.

## 19. Governance metadata model

### 19.1 Overview

**Purpose.** The governance metadata model is the data model of the registry (Section 17). It records facts *about* the ontology and its content. It does not define business meaning. The ontology answers "what does this term mean?" The governance metadata answers "who owns it, which version is it, what depends on it, and what was decided about it?"

**Registry product (Q11).** The registry is a dedicated service. It is synchronized with the enterprise data catalog. It does not extend the data catalog.

**Why it is needed.** The checks, the detectors, the workflows, and the release publisher all need the same facts. Without one model, each tool would keep its own list of owners, versions, and consumers, and the lists would differ. The model gives them one shared source.

**What it holds.** The model has three groups of entities.

| Group | Entities in the diagram | Source of the data | In the enterprise ontology? |
|---|---|---|---|
| Indexed from ontology content | Ontology, Partition, Term, RuleType, RuleInstance, HintInstance, ExecutableArtifact, ToolDescriptor, Mapping, SorClaim, Taxonomy, TaxonomyNode | The pipeline reads module manifests, `ent:` annotations, TLV descriptors, and rule catalogs when a candidate registers | Yes. The content is ontology content. The registry holds an index of it, not a second copy of the meaning. |
| Ownership and structure | Domain, ProductDomain, DataProvider | Identity and access, the partitioning taxonomy, and approved owner records | Partly. Owners appear as `ent:owner` and `ent:steward` annotations. Groups and approvals stay in the registry. |
| Governance only | Consumer, Finding, Decision, Parameter, Release | Registrations, checks, workflows, ODRs, and the release publisher | No. These records never enter the ontology as logical axioms. |

**How it contributes to the process**

```mermaid
flowchart LR
  SRC["Module manifests,<br/>ent: annotations,<br/>TLV descriptors"] -->|"register candidate"| REG[("Registry<br/>(governance metadata)")]
  IAM["Identity and access"] --> REG
  REG --> CHK["Checks and detector<br/>V-03, V-12, V-24, V-25,<br/>C-OWN, C-SOR, C-TLV"]
  REG --> IMP["Impact analysis<br/>(Section 16)"]
  REG --> WF["Workflow routing<br/>and CODEOWNERS"]
  REG --> PUB["Release publisher"]
  REG --> DOC["Documentation portal"]
  CHK -->|"findings"| REG
  WF -->|"decisions (ODRs)"| REG
  PUB -->|"release record"| REG
  PUB -->|"meta graph<br/>(Appendix F)"| KG[("Knowledge graph")]
```

| Process step | How it uses the metadata |
|---|---|
| Pull request | Finds the owner and approvers of each changed item. Generates CODEOWNERS rules. |
| Module and enterprise checks | Look up namespace ownership (V-03), parents and depth (V-12), maturity (V-24), and line of sight from product-domain bindings to sub-domain scopes (V-25). |
| Conflict detection | Compares owners, system-of-record claims, and tool bindings across modules (C-OWN, C-SOR, C-TLV). |
| Impact analysis | Walks the consumer links to find what breaks when an item changes (Section 16). |
| Workflows | Routes each finding to the right owners and links the resulting ODR to the item. |
| Configuration | Records each decided parameter and placeholder with the ODR that decided it, and lists those that are not decided. |
| Release | Records which partitions and taxonomies each release includes. Supplies the `meta` graph (owner, version, maturity, provenance) that the graph builder loads (Appendix F). |
| Documentation | Gives the documentation portal the owner, consumers, and version history of each item. |

**Role in the enterprise ontology.** The registry is not part of the ontology and it does not change meaning. It supports the ontology in three ways:

1. **It governs it.** It records who may change each item and what decisions apply.
2. **It indexes it.** It answers questions across modules that no single module can answer, for example "which tools provide this property?"
3. **It describes it at runtime.** A subset (owner, steward, version, maturity, and provenance) loads into the knowledge graph as the `meta` graph. Agents and tools use it to see where a term comes from. The `meta` graph is separate from the `tbox` graphs and takes no part in reasoning (Appendix F, Section F.7).

Consumers, findings, decisions, parameters, and releases stay in the registry only.

**Rules**

**REQ-GM-1.** Meaning SHALL be defined only in ontology modules. The registry SHALL NOT hold a definition of a term that differs from its module.

**REQ-GM-2.** Each governance field SHALL have one authoritative source (Table 19-1). The registry and every other copy SHALL take the value from that source only. When a copy differs from its source, the pipeline SHALL raise a finding that the copy is stale. It SHALL NOT choose a value silently, and it SHALL NOT change the source to match a copy.

**Table 19-1. Authoritative source of each governance field**

| Field | Authoritative source | Copies (checked, never edited by hand) |
|---|---|---|
| Owner and steward of a module | The module manifest (`owner`, `steward`). Each value SHALL resolve to a person or group of the identity source (`governance/owners.yaml` in the reference adapter). | `ent:owner` in the ontology header; the registry; the code owner file |
| Owner of a term, tool descriptor, or output variant | `ent:owner` on the resource in its module. When it is absent, the owner of the module. | The registry; the `meta` graph |
| Version of a module | The module manifest (`version`) | `owl:versionInfo` and `owl:versionIRI` in the Turtle file; the registry |
| Maturity of a module or partition | The module manifest (`maturity`) | The registry; the `meta` graph |
| Maturity of a term | `ent:maturity` on the term in its module | The registry; the `meta` graph |
| Members of a group and the roles of a person | The identity source, through the identity adapter (Table 25-4) | The registry |
| Decision outcomes, parameters, and placeholders | The decision file (`governance/decisions.yaml`) with its ODRs | The generated configuration; the registry |
| Consumers of a term or tool | The product-domain views, and the consumer registrations (`registries/consumers.yaml`) | The registry |
| Findings | The latest pipeline run that produced them | The registry |
| Releases | The release manifests | The registry; the `meta` graph |

**REQ-GM-3.** The registry SHALL be rebuildable from the repositories, the identity source, and the decision records. A registry record that cannot be rebuilt SHALL name its source.

**How an implementing agent uses this section.** Build the registry schema from the diagram in WP-G1. Then do the key queries below on test data. Each key query is an acceptance test for the registry.

### 19.2 Model and key queries

```mermaid
classDiagram
  class Taxonomy {
    +iri
    +role
    +version
  }
  class TaxonomyNode {
    +iri
    +level
  }
  class Domain {
    +id
    +owner
  }
  class ProductDomain {
    +id
    +owner
  }
  class Ontology {
    +iri
    +kind
    +depth
    +primaryDomain
  }
  class Partition {
    +kind
    +version
    +maturity
  }
  class Term {
    +iri
    +visibility
    +maturity
  }
  class RuleType {
    +iri
    +crvKind
  }
  class RuleInstance {
    +iri
    +effectiveFrom
    +effectiveTo
    +maturity
  }
  class HintInstance {
    +iri
    +crvKind
    +appliesAlways
  }
  class ExecutableArtifact {
    +engine
    +bindingMode
    +hash
  }
  class DataProvider
  class ToolDescriptor {
    +toolName
    +toolVersion
    +maturity
  }
  class Mapping
  class SorClaim {
    +scope
    +precedence
  }
  class Consumer
  class Finding {
    +code
    +severity
  }
  class Decision {
    +odrId
  }
  class Parameter {
    +id
    +value
  }
  class Release {
    +id
  }

  Taxonomy "1" --> "*" TaxonomyNode : contains
  TaxonomyNode --> Domain : partitions
  Domain "1" --> "*" Ontology : owns
  ProductDomain "*" --> "*" Ontology : consumes published terms
  Ontology --> Ontology : extends
  Ontology "1" --> "*" Partition : hasPartition
  Partition "1" --> "*" Term : defines
  Partition "1" --> "*" RuleType : defines
  RuleType "1" --> "*" RuleInstance : typeOf
  RuleType "1" --> "*" HintInstance : typeOf
  RuleInstance "1" --> "1..*" ExecutableArtifact : implementedBy
  Term --> TaxonomyNode : classifiedUnder
  DataProvider "1" --> "*" ToolDescriptor : publishes
  DataProvider "1" --> "*" Mapping : maintains
  DataProvider "1" --> "*" SorClaim : asserts
  ProductDomain "1" --> "*" ToolDescriptor : groups binding modules
  ToolDescriptor --> Ontology : boundToSubdomain
  ToolDescriptor "*" --> "*" Term : provides
  ToolDescriptor --> Mapping : hasPayloadMapping
  HintInstance "*" --> "*" Term : retrievalRoute
  Consumer "*" --> "*" Term : uses
  Consumer "*" --> "*" ToolDescriptor : uses
  Finding --> Decision : decidedBy
  Parameter --> Decision : decidedBy
  Release "1" --> "*" Partition : includes
  Release "1" --> "*" Taxonomy : includes
```

**Key queries**

- Who owns this item, and who approves a change?
- Which rules and hints use this property as an input or a retrieval route, and which are in effect on a given date?
- Which tools provide this class in this sub-domain scope, and which source has precedence?
- Which product-domain views use this term, and which sub-domain scopes do their provider bindings use?
- Which tools depend on the output of this tool?
- Which sub-domains extend this canonical ontology, and with which secondary parents?
- Which partitioning nodes have no covering canonical ontology?
- Which consumers break if this item changes?
- Which parameters and placeholders are not decided?

## 20. Integrations and configuration

### 20.1 Enterprise integrations

Each integration goes through an adapter of the common tooling layer (Table 25-4). The bootstrap-build template ships a file-based reference adapter for each one.

| System | Integration |
|---|---|
| Enterprise work-tracking tool | The workflow engine creates, updates, and closes work items. |
| Calendar and messaging | Forum agendas, reminders, release notes |
| Identity and access | Roles from enterprise groups |
| Enterprise architecture tool, data catalog | Taxonomy sources; the business glossary is published back to the data catalog |
| API catalog and MCP server registry | Tool descriptors link to registered APIs and MCP servers (Ontology Design Specification PH-14). The pipeline checks that each referenced endpoint or server is registered. The product or provider owner owns the link between a tool descriptor and the registry entry. The AI platform team owns the registries and the automated link checks. Security reviews each new authorization scope (Q15). |
| Security policy service | Authorization scopes referenced by tool descriptors; linked policy rule code |
| Runtime semantic platform | Enterprise releases feed the runtime bundle; runtime feedback returns as work items |

### 20.2 Runtime feedback

The runtime sends these signals to the workflow engine. Each creates or updates a work item for the owner.

| Signal | Owner |
|---|---|
| Ambiguous word or frequent clarification | Domain steward |
| No tool in scope for a needed class | Data provider, product or service owner, and sub-domain steward |
| Required tool input not available | Data provider |
| Formula did not run because an input was missing | Business rule owner and data provider |
| Context gap stated often | Domain owner (candidate for a new tool or property) |
| "Misinterpreted" feedback | Domain steward |

### 20.3 Documentation

The documentation portal is generated from the release. Each page shows the definition, owner, maturity, version history, classification, mappings, tools that provide the term, rules and hints that use it, and registered consumers.

### 20.4 Governance configuration

**REQ-CFG-1.** The enterprise decision file `governance/decisions.yaml` SHALL be the source of truth for every enterprise decision outcome: questions, parameters, and placeholders (D-34, Appendix G). The tools read the parameter and placeholder values from `governance/config/governance-parameters.yaml` (Appendix E). `onto-gov config build` generates this file from the decision file. Do not edit the generated file.

**REQ-CFG-2.** Each value SHALL refer to the ODR that decided it.

**REQ-CFG-3.** A tool that needs a value that is not decided SHALL fail closed: it stops, reports the missing parameter, and opens a parameter decision work item. It SHALL NOT use a default value that is not in the configuration.

**REQ-CFG-4.** A tool SHALL read a parameter only when the step that needs it runs. A tool SHALL NOT stop at start because a parameter of another step is undecided. This lets Phase 0 run while most parameters are undecided.

**REQ-CFG-5.** P-20 (test time budgets) is the one exception to the stop of REQ-CFG-3. When P-20 has no outcome, a tool runs without its own time limit, the time limit of the job that runs the pipeline applies (if any), and the report states that the budget is undecided. A time limit only stops work. It does not change a result, so running without it is safe. The template CI and the reference fixture therefore run before any enterprise decision. Every other undecided parameter still stops the step that needs it.

### 20.5 Use-case register and maturity self-assessment

Industry guidance for enterprise knowledge graphs starts each increment from a named business use case. The ontology grows by use cases, not by a complete model of the enterprise.

**REQ-UC-1.** The registry SHALL hold a use-case register. Each entry has a name, a business owner, the competency questions that prove it, the product-domain views and sub-domains that it uses, and its status. The owner of the register is open (Q17).

**REQ-UC-2.** A new canonical module or sub-domain SHALL name at least one use case in the register.

**REQ-UC-3.** The council SHOULD do a maturity self-assessment against an industry maturity model for enterprise knowledge graphs (for example, the EKGF EKG/MM) at the end of each roadmap phase. The result is a record for the council. It is not a release gate.

### 20.6 Lineage evidence for risk and regulatory reporting

**REQ-LIN-1.** When an answer feeds risk or regulatory reporting (Q18), the audit record SHALL let a reviewer trace each fact to its source: the tool call, the system of record, the payload mapping version, the as-of time, the rule instance and executable version, and the enterprise release. Industry principles ask for this traceability, for example BCBS 239 in banking (see the [financial-services domain pack](./domains/financial-services/fs-domain-spec.md), Section 7). The runtime platform defines the record.

---

# Part G – Implementation guide

## 21. Build order

The work packages of this document (WP-G) build the governance tools. The work packages of the Ontology Design Specification (WP-O) build the ontology content. The diagram shows the dependencies between them.

```mermaid
flowchart LR
  G1["WP-G1<br/>Repositories, registry,<br/>configuration"] --> G2["WP-G2<br/>Toolkit image"]
  G2 --> G3["WP-G3<br/>Module pipeline"]
  G3 --> G4["WP-G4<br/>Tool, hint, formula checks"]
  G3 --> G5["WP-G5<br/>Generators"]
  G3 --> G14["WP-G14<br/>Test framework"]
  G5 -.->|rule executor| G14
  G5 --> G15["WP-G15<br/>Authoring converters"]
  G14 --> G6
  G1 --> G10["WP-G10<br/>Taxonomy hub"]
  G4 --> G6["WP-G6<br/>Integration pipeline"]
  G5 --> G6
  G10 --> G6
  G6 --> G7["WP-G7<br/>Detector"]
  G6 --> G8["WP-G8<br/>Impact analyzer"]
  G7 --> G9["WP-G9<br/>Workflow integration"]
  G8 --> G9
  G6 --> G13["WP-G13<br/>Graph build and load"]
  G13 --> G11["WP-G11<br/>Release publisher,<br/>agent views, APIs"]
  G11 --> G12["WP-G12<br/>Documentation portal"]
  G1 --> O1["WP-O1"]
  O1 --> O2["WP-O2"]
  G3 --> O2
  O2 --> O3["WP-O3"]
  G10 --> O4["WP-O4"]
  O2 --> O8["WP-O8<br/>Reference fixture"]
  G4 -.->|"accepted on"| O8
  O4 --> O5["WP-O5"]
  O5 --> O6["WP-O6"]
  G4 --> O6
  O6 --> O7["WP-O7"]
  G5 --> O7
```

## 22. Work packages

**Table 22-1. Tracks of the governance work packages.** "Template" is the standalone part that Track A builds into bootstrap-build. "Adapter" is the part that needs an enterprise system; the template ships a file-based reference adapter, and the enterprise connects its own system in Track B.

| Work package | Template (Track A) | Adapter (Track B) |
|---|---|---|
| WP-G1 Repositories, registry, configuration | Repository layout, file-based registry, decision file, configuration, `onto-gov` | Identity (owners), source control |
| WP-G2 Toolkit image | Container image with pinned tools (D-35) | none |
| WP-G3 Module pipeline | `onto-check` module checks, `onto-diff`, the `pr` pipeline of `scripts/ci-run` | Source control (pull request comments, approvals) |
| WP-G4 Tool, hint, and formula checks | `onto-check`, `onto-map` | Tool registry, policy service (endpoint and scope checks) |
| WP-G5 Generators | `onto-gen` | none |
| WP-G6 Integration pipeline | `onto-check integration`, the `integration` pipeline of `scripts/ci-run` | none |
| WP-G7 Detector | `onto-detect` deterministic rules | LLM service (AI-assisted findings) |
| WP-G8 Impact analyzer | `onto-impact` | none |
| WP-G9 Workflow integration | File-based work items and notifications | Work tracking, messaging, calendar |
| WP-G10 Taxonomy hub | `onto-tax` file ingest and validation | Taxonomy sources, data catalog |
| WP-G11 Release publisher | `onto-release` bundle and agent views | Artifact store, signing service, catalog APIs hosting |
| WP-G12 Documentation portal | `onto-docs` static site | Portal hosting |
| WP-G13 Graph build and load | `onto-graph` with an embedded store | Enterprise triple store (P-17) |
| WP-G14 Test framework | `onto-test` | none |
| WP-G15 Authoring converters | `onto-convert` | none |


Each work package gives the dependencies, inputs, steps, outputs, and acceptance criteria. An implementing agent does them in the order of Section 21.

### WP-G1 Repositories, registry, and governance configuration

| Item | Content |
|---|---|
| Depends on | Enterprise source control, identity groups, and the CI wrapper of the enterprise when it uses a CI service (Q21) |
| Inputs | Sections 18, 19, 20.4; Appendix E |
| Steps | 1. Create the template repository layout of the Repository Design Specification. 2. Create the registry schema from the metadata model of Section 19, including product-domain views and provider-binding locations and scopes. 3. Load the owners and groups from identity and access. 4. Create the governance configuration file from Appendix E with every parameter marked `undecided`. 5. Add CODEOWNERS rules generated from the registry. |
| Outputs | Repositories or logical areas, registry, configuration file |
| Acceptance | The registry answers the key queries of Section 19 on test data, including the product-to-binding-to-sub-domain links. A tool that reads an undecided parameter fails closed (REQ-CFG-3). |

### WP-G2 Toolkit image

| Item | Content |
|---|---|
| Depends on | WP-G1 |
| Inputs | Section 11 |
| Steps | 1. Select the tools for each capability of Section 11. 2. Build the image with pinned versions, and the JVM runner of Appendix I. 3. Add a test suite that runs each tool on sample input. 4. Publish the image with a version. |
| Outputs | Versioned toolkit image |
| Acceptance | All tool tests pass. The image version is recorded in the pipeline templates. |

### WP-G3 Module pipeline

| Item | Content |
|---|---|
| Depends on | WP-G2 |
| Inputs | Section 10 stages; Table 12-1; Appendices B and D |
| Steps | 1. Create a pipeline template with the stages of Section 10. 2. Implement V-01 to V-09, V-12, V-15, V-16, V-18, and V-30. 3. Build the closure builder with the EL closure and the full closure (Ontology Design Specification REQ-PROF-5). Implement V-13 at module level with the OWL 2 EL profile test of Section 12.2, V-14 on the full closure, V-41, and V-42. The closure builder applies the datatype transformation of Ontology Design Specification REQ-DT-3. 4. Implement V-26 with the TLV shape, the digest compare, and the text scan (Section 12.6). 5. Implement V-39. 6. Post the semantic diff and results as a pull request comment. 7. Check that approvers are registered owners. 8. Register the candidate version on merge. |
| Outputs | Module pipeline template used by every module repository |
| Acceptance | Each check fails on a prepared invalid module and passes on the valid version. Prepared defects include: an inconsistent module; a module outside OWL 2 EL that the fast profile would pass; a characteristics part with a subclass axiom; a data property with a datatype outside the OWL 2 datatype map and Table 13-1; a module with `xsd:date` ranges and literals that a full reasoner must accept; a tool descriptor with no schema digest; a recorded tool definition with a different digest; a description with an instruction to the model; a production module that imports a `test_only` module. |

### WP-G4 Tool, hint, and formula checks

| Item | Content |
|---|---|
| Depends on | WP-G3. The fixture of Ontology Design Specification WP-O8 is the acceptance data: the fixture acceptance of this work package runs in Stage A5, after WP-O8. |
| Inputs | Ontology Design Specification Sections 10, 11, 16.6; Table 12-1; Appendix D |
| Steps | 1. Implement V-25 and V-27 with the tool index (Section 13.4). 2. Implement V-40 with the payload mapping runner (Section 12.6). 3. Implement V-28 for retrieval routes. 4. Implement V-29 with the expression parser and the function library. 5. Build the retrieval test runner and implement V-31. 6. Add payload mapping tests: each mapping runs on sample payloads and produces only provided terms, with provenance. 7. Implement V-37 and V-38 (Section 12.5) with the tool index. 8. Add the registry list of variant property classifications for V-23. |
| Outputs | Checks V-25, V-27 to V-29, V-31, V-37, V-38, and V-40; payload mapping test step |
| Acceptance | The fixture passes. Prepared defects fail: a tool with an unresolvable input, a dependency cycle, a product-domain binding with no approved sub-domain scope, a tool that provides a canonical term with no sub-domain, a hint with no route, a formula with a literal constant, a tool with two variants that tie for one request context, a variant that gives a property outside the tool contract, a sample payload with a literal of the wrong datatype, a sample payload with two values of a functional property. |

### WP-G5 Generators

| Item | Content |
|---|---|
| Depends on | WP-G3; the function library of the template (Ontology Design Specification Appendix H.1) |
| Inputs | Ontology Design Specification Section 17.3 |
| Steps | 1. Build the SHACL generator for constraint rules. 2. Build the formula contract generator for derivation rules, with operand scopes and ordered outputs. 3. Build the DMN generator for single-table decision rules. 4. Build the transition table generator. 5. Record the generator version, rule instance version, and content hash in each artifact. 6. Implement V-10 and V-11. |
| Outputs | Generators and their tests |
| Acceptance | The fixture rules generate artifacts that pass their test cases. A hand edit of a generated artifact fails V-11. |

### WP-G6 Integration pipeline

| Item | Content |
|---|---|
| Depends on | WP-G4, WP-G5, WP-G10 |
| Inputs | Sections 9.2, 12 |
| Steps | 1. Build the integration build that merges all candidates into the integration triple store. Use the graph build and load design of Appendix F. 2. Run V-13, V-14, V-17, V-19 to V-24 at enterprise level. 3. Exclude candidates with blocking findings and rebuild. 4. Check the consistency of the remaining set (REQ-REL-1). |
| Outputs | Integration pipeline |
| Acceptance | A candidate with a Critical finding is excluded, and the previous version stays. The fixture passes at enterprise level. |

### WP-G7 Detector

| Item | Content |
|---|---|
| Depends on | WP-G6 |
| Inputs | Section 13 |
| Steps | 1. Build the label, synonym, and cue indexes. 2. Implement the rule overlap analysis. 3. Implement the tool index and the hint analysis. 4. Add assisted detection for duplicates, definitions, and polysemy, with model and evidence recorded. 5. Classify each finding by type and severity. 6. Match findings to known items and accepted exceptions. |
| Outputs | Detector service |
| Acceptance | Each finding type of Table 13-1 is raised by a prepared test case. |

### WP-G8 Impact analyzer

| Item | Content |
|---|---|
| Depends on | WP-G6 |
| Inputs | Section 16 |
| Steps | 1. Build the dependency graph from the registry, including tool dependencies and retrieval routes. 2. Run consumer contract tests on the candidate build. 3. Classify the blast radius. 4. Raise C-CON for failed tests. |
| Outputs | Impact analyzer |
| Acceptance | A MAJOR change to a term used by a production consumer and a tool descriptor is reported with both consumers. |

### WP-G9 Workflow integration

| Item | Content |
|---|---|
| Depends on | WP-G7, WP-G8 |
| Inputs | Sections 14, 15, 20.2 |
| Steps | 1. Create work item types in the enterprise work-tracking tool. 2. Route by severity and ownership. 3. Read due dates from P-06; fail closed if undecided. 4. Build forum agendas. 5. Accept runtime feedback signals. 6. Store ODRs from the template of Appendix A. |
| Outputs | Workflow engine integration |
| Acceptance | A finding creates a work item for the correct owners. A council decision creates an ODR and pull requests. |

### WP-G10 Taxonomy hub service

| Item | Content |
|---|---|
| Depends on | WP-G1 |
| Inputs | Ontology Design Specification Section 14; Section 9.1 |
| Steps | 1. Build adapters for the first source formats. 2. Normalize to SKOS with stable IRIs from source identifiers. 3. Validate, diff, and maintain crosswalks. 4. Keep removed nodes as deprecated concepts. 5. Implement V-19. 6. Register the context schemes and implement V-36. |
| Outputs | Hub service and adapters |
| Acceptance | A renamed source node keeps its IRI. A removed node with classified terms raises a High finding. |

### WP-G11 Release publisher, agent views, and catalog APIs

| Item | Content |
|---|---|
| Depends on | WP-G6, WP-G13 |
| Inputs | Section 9; Ontology Design Specification Section 19; Appendix F |
| Steps | 1. Assemble the release contents of Section 9.3. Run V-39 on the release candidate. 2. Apply the maturity filter. 3. Build the agent views: OWL 2 RL projection, rule and hint catalog views, tool descriptor view, product-domain views, and lexicon. 4. Sign and publish. 5. Expose the rule and hint catalog API and the tool catalog API. |
| Outputs | Signed releases, agent views, APIs |
| Acceptance | The runtime bundle built from a release contains only Release-maturity content and no fixture content. Product-domain views reference only included published modules and pass consumer contract tests. The tool catalog API returns the tools for a class, sub-domain, and product domain. |

### WP-G12 Documentation portal

| Item | Content |
|---|---|
| Depends on | WP-G11 |
| Inputs | Section 20.3 |
| Steps | 1. Generate a page per governed item from the release and the registry. 2. Show consumers, tools, rules, and hints for each term. 3. Publish on each release. |
| Outputs | Documentation portal |
| Acceptance | Every Release-maturity item in the fixture has a page with an owner and a version history. |

### WP-G14 Test framework

| Item | Content |
|---|---|
| Depends on | WP-G3; WP-G5 for the `rule` executor and V-10 |
| Inputs | Test Design Specification; Sections 11 and 12 |
| Steps | The ten steps of Test Design Specification Section 19. The `rule` executor (step 6) starts after WP-G5. It runs the generated artifacts of Ontology Appendices H.2 and H.3 through the JVM runner. |
| Outputs | `onto-test` runner, manifest schema, reports, checks V-32 to V-35 |
| Acceptance | All tests of Test Design Specification Section 18 pass. The reference fixture has a test for each test kind. |

### WP-G15 Authoring converters

| Item | Content |
|---|---|
| Depends on | WP-G3; WP-G5 for rule instances |
| Inputs | Section 17 (authoring tools, Q6); Ontology Design Specification Sections 10, 11, and 17 |
| Steps | 1. Define form and spreadsheet templates for terms, rule instances with parameters and effective dates, reasoning hints, tool descriptors, and system-of-record claims. 2. Build the converters from these templates to CRV, TLV, and `ent` Turtle. 3. Make the conversion deterministic, so that a changed cell gives a small Turtle difference. 4. Render each pull request in readable form for business reviewers: the changed terms, rules, parameters, and effective dates as tables. 5. Run the module pipeline on the converted output. |
| Outputs | Templates, converters, and the pull request rendering |
| Acceptance | A rule owner changes a parameter and an effective date in a spreadsheet. The converter gives the Turtle change, the pipeline passes, and the reviewer sees the change as a table. A malformed sheet fails with a message that names the cell. |

### WP-G13 Graph build and load

| Item | Content |
|---|---|
| Depends on | WP-G6 |
| Inputs | Appendix F; Ontology Design Specification Sections 5, 14, and 19 |
| Steps | 1. Build the graph builder CLI and the graph manifest of Appendix F. 2. Build the SSSOM-to-RDF conversion step. 3. Build the graph loader for the approved triple store (P-17). 4. Build the load checks of Section F.9, including GL-17. 5. Build the query pack of Section F.8. 6. Run the acceptance tests of Section F.12 on the end-to-end fixture. |
| Outputs | `onto-graph` CLI, graph manifest schema, loader, query pack, graph snapshot in the release |
| Acceptance | All tests of Section F.12 pass. A graph built twice from the same release is identical. |

---

# Part H – Measures, plan, and open items

## 23. Metrics, roadmap, and risks

### 23.1 Metrics

No target in this section is a commitment. Targets marked "enforced" follow from blocking checks: a release cannot pass without them. All other targets are parameter P-13. The council sets them after a baseline period.

| Area | Metric | Target |
|---|---|---|
| Quality | Release items with all required annotations | 100 percent, enforced by V-02 |
| Quality | Competency questions passing | 100 percent per release, enforced by V-17 |
| Rules | Release rule instances with passing tests and recorded authority | 100 percent, enforced by V-09 and V-10 |
| Rules | Rules with GENERATED executables | P-13 |
| Hints | Release hints with passing retrieval tests | 100 percent, enforced by V-31 |
| Tools | Release tool descriptors with resolvable inputs | 100 percent, enforced by V-27 |
| Tools | Release tool descriptors whose recorded samples conform to the ontology | 100 percent, enforced by V-40 |
| Runtime | Catch rate and false-alarm rate of each OBQC rule on recorded questions | Measured before the rule blocks; thresholds are P-22 |
| Tools | Release canonical terms provided by at least one tool | P-13 |
| Structure | Partitioning nodes in scope covered by a canonical ontology | 100 percent, enforced by V-19 |
| Conflicts | Median time to resolve a High finding | P-13 (see also P-06) |
| Flow | Lead time from merge to enterprise release | P-13 |
| Consumers | Production consumer breaks caused by a release | P-13 |
| Detection | Precision of AI-assisted findings | P-11 |
| Runtime | Clarifications caused by ontology ambiguity; missing-tool and missing-input signals | Tracked per domain |

### 23.2 Roadmap

The work has two tracks (D-33). **Track A** builds the bootstrap-build template once ([bootstrap build plan](./bootstrap-build-plan.md)). **Track B** is the work of each enterprise with the template, phase by phase ([adopter phase guide](./adopter-phase-guide.md)). The distribution ships Track A and the Phase 0 build of each domain pack. Phase 1 and later phases are specific to each enterprise. This document does not define durations. Program leadership sets them (P-14). Each phase ends when its outcomes are in place and its phase gate passes (Section 25.6).

| Phase | Outcomes | Work packages |
|---|---|---|
| Track A. Bootstrap build | The bootstrap-build template: all standalone tools and CLIs, the toolkit image, the reference adapters, the pipeline command and the optional CI wrappers, the standards vocabularies, the draft neutral core, the reference fixture, and the domain packs | WP-G1 to WP-G15 (the template parts, Table 22-1), WP-O2, WP-O8 |
| 0. Foundations | Repository instantiated from the template. Council chartered. Decision file in force; the Phase 0 gate passes. Domain pack applied, or foundation ontology chosen. Standards layer confirmed. Extraction and alignment modules. Taxonomy hub with the partitioning taxonomy. Fixture of the pack passes. | WP-O1, WP-O3, WP-O4; configuration of the template |
| 1. First domains | Canonical ontologies for the first domains. Sub-domains and provider binding modules for the first data providers. Rule and hint catalogs with generated executables. Enterprise adapters for the workflows that the enterprise needs. First enterprise release. | WP-O5 to WP-O7; adapters of WP-G9, WP-G11, WP-G13 |
| 2. Federation at scale | Remaining domains. Line-of-business sub-domains. Lens taxonomies. Workflow integration. | Enterprise plan |
| 3. Intelligent governance | AI-assisted detection with measured precision. Full impact analysis. Runtime feedback loop. Documentation portal. | Enterprise plan |
| 4. Optimization | Contributions to the external ontologies. Promotion of stable sub-domain content to canonical. More automated decisions under council-approved rules. | Enterprise plan |

### 23.3 Risks and anti-patterns

| Anti-pattern | Why it fails | Countermeasure |
|---|---|---|
| Import a complete external ontology | Slow reasoning, unused complexity, exposure to every change | Extract, adopt, align |
| Canonical ontologies per line of business | Duplicate core concepts | Subject-area canonicals plus sub-domains |
| Taxonomy as class hierarchy | Wrong inferences | SKOS in the taxonomy hub |
| Business policy as OWL axioms | Hard to change; open-world surprises | Rule Schemas and rule catalogs |
| Rule logic only in engine files | Rules cannot be found, compared, or governed | Rule instances as the source of truth |
| Tool knowledge in agent code or prompts | Tools cannot be governed, and agents call wrong tools | Tool descriptors in provider binding modules |
| Hints that state calculations or facts | Hints drift from rules; facts without evidence | REQ-CRV-5, REQ-CRV-6, C-HNT |
| Hand-edited generated artifacts | Drift between rule and execution | V-11 |
| Deep extension chains | Hard to reason about and to change | Depth limit 2 |
| Central team as bottleneck | Slow change | Decision rights, checks as code |
| Governance only by meetings | Slow and inconsistent | Checks as code; meetings for judgment only |
| AI writes the ontology without review | Plausible but wrong content | AI suggests; owners decide; precision measured |
| Agents read draft content | Unstable behavior | Maturity filter and release pinning |
| Invented parameter values | Commitments that nobody made | Decision register, governance configuration, fail closed |
| OBQC as the only guard of agent queries | Most wrong queries pass the checks, and some correct queries fail them | Deterministic intent and scope selection; V-40; measured OBQC rules (D-22) |
| Server-supplied tool text in the model context | Tool poisoning and silent change of tool behavior | Governed definitions only; digest check before each call (REQ-TLV-9, REQ-TLV-10); V-26 text scan |
| Test fixture content in a release | Example content reaches production agents | Test namespace, `test_only`, V-39, GL-17 |

## 24. Open questions and parameters

### 24.1 Open questions

The [decision register](./decisions.md) holds all questions of the specification set, decided and open, with their answers and the sections that specify the answers.

### 24.2 Parameters

A parameter is a value that the framework needs to operate, for example a cadence or a threshold. This specification does not set or commit parameter values. The [decision register](./decisions.md) lists each parameter (P-01 to P-23) with its owner, the sections that use it, the phase that needs it, and its status. The named owner decides each value, records it in an ODR, and adds it to the governance configuration (Section 20.4).

## 25. Common tooling layer

The common tooling layer is the set of tools, CLIs, and workflows that every enterprise uses to validate and govern its federated ontology. Track A builds it once into the bootstrap-build template (D-33, [bootstrap build plan](./bootstrap-build-plan.md)). The layer has two parts:

- **Standalone validation tools.** They need only the repository and the toolkit image. They run the same way on a laptop and in CI. The template ships all of them.
- **Workflows that need enterprise systems.** They route work, notify people, publish, and load. Each one reaches enterprise systems only through an adapter. The template ships a file-based reference adapter for each adapter, so that every workflow runs end to end before an enterprise system is connected (D-36).

The template also ships agent skills and agents that help people use the layer, in Claude Code, Grok Build, and GitHub Copilot, and headless in CI. They prepare work and call the CLIs. They do not replace a check or a decision. The [Agent skills and agents design specification](./agent-skills-design-spec.md) defines them (D-45 to D-48).

```mermaid
flowchart LR
  subgraph REPO["Enterprise repository from the template"]
    SRC["semantic-model/<br/>governance/"]
  end
  subgraph IMG["Toolkit image (D-35)"]
    CLI["onto-* CLIs"]
    JVM["Pinned JVM tools<br/>reasoners, profile validators"]
  end
  subgraph WF["Workflows"]
    W1["Review and approval"]
    W2["Work items and notifications"]
    W3["Release and publication"]
    W4["Graph load and promotion"]
    W5["Taxonomy and catalog sync"]
  end
  subgraph ADP["Adapters"]
    REF["File-based reference adapters<br/>(shipped)"]
    ENT["Enterprise adapters<br/>(Track B)"]
  end
  SRC --> CLI
  CLI --> JVM
  CLI --> WF
  WF --> ADP
  ADP --> SYS["Enterprise systems"]
```

### 25.1 Principles

**REQ-CTL-1.** Every validation tool SHALL run with only the repository and the toolkit image. It SHALL NOT need a network service of the enterprise.

**REQ-CTL-2.** Every interaction with an enterprise system SHALL go through an adapter interface of Table 25-4. The template SHALL ship a file-based reference adapter for each interface. The adapter that a workflow uses is set in the governance configuration.

**REQ-CTL-3.** A tool SHALL give the same result locally and in CI. It SHALL return exit code 0 for a pass, 1 for a blocking finding, and 2 for a tool error or an undecided value (fail closed). It SHALL write a machine-readable report (JSON) and, for CI, a JUnit XML report.

**REQ-CTL-4.** The toolkit image SHALL pin the version of every tool that it contains. The version of the image is the version of the template (REQ-TK-1).

**REQ-CTL-5.** A workflow SHALL NOT change governed content directly. It opens a pull request or a work item. A person or an automated check with an approved rule decides.

**REQ-CTL-6.** A workflow SHALL be idempotent. A second run with the same input gives no second work item, comment, or publication.

**REQ-CI-1.** No check, gate, acceptance condition, or release step SHALL depend on a CI service. Each pipeline is one command that runs in the toolkit image: `scripts/ci-run <pipeline>` in the template, with the pipelines `pr`, `integration`, `release`, and `agents`; and `tools/check` in the distribution repository. A person, a Git hook, a scheduler, or a CI service can start it. In this specification, "CI" means a run of this command, by any of them.

**REQ-CI-2.** A CI service is optional (Q21). The template ships wrappers for GitHub Actions (`ci/github/`) and Jenkins (`ci/jenkins/`). They are not active in a new repository. `onto-gov ci install <service>` copies the wrapper of the service to its place (for example `.github/workflows/`). A wrapper SHALL only call `scripts/ci-run`. It adds no check of its own.

**REQ-CI-3.** Each run of `scripts/ci-run` SHALL write a run report to `.onto/reports/<pipeline>-<commit>.yaml` (not committed): the pipeline, the full commit hash, the date, the digest of the toolkit image, a clean-tree flag, and the result of each check. A pull request includes the summary of the report of its last commit.

**REQ-CI-4.** The template ships Git hooks in `scripts/hooks/`: `pre-commit` runs fast checks of the staged files, and `pre-push` runs `scripts/ci-run pr`. `onto-gov hooks install` sets `core.hooksPath` to this folder. The hooks are a safety net; a person can skip them. The controls are the review, which runs the pipeline again on the last commit, and REQ-CI-5.

**REQ-CI-5.** `scripts/ci-run release` SHALL run the full pipeline on the commit that it releases, on a clean working tree. A run report of another commit does not count for a release.

### 25.2 Standalone tools and CLIs

The CLIs are one Python package with one entry point for each command group (D-35). The JVM tools run inside the toolkit image.

**Table 25-1. Standalone CLIs**

| CLI | Purpose | Main commands | Checks and functions | Work package |
|---|---|---|---|---|
| `onto-gov` | Repository and decision management | `init --pack <pack> [--base <IRI>]`, `rebase --to <IRI>`, `hooks install`, `ci install <service>`, `decisions check`, `phase check <phase> [--stage <n>]`, `config build`, `config validate`, `odr new`, `owners check`, `owners build`, `selftest`, `upgrade --to <version> [--pack-version <version>]` | Instantiation from the template; rendering of template files with the enterprise base (REQ-UPG-8, REQ-UPG-9); the phase gate (Section 25.6); generation of the governance configuration; ODR templates; owner consistency and generation of the code owner file (Appendix H.2); the template self-test (REQ-DIST-5); template and pack upgrades (Section 25.7) | WP-G1 |
| `onto-scaffold` | New modules from templates | `module new --type <type>`, `binding new`, `view new`, `fixture new` | The templates of Ontology Design Specification Part E, with the manifest and the requirements record | WP-G1, WP-G3 |
| `onto-check` | Validation checks | `module <path>`, `integration`, `release <candidate>` | V-01 to V-42 at module level; V-21 to V-24 and V-33 at integration level; V-39 on release candidates | WP-G3, WP-G4, WP-G6 |
| `onto-diff` | Semantic diff | `diff <base> <head>` | Added, changed, and removed terms; change class (Section 8) | WP-G3 |
| `onto-map` | Payload mappings and tool definitions | `run <binding>`, `digest <definition>` | Runs the payload mappings on recorded samples (V-40); computes `tlv:schemaDigest` (V-26) | WP-G4 |
| `onto-test` | Test runner | `run --level <level>`, `coverage` | The test kinds of the Test Design Specification | WP-G14 |
| `onto-gen` | Generators | `shacl`, `dmn`, `formula`, `transitions` | Executables from rule instances (V-11) | WP-G5 |
| `onto-convert` | Authoring converters | `from-sheet`, `from-form`, `render-pr` | Spreadsheet and form templates to RDF; readable pull request tables | WP-G15 |
| `onto-tax` | Taxonomy hub | `ingest <source>`, `validate`, `diff`, `crosswalk` | SKOS normalization; V-19, V-20, V-36 | WP-G10 |
| `onto-graph` | Graph build and load | `build`, `load`, `promote`, `query` | Named graphs, GL-01 to GL-17, query pack; embedded store by default | WP-G13 |
| `onto-detect` | Conflict and ambiguity detection | `run` | Deterministic detection rules (Section 13); AI-assisted findings only through the LLM adapter | WP-G7 |
| `onto-impact` | Impact analysis | `analyze <change>` | Consumer and dependency impact from the registry (Section 16) | WP-G8 |
| `onto-release` | Release assembly | `assemble`, `verify` | Release contents (Section 9.3), consistency (REQ-REL-1), agent views; signing and publication through adapters | WP-G11 |
| `onto-docs` | Documentation | `build` | Static documentation site from the release | WP-G12 |
| `onto-agent` | Agent skills and agents | `render`, `run --skill <name> [--trigger <trigger>]`, `eval --skill <name> [--runner <runner>]` | Generates the skill and agent files of each coding agent that the enterprise selects (Q36) from `source/skills/` and `source/agents/`; runs a skill headless with a deterministic input bundle and output validation; runs the acceptance cases of a skill (Agent skills and agents design specification, Sections 6 to 8) | Bootstrap build plan Stage A10 |

**Table 25-2. Toolkit image content (D-35, D-43).** Each stage of the bootstrap build adds the components that it is the first to use, and pins the exact version of each component in a lock file (REQ-CTL-4; bootstrap build plan REQ-RUN-5). An enterprise can replace a component only through an override with an ODR, and the replacement must pass the template self-test.

| Function | Component |
|---|---|
| CLI runtime | Python, with RDFLib and pySHACL |
| OWL reasoning, profile validation, extraction, merge, report | ROBOT, with the ELK reasoner (fast profile) and the HermiT reasoner (full profile) |
| OWL 2 RL projection and runtime tests | `owlrl`, the OWL-RL package of the RDFLib project, run on Oxigraph |
| Payload mappings | RML (RML-Core, RML-IO, RML-FNML), written in YARRRML and released as RML Turtle, run by Morph-KGC; the template function list (D-42) |
| Embedded graph store | Oxigraph |
| Expressions and decisions | FEEL-Scala (parse, subset check, evaluation of test vectors; the enterprise function library is added as custom functions, Q5) and DMN-Scala (parse and validate DMN files) |
| Digest | SHA-256 over JSON canonicalized by RFC 8785 (Q-O15) |
| Source extractors for `onto-from-code` (D-48) | `sqlglot` (SQL DDL); `graphql-core` (GraphQL); `protoc` and the `protobuf` library (Protocol Buffers); `tree-sitter` with the Java, JavaScript, and TypeScript grammars; the Python `ast` module; template readers for Prisma, OpenAPI, JSON Schema, and dbt; `detect-secrets` (secret scan) |

**REQ-TK-2.** A CLI SHALL call a JVM tool (ROBOT, ELK, HermiT, FEEL-Scala, DMN-Scala) only through the JVM runner of Appendix I.

### 25.3 Workflows that need enterprise systems

**Table 25-3. Workflows**

| Workflow | Trigger | Steps | Adapters | Reference adapter behavior | Work package |
|---|---|---|---|---|---|
| Change review and approval | Pull request | Run `onto-check`, `onto-test`, and `onto-diff`; post the report; resolve the owners; require the owner approvals; register the candidate on merge | Source control, identity | GitHub pull requests and the code owner file; owners from `governance/owners.yaml` | WP-G3 |
| Work item routing | Finding, failed gate, runtime signal, undecided value | Create, update, or close a work item for the owner (Section 14) | Work tracking | Work items as files in `governance/work-items/` | WP-G9 |
| Notifications and forum agendas | Work item change, release, forum date | Send reminders, agendas, and release notes | Messaging, calendar | A digest file in `build/notifications/` | WP-G9 |
| Registry and catalog sync | Release, scheduled run | Publish the business glossary; import data assets | Data catalog | DCAT files in `build/catalog/` and `registries/data-assets/` | WP-G10, WP-G11 |
| Tool and scope checks | Pull request on a provider binding | Check that each endpoint, MCP server, and authorization scope is registered | Tool registry, policy service | `registries/tools.yaml` and `registries/scopes.yaml` | WP-G4 |
| Taxonomy source ingest | Source change, refresh cadence (P-15) | Get the source, normalize, validate, diff, open a pull request | Taxonomy source | A drop folder of SKOS and CSV files in `inbox/taxonomies/` | WP-G10 |
| External standards intake | New external release | Get the release, diff the extracted terms, open work items | Artifact source | Files placed in `vendor/` with a checksum | WP-G10 |
| Release signing and publication | Council sign-off | Assemble, verify, sign, publish, hand off the runtime bundle | Signing service, artifact store, bundle sink | A local key and the folder `build/releases/` | WP-G11 |
| Graph load and promotion | Integration build, release | Load the named graphs, run GL checks, promote | Triple store | The embedded store in `build/graph/` | WP-G13 |
| Documentation publication | Release | Build and publish the site | Portal hosting | The folder `build/docs/` | WP-G12 |
| AI-assisted detection | Integration build | Propose findings with evidence; owners decide | LLM service | Off. Only deterministic detection runs. | WP-G7 |
| Headless agent runs | Pull request, integration build, runtime signal, schedule, external release, taxonomy change, release candidate, new template version (Agent skills and agents design specification, Section 7.2) | Prepare the input bundle; skip when a run on the same bundle exists; run the skill through the runner adapter; validate the output; post the comment, open a draft pull request through the bot identity, or write the work item | AI runner, source control, work tracking | Off. No headless run until the enterprise selects a runner (Q34). | Bootstrap build plan Stage A10 |
| Runtime feedback intake | Runtime signal (Section 20.2) | Create work items | Runtime feedback | JSON Lines files in `inbox/runtime-feedback/` | WP-G9 |

### 25.4 Adapter interfaces

The code of each adapter interface, its file-based reference adapter, and its contract tests is in `source/libs/adapters/<interface>/`. The workflows of Table 25-3 are in `source/libs/workflows/`. They call adapters only through the interfaces (Repository Design Specification, `source/`).

**Table 25-4. Adapters**

| Adapter | Operations | Reference implementation (template) | Typical enterprise system |
|---|---|---|---|
| Identity | Resolve a group to members; check that a person is in a role | `governance/owners.yaml` | Enterprise directory |
| Source control | Read pull request state; post comments; read approvals | GitHub, with the code owner file | Enterprise source control |
| Work tracking | Create, update, close, and query work items | Files in `governance/work-items/` | Enterprise work-tracking tool |
| Messaging and calendar | Send a message; create a calendar entry | Digest files | Enterprise mail, chat, and calendar |
| Data catalog | Export the glossary; import data assets | DCAT files | Enterprise data catalog |
| Tool registry | Look up an API operation or an MCP server and its definition | `registries/tools.yaml` | API catalog, MCP server registry |
| Policy service | Look up an authorization scope | `registries/scopes.yaml` | Identity and policy services |
| Taxonomy source | List versions; get a version | Drop folder | Enterprise architecture tool, taxonomy manager |
| Artifact source | Get an external release with its checksum | `vendor/` | Internal mirror |
| Signing service | Sign and verify a release | Local key file | Enterprise signing service |
| Artifact store and bundle sink | Store a release; hand off the runtime bundle | `build/releases/` | Enterprise artifact repository |
| Triple store | Load, swap, query, and drop named graphs | Embedded store | Enterprise triple store (P-17) |
| Portal hosting | Publish a static site | `build/docs/` | Enterprise portal |
| LLM service | Ask a model for candidate findings | None (off) | Enterprise model gateway |
| AI runner | Run a skill headless with an input bundle and a model; return the output | None (off) | Claude Code, the Grok Build terminal app (`grok`), or GitHub Copilot CLI with the model of the enterprise (Q34), in a runner image that the enterprise builds from the template recipe |
| Runtime feedback | Read runtime signals | `inbox/runtime-feedback/` | Runtime platform |

**REQ-CTL-7.** Each adapter interface SHALL have a contract test suite in the template. A new enterprise adapter SHALL pass the same contract tests as the reference adapter before the configuration selects it.

### 25.5 What the distribution contains

| In the distribution | Not in the distribution |
|---|---|
| The framework specifications | Enterprise content: domains, sub-domains, rules, bindings |
| The bootstrap-build template: CLIs, toolkit image recipe, the pipeline command and the optional CI wrappers, reference adapters, adapter contract tests, standards vocabularies, draft neutral core, reference fixture, decision catalog | Enterprise adapters |
| Domain packs with their Phase 0 builds, for example the financial-services pack | Phase 1 and later builds, which are specific to each enterprise |
| The adopter phase guide and the phase plan template | Enterprise parameter values and decisions |
| The agent skills and agents of the template, and the skills for framework maintainers | Enterprise skills and agents |
| The published toolkit image of each template release | The runner images of headless runs, which each enterprise builds (REQ-HL-7) |

**Publication (D-37, D-49)**

A GitHub template repository must be a full repository. The folder `bootstrap-build/` of the distribution repository is therefore published to a separate template repository at each release.

**REQ-DIST-1.** Each template release SHALL copy the content of `bootstrap-build/` at the release tag of the distribution repository to the template repository (`{template-repository}`), commit it with the template version, and tag it with the template version. The template repository SHALL be marked as a GitHub template repository.

**REQ-DIST-2.** Nobody SHALL change the template repository directly. A change goes through a pull request to the distribution repository and a new template release. The release step of the distribution runs the template self-test on each release commit (REQ-CI-5).

**REQ-DIST-3.** The recipe of the toolkit image SHALL be in `source/pipelines/toolkit-image/` of the template, with the lock file of its components (REQ-CTL-4). Each template release SHALL build the image from the recipe and publish it to the container registry of the distribution (`{image-registry}`), tagged with the template version. The release notes SHALL give the digest of the image. The published image SHALL contain the license texts of its components and a link to the source of each LGPL component (REQ-LIC-2).

**REQ-DIST-4.** An enterprise SHALL refer to the toolkit image by digest. It MAY use the published image, mirror it to its own registry (Q22), or build the image from the recipe. Until Q22 has an outcome, the enterprise SHALL use the published image with the digest of the release notes. `onto-gov init` and the first CI runs need the image before Phase 0, Stage 2 decides its source. An image that the enterprise builds SHALL pass the template self-test before CI uses it. The governance configuration records the image reference, and the CI workflows read it from there.

**REQ-DIST-5.** `scripts/ci-run` SHALL find the state of the repository from the file `governance/template.lock`:

1. **No `template.lock`.** This is the template repository, or a new repository that **Use this template** made and that `onto-gov init` did not initialize yet. CI SHALL run `onto-gov selftest` and nothing else. The self-test copies the repository to a temporary folder, runs `onto-gov init` there with each pack in `packs/` (none before Stage A9 of the bootstrap build plan) and with `--pack none`, and runs the full CI in each copy. It SHALL NOT change the repository. The CI summary SHALL state that the repository is not initialized and that the next step is `onto-gov init`.
2. **`template.lock` present.** The repository is initialized. `scripts/ci-run` SHALL run the full pipeline.

The first commit that **Use this template** makes therefore passes `scripts/ci-run`, and the template repository tests itself on each release commit (REQ-DIST-2).

**Licensing (Q32)**

**REQ-LIC-1.** The distribution SHALL be licensed under the Apache License, Version 2.0, with the copyright holder Mevan Samaratunga in `NOTICE`. One license covers the specifications, the template, and the domain packs, so that text copied from a specification into a repository has the same license as the code.

**REQ-LIC-2.** The template SHALL generate a third-party notices file from the lock file of the toolkit image: each component with its version and license. A license check SHALL fail the template build when a component has a license that is not in the allowlist of the template. The framework owner sets the allowlist at Stage A1 of the bootstrap build. No component, the runtimes included, is exempt from the check. When a built toolkit image is published, it SHALL include the license texts, and for LGPL components (HermiT) a link to their source.

**REQ-LIC-3.** A domain pack SHALL NOT contain the files of an external ontology. It SHALL contain the pinned release identifiers and their checksums. `onto-gov init` gets the releases into `vendor/` through the artifact source adapter. A module that a pack or an enterprise extracts from an external ontology SHALL keep the copyright and license statements of the source.

**REQ-LIC-4.** Before a pack is released, the release check SHALL confirm the license of each pinned external release and record it in the pack release notes. A pack SHALL NOT state or suggest that the owner of an external ontology or its trademark endorses the pack.

**REQ-LIC-5.** Contributions to the distribution SHALL have a Developer Certificate of Origin sign-off on each commit. The `commit-msg` hook of the distribution repository rejects a commit without it, and `tools/check` checks each commit of a branch before the merge. The template does not apply this rule to enterprise repositories.

### 25.6 Decision file and phase gate

The decision register (`decisions.md`) lists the enterprise decisions that each phase needs. The template has the same list in machine-readable form (`governance/catalog/decision-catalog.yaml`). The enterprise records its outcomes in `governance/decisions.yaml` (Appendix G). A domain pack fills the outcomes that it decides.

**REQ-GATE-1.** `onto-gov phase check <phase>` SHALL confirm that every catalog record of the phase has an outcome, a decision date, and an ODR in the decision file. `onto-gov phase check 0 --stage <n>` SHALL confirm the same for every Phase 0 record whose stage is `<n>` or lower. The stage of a record is the stage in which the enterprise decides it: the stage of its "Needed by" field in the catalog. The check SHALL cover every criticality. Criticality sets the order of the work items. It does not exempt a record. The check SHALL fail closed otherwise and open a work item for each missing record.

**REQ-GATE-4.** The exit gate of Phase 0, Stage `<n>` is `onto-gov phase check 0 --stage <n>`. The exit gate of Phase 0 is `onto-gov phase check 1`, which lists the records that Phase 1 needs (Section 25.6). A record that has no stage in the catalog belongs to its phase only.

**REQ-GATE-2.** `onto-gov decisions check` SHALL validate the decision file against the catalog: known identifiers, allowed values, and an ODR file for each outcome.

**REQ-GATE-3.** A framework default (decision register, Section 3) applies until the decision file overrides it with an ODR. A framework decision cannot be overridden in the decision file. A change to a framework decision is a change of the framework.

### 25.7 Template versions and upgrade

An enterprise repository starts as a copy of the template. A repository made from a GitHub template repository has its own history, so the enterprise cannot merge template changes with Git. `onto-gov upgrade` applies them instead (D-44).

**Table 25-5. Versions**

| Item | Scheme | The major version changes when |
|---|---|---|
| Framework (the specifications) | MAJOR.MINOR | A framework decision changes. |
| Template | Semantic versioning. Each release states the framework version that it implements. | The enterprise repository must change: the layout, the schema of the decision file, a removed CLI or option, or a check that becomes blocking. |
| Domain pack | Semantic versioning. Each release states the template versions that it supports. | A pack decision changes, or a pinned external release changes in a way that breaks the pack. |
| Toolkit image | The template version | The image has no version of its own. |

**Table 25-6. File ownership classes**

| Class | Content | Changed by |
|---|---|---|
| Template-owned | `source/` (including the template skill and agent sources `source/skills/onto-*` and `source/agents/onto-*`), `scripts/ci-run`, `scripts/hooks/`, the CI wrappers of `ci/`, the decision catalog, the schemas, the tests of the template, `AGENTS.md`, the framework vocabularies (`semantic-model/shared/ontologies/rtv/`, `crv/`, `tlv/`, and `ent/`, and `semantic-model/shared/taxonomies/navigation/`), the module and manifest templates (`semantic-model/shared/templates/`), the function library of the template (`semantic-model/shared/functions/function-library.yaml`), and the reference fixture (`fixtures/reference/`) | `onto-gov upgrade` only |
| Pack-owned | The core extension of the pack (`core-{pack}/`), the pack fixture (`fixtures/{pack}/`), the external releases that the pack pins in `vendor/`, and the pack skill sources (`source/skills/{pack}-*/`) | `onto-gov upgrade --pack-version` only |
| Enterprise-owned | All other content, for example the core (`semantic-model/shared/ontologies/core/`), the extraction and alignment modules, the function library additions (`function-library-enterprise.yaml`), the other `semantic-model/` content, `governance/decisions.yaml`, the owners, the ODRs, `docs/`, `registries/`, and `extensions/` (for example enterprise extractors) | The enterprise, through pull requests |

The skill and agent folders of the coding agents (`.claude/`, `.cursor/`, `.grok/`, `.agents/`, `.github/skills/`, `.github/agents/`) are generated from the sources by `onto-agent render`. They have no class of their own: nobody edits them, and the render after an upgrade regenerates them (agent skills REQ-PKG-5).

**REQ-UPG-1.** The file `governance/template.lock` SHALL record the template version, the pack and its version, and a digest of each template-owned and pack-owned file. `onto-gov init` creates it. `onto-gov upgrade` updates it. Nobody edits it by hand.

**REQ-UPG-2.** `onto-gov upgrade` SHALL replace only template-owned files, and pack-owned files only when `--pack-version` is given. It SHALL NOT change an enterprise-owned file, except by a migration step of REQ-UPG-3.

**REQ-UPG-3.** Each major template release SHALL have a migration step for each change to an enterprise-owned file format, for example the schema of the decision file. `onto-gov upgrade` SHALL apply the migration steps of each major version between the current version and the target version, in order.

**REQ-UPG-4.** When the digest of a template-owned or pack-owned file differs from `template.lock`, `onto-gov upgrade` SHALL stop for that file and report it. The enterprise moves the local change to an extension point, or records it as an override with an ODR (REQ-GATE-3).

**REQ-UPG-5.** `onto-gov upgrade` SHALL put all changes in one pull request. The normal checks and owner approvals of the enterprise apply to it.

**REQ-UPG-6.** A new check SHALL enter as advisory in a minor template release. It SHALL become blocking only in a major template release. An enterprise MAY make it blocking earlier in its governance configuration.

**REQ-UPG-7.** A new catalog record for a phase that already passed its gate SHALL NOT block CI. `onto-gov upgrade` SHALL list it in the pull request and open a work item for it. The next phase gate requires it (REQ-GATE-1).

**REQ-UPG-8.** A template-owned or pack-owned file that holds enterprise IRIs SHALL hold the token `{base}` in the template, not a base value. Examples are the reference fixture, the pack fixture, and the pack core extension. `onto-gov init` and `onto-gov upgrade` SHALL render each such file with the base of the enterprise. `template.lock` SHALL record that base and the digest of each rendered file. `onto-gov upgrade` SHALL render the new template version with the base of the lock before it compares digests (REQ-UPG-4). The draft core is rendered in the same way at `init`, and it is enterprise-owned after that (Table 25-6).

**REQ-UPG-9.** `onto-gov init --base <IRI>` SHALL use the given base, and record it as the proposed outcome of PH-01 with a draft ODR. Without `--base`, `init` SHALL use the illustrative base `https://onto.example/`. `onto-gov rebase --to <IRI>` SHALL render the template-owned and pack-owned files again with the decided PH-01, rewrite the illustrative base in the enterprise-owned files, and update `template.lock`. It SHALL run only until the gate `onto-gov phase check 0 --stage 1` has passed, because later content can hold the base in ways that a rewrite does not find.

The enterprise chooses when it upgrades. The release notes state which template versions are supported. This specification does not set a support period.

## 26. References

1. Ontology Design Specification Section 25 lists the foundation and industry ontologies.
2. ROBOT command-line tool. https://robot.obolibrary.org/
3. OMG, *Decision Model and Notation (DMN)*. https://www.omg.org/dmn/
4. W3C, *SHACL*. https://www.w3.org/TR/shacl/
5. W3C, *OWL 2 Profiles*. https://www.w3.org/TR/owl2-profiles/
6. W3C, *SKOS Reference*. https://www.w3.org/TR/skos-reference/
7. W3C, *PROV-O*. https://www.w3.org/TR/prov-o/
8. Jackson, R. C., et al., *ROBOT: A Tool for Automating Ontology Workflows* (2019). https://pmc.ncbi.nlm.nih.gov/articles/PMC6664714
9. Matentzoglu, N., et al., *Ontology Development Kit* (2022). https://arxiv.org/pdf/2207.02056
10. Matentzoglu, N., et al., *SSSOM* (2022). https://academic.oup.com/database/article/6591806
11. Poveda-Villalón, M., et al., *OOPS! Ontology Pitfall Scanner* (2014). https://ideas.repec.org/a/igg/jswis0/v10y2014i2p7-34.html
12. *Data Mesh: a Systematic Gray Literature Review* (federated computational governance) (2023). https://arxiv.org/pdf/2304.01062
13. Model Context Protocol specification. https://modelcontextprotocol.io/specification
14. ASD-STE100, *Simplified Technical English*. https://www.asd-ste100.org/
15. Enterprise Ontology Design Specification v4.1 (companion).
16. pySHACL. https://github.com/RDFLib/pySHACL
17. RDFLib. https://github.com/RDFLib/rdflib
18. Morph-KGC (RML processor). https://github.com/morph-kgc/morph-kgc
19. RML and YARRRML. https://rml.io/
20. Oxigraph. https://github.com/oxigraph/oxigraph
21. ELK reasoner. https://github.com/liveontologies/elk-reasoner
22. IETF RFC 8785, *JSON Canonicalization Scheme*. https://www.rfc-editor.org/rfc/rfc8785
23. HermiT OWL reasoner. https://www.cs.ox.ac.uk/isg/tools/HermiT/
24. OWL-RL (`owlrl`). https://github.com/RDFLib/OWL-RL
25. FEEL-Scala. https://github.com/camunda/feel-scala
26. DMN-Scala. https://github.com/camunda/dmn-scala
27. Agent Skills and Agents Design Specification v4.1 (companion).

---

# Appendices

## Appendix A. Ontology Decision Record template

```markdown
# ODR-{number}: {short title}

- Status: Proposed | Accepted | Superseded by ODR-{n}
- Date: {yyyy-mm-dd}
- Decided by: {forum, names}
- Kind: Conflict resolution | Override | Exception | Parameter | Placeholder | Standards change
- Related work items: {IDs}
- Items affected: {IRIs of terms, rule types, rules, hints, tools, taxonomy nodes}
- Change type: PATCH | MINOR | MAJOR
- Runtime change class: C1 | C2 | C3

## Context
Problem, finding, or request. Evidence.

## Options considered
1. {Option} – effects on meaning, rules, hints, tools, data providers, consumers.
2. {Option} – ...

## Decision
Resolution pattern (Section 14.5) and the exact changes.
For overrides: the overriding and overridden rules, scope, and review date.
For parameters and placeholders: the value and the configuration key.

## Consequences
Deprecations, migrations, consumer actions, effective dates.

## Follow-up
Pull requests, owners, due dates.
```

## Appendix B. SHACL meta-shapes

The pipeline selects the shape set by the module type in the manifest. V-02 and V-06 validate the terms that the module declares. Imported terms are checked in their own module.

| Module type | Shapes |
|---|---|
| Standards modules (core, RTV, CRV, TLV, `ent`, `nav`), extraction and alignment modules | `ent:TermLabelShape`, `ent:ModuleHeaderShape`, `ent:DeprecatedTermShape` |
| Canonical and sub-domain Entity Schemas | All standards shapes, `ent:DomainTermShape`, `ent:ObjectPropertyRtvShape` (V-06, REQ-RTV-1) |
| Rule Schemas and rule catalogs | All standards shapes, `ent:DomainTermShape` on rule types and hint types, `ent:KnowledgeRuleRouteShape` |
| Provider binding and output variant modules | `ent:ModuleHeaderShape`, the TLV shapes (V-26) |
| Product-domain views | `ent:ModuleHeaderShape`, `nav:ProductViewShape`, `nav:ViewNoAxiomShape` (Ontology Design Specification Appendix I, REQ-PV-2) |

Standards terms are not classified under a partitioning node (REQ-TAX-3 applies to domain terms). Standards properties do not specialize an RTV type (REQ-RTV-1 applies to Entity Schemas).

```turtle
@prefix sh:   <http://www.w3.org/ns/shacl#> .
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix ent:  <https://onto.example/std/ent/> .
@prefix crv:  <https://onto.example/std/crv/> .
@prefix rt:   <https://onto.example/std/rtv/> .

ent:TermLabelShape
  a sh:NodeShape ;
  sh:targetClass owl:Class , owl:ObjectProperty , owl:DatatypeProperty ;
  sh:property [ sh:path skos:prefLabel ; sh:minCount 1 ; sh:uniqueLang true ;
                sh:message "V-02: one preferred label per language." ] ;
  sh:property [ sh:path skos:definition ; sh:minCount 1 ;
                sh:message "V-02: definition required." ] .

ent:ModuleHeaderShape
  a sh:NodeShape ;
  sh:targetClass owl:Ontology ;
  sh:property [ sh:path owl:versionIRI ; sh:minCount 1 ; sh:maxCount 1 ] ;
  sh:property [ sh:path ent:owner ; sh:minCount 1 ;
                sh:message "V-02: the module needs a registered owner." ] ;
  sh:property [ sh:path ent:maturity ; sh:minCount 1 ;
                sh:message "V-02: the module needs a maturity." ] .

ent:DomainTermShape
  a sh:NodeShape ;
  sh:targetClass owl:Class , owl:ObjectProperty , owl:DatatypeProperty ;
  sh:property [ sh:path ent:owner ; sh:minCount 1 ;
                sh:message "V-02: registered owner required." ] ;
  sh:property [ sh:path ent:classifiedUnder ; sh:minCount 1 ;
                sh:message "V-02: at least one partitioning taxonomy node." ] ;
  sh:property [ sh:path ent:maturity ; sh:minCount 1 ;
                sh:in ( ent:Provisional ent:Release ent:Deprecated ) ;
                sh:message "V-02: maturity must be Provisional, Release, or Deprecated." ] .

ent:ObjectPropertyRtvShape
  a sh:NodeShape ;
  sh:targetClass owl:ObjectProperty ;
  sh:property [ sh:path ( rdfs:subPropertyOf [ sh:zeroOrMorePath rdfs:subPropertyOf ] ) ;
                sh:hasValue rt:relatesTo ;
                sh:message "V-06: every object property must specialize an RTV relationship type." ] .

ent:KnowledgeRuleRouteShape
  a sh:NodeShape ;
  sh:targetClass crv:KnowledgeRule ;
  sh:or ( [ sh:path crv:governsProperty ; sh:minCount 1 ]
          [ sh:path crv:retrievalCue ; sh:minCount 1 ]
          [ sh:path crv:cueFromProperty ; sh:minCount 1 ]
          [ sh:path crv:appliesAlways ; sh:hasValue true ] ) ;
  sh:property [ sh:path crv:retrievalCue ; sh:datatype <http://www.w3.org/1999/02/22-rdf-syntax-ns#langString> ;
                sh:message "V-28: retrieval cues need a language tag." ] ;
  sh:message "V-28: a knowledge rule needs at least one retrieval route." .

ent:DeprecatedTermShape
  a sh:NodeShape ;
  sh:targetSubjectsOf ent:maturity ;
  sh:or ( [ sh:not [ sh:path ent:maturity ; sh:hasValue ent:Deprecated ] ]
          [ sh:path owl:deprecated ; sh:hasValue true ] ) ;
  sh:message "V-02: a Deprecated term needs owl:deprecated true (Section 8.3)." .
```

The target class of `ent:KnowledgeRuleRouteShape` is `crv:KnowledgeRule`. A SHACL processor also selects the instances of its subclasses when the `rdfs:subClassOf` triples are in the data graph. Validate a rule catalog together with its Rule Schema and the CRV. No reasoner is needed (Ontology Design Specification Section 10.6).

## Appendix C. SSSOM crosswalk example

The example uses financial-services terms from the [financial-services domain pack](./domains/financial-services/fs-domain-spec.md).

```text
# curie_map:
#   cap: https://onto.example/tax/capabilities/
#   sa:  https://onto.example/tax/subject-areas/
#   acct: https://onto.example/dom/account/acct/
#   fibo-fbc-pas-caa: https://spec.edmcouncil.org/fibo/ontology/FBC/ProductsAndServices/ClientsAndAccounts/
subject_id	predicate_id	object_id	mapping_justification	confidence	author_id	mapping_date	comment
cap:ManageHouseholdWealthPlan	skos:relatedMatch	sa:FinancialPlanning	semapv:ManualMappingCuration	0.9	staff:ea-team	2026-11-20	Capability lens to partitioning node
acct:InvestmentAccount	skos:exactMatch	fibo-fbc-pas-caa:InvestmentAccount	semapv:ManualMappingCuration	0.95	staff:standards	2026-11-20	ALIGN; verify against the pinned FIBO release
```

The confidence values, authors, and dates are examples.

## Appendix D. Check implementation notes

These SPARQL queries are starting points for checks that compare modules. Each returns the violations. The pipeline runs them on the merged graph of the module and its imports, after the OWL 2 RL projection. Some queries show the illustrative IRIs of `https://onto.example/`. A check fills in `{framework-base}` for the namespaces of RTV, CRV, TLV, `ent`, and `nav`, and `{base}` (PH-01) for the core and the enterprise modules (Ontology Design Specification REQ-NS-7).

**V-07: rule type or hint type without exactly one CRV kind**

```sparql
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl:  <http://www.w3.org/2002/07/owl#>
PREFIX crv:  <https://onto.example/std/crv/>
SELECT ?type (COUNT(DISTINCT ?kind) AS ?kinds) WHERE {
  ?type a owl:Class ; rdfs:subClassOf+ crv:KnowledgeRule .
  # The check builds the pattern from PH-01. It covers production and fixture namespaces ({base}test/, D-23).
  FILTER(REGEX(STR(?type), "^https://onto\\.example/(test/)?(dom|sub)/"))
  OPTIONAL {
    ?type rdfs:subClassOf+ ?kind .
    VALUES ?kind { crv:ConstraintRule crv:DerivationRule crv:DecisionRule crv:StateTransitionRule crv:PolicyRule
                   crv:AnswerGuideline crv:ContextGap crv:ExpansionHint crv:FactSummary crv:ContextSeedHint crv:InferenceHint }
  }
} GROUP BY ?type HAVING (COUNT(DISTINCT ?kind) != 1)
```

**V-25: a tool provides a term that is not in a bound sub-domain or its imports**

```sparql
PREFIX tlv: <https://onto.example/std/tlv/>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?tool ?term WHERE {
  ?tool a tlv:DataSourceTool .
  { ?tool tlv:providesInstancesOf ?term } UNION { ?tool tlv:providesProperty ?term }
  FILTER NOT EXISTS {
    ?tool tlv:boundToSubdomain ?sub .
    ?sub owl:imports* ?module .
    ?term rdfs:isDefinedBy ?module .
  }
}
```

The registry adds `rdfs:isDefinedBy` to each term during the build, from the module that declares it.

**V-27: a required input that no source resolves**

```sparql
PREFIX tlv: <https://onto.example/std/tlv/>
SELECT ?tool ?input WHERE {
  ?tool a tlv:DataSourceTool ; tlv:hasInput ?input ; tlv:boundToSubdomain ?sub .
  ?input tlv:isRequired true ; tlv:inputSource tlv:PriorToolOutput ; tlv:inputBoundTo ?prop .
  FILTER NOT EXISTS {
    ?other a tlv:DataSourceTool ; tlv:boundToSubdomain ?sub ; tlv:providesProperty ?prop .
    FILTER(?other != ?tool)
  }
}
```

The input dependency cycle check of V-27 is a graph algorithm. Build a directed graph from each tool to the tools that provide its `tlv:PriorToolOutput` inputs, and reject any cycle.

**V-29, part 2: formula input property that no tool provides**

```sparql
PREFIX crv: <{framework-base}std/crv/>
PREFIX tlv: <{framework-base}std/tlv/>
PREFIX core: <{base}std/core/>
SELECT ?rule ?prop WHERE {
  ?rule crv:hasInputBinding ?b .
  ?b crv:bindingScope ?scope ; crv:boundTo ?prop .
  VALUES ?scope { crv:SubjectScope crv:LinkedScope crv:NeighborhoodScope }
  FILTER (?prop != core:asOfDate)
  FILTER NOT EXISTS { ?tool a tlv:DataSourceTool ; tlv:providesProperty ?prop }
  FILTER NOT EXISTS { ?b crv:isOptional true }
}
```

The query is part 2 of V-29. It runs on the union of the `rules`, `tbox`, and `binding` graphs: in the pipeline of a provider binding module with its sub-domain closure, and in the integration build. It does not run on a canonical module, because a canonical module imports no provider binding (DEP-6, DEP-9). Part 1 runs on every module that has rules. The runtime adds `core:asOfDate` itself (REQ-TLV-15), so no tool provides it.

## Appendix E. Governance configuration template

```yaml
# governance/config/governance-parameters.yaml
# Every value starts as "undecided". A tool that reads an undecided value fails closed (REQ-CFG-3).
version: "0.1.0"
parameters:
  P-01: { name: enterprise_release_cadence, value: undecided, odr: null }
  P-02: { name: release_cutoff_point, value: undecided, odr: null }
  P-03: { name: council_meeting_cadence, value: undecided, odr: null }
  P-04:
    name: forum_cadences
    value: { domain_triage: undecided, rule_and_hint_review: undecided, provider_binding_review: undecided, cross_domain_working_session: undecided }
    odr: null
  P-05: { name: expedited_review_response_time, value: undecided, odr: null }
  P-06:
    name: finding_response_times
    value:
      critical: { acknowledge: undecided, resolve: undecided }
      high: { acknowledge: undecided, resolve: undecided }
      medium: { acknowledge: undecided, resolve: undecided }
    odr: null
  P-07: { name: publication_objection_window, value: undecided, odr: null }
  P-08: { name: minimum_provisional_period, value: undecided, odr: null }
  P-09: { name: minimum_deprecation_period, value: undecided, odr: null }
  P-10: { name: minimum_test_cases_per_rule_type, value: undecided, odr: null }
  P-11: { name: ai_detector_review, value: { cadence: undecided, precision_threshold: undecided }, odr: null }
  P-12: { name: standards_review_cadence, value: undecided, odr: null }
  P-13: { name: metric_targets, value: undecided, odr: null }
  P-14: { name: phase_durations, value: undecided, odr: null }
  P-15: { name: taxonomy_refresh_cadences, value: {}, odr: null }
  P-16: { name: maximum_expansion_rounds, value: undecided, odr: null }
  P-17: { name: triple_store, value: undecided, odr: null }
  P-18: { name: taxonomy_to_ontology_mapping_predicate, value: undecided, odr: null }
  P-19: { name: test_coverage_thresholds, value: { ratio: undecided, uncovered_severity: undecided }, odr: null }
  P-20: { name: test_time_budgets, value: undecided, odr: null }
  P-21: { name: context_combination_limit, value: undecided, odr: null }
  P-22: { name: obqc_rule_thresholds, value: { catch_rate: undecided, false_alarm_rate: undecided, question_set_size: undecided }, odr: null }
  P-23: { name: intent_selection_threshold, value: { score: undecided, margin: undecided }, odr: null }
placeholders:
  PH-01: { name: enterprise_base_iri, value: undecided, odr: null }
  PH-02: { name: pinned_external_releases, value: undecided, odr: null }
  PH-10: { name: instance_iri_policy, value: undecided, odr: null }
```

The `placeholders` section lists the placeholders that tools read. The [decision register](./decisions.md) lists all placeholders.

---

## Appendix F. Semantic model build and load design

### F.1 Purpose and scope

This appendix defines how the release pipeline builds the semantic model and loads it as triples into a knowledge graph. The semantic model includes the canonical ontologies, the sub-domain ontologies, the SKOS taxonomies, the mapping sets, the intent navigation profiles, the rule catalogs, and the provider binding modules.

SKOS is an RDF vocabulary. A SKOS taxonomy is therefore a set of triples. It loads into the same triple store as the OWL ontologies. The design goal is to keep each kind of content separate, so that the graph keeps ownership, version, maturity, and meaning boundaries.

**In scope**

- The triple form of each content type.
- The build steps that make loadable graph files.
- The named graph design and the graph manifest.
- The load procedure, the reasoning boundary, and the load checks.
- The query patterns that agents and tools use.

**Out of scope**

- The selection of the triple store product (P-17).
- Customer facts. They stay in the per-question working ABox (Ontology Design Specification Section 11.6).
- A copy of the data model catalog. The graph holds identifiers and reviewed mappings only.

**REQ-GL-1.** The graph build SHALL use only release candidates that the integration pipeline selected (Section 9.2) and only content at the maturity that the target graph needs (REQ-GL-12).

**REQ-GL-2.** The graph build SHALL be deterministic. The same release input SHALL give the same graph files and the same hashes.

**REQ-GL-3.** A tool that needs an undecided parameter (P-17, P-18, PH-01) SHALL fail closed (REQ-CFG-3).

### F.2 What loads as triples

Each content type has one source format, one triple form, and one target graph kind. A graph kind is a type of named graph (Section F.4).

| Content | Source in the repository | Triple form | Target graph kind |
|---|---|---|---|
| SKOS schemes: `skos:ConceptScheme`, `skos:Concept`, `skos:prefLabel`, `skos:altLabel`, `skos:definition`, `skos:broader`, `skos:narrower`, `skos:inScheme` | `semantic-model/shared/taxonomies/schemes/{scheme}/{version}/scheme.ttl`; domain and product-domain `taxonomies/schemes` | Loaded as they are. No conversion. | `taxonomy` |
| Taxonomy hub data: partition overlay, crosswalks, scheme and mapping registries | `shared/taxonomies/partition-overlay`, `crosswalks`, `registries` | Loaded as they are | `taxonomy` |
| Standards ontologies: core, RTV, CRV, TLV, `ent`, external extracts, alignments, with their characteristics parts | `shared/ontologies/*` | OWL in RDF. Loaded as they are. A characteristics part is its own graph. | `tbox` |
| Canonical and sub-domain Entity Schemas, with their characteristics parts | `federated/domains/{domain}/...` | OWL in RDF. Loaded as they are. A characteristics part is its own graph. | `tbox` |
| Rule Schemas, rule catalogs, hint catalogs | Domain and sub-domain rule folders | RDF. The generated executables stay as linked files. Only their IRIs and hashes load. | `rules` |
| Intent navigation profiles (`nav:` triples) | `federated/product-domains/{product-domain}/views/intent-profiles/{profile}/profile.ttl` | Loaded as they are | `profile` |
| Taxonomy-to-ontology and taxonomy-to-data-asset mappings | `*.sssom.tsv`, and reviewed catalog mappings | Converted to RDF by the build (Section F.5, step 4) | `mapping` |
| Product-domain views | `federated/product-domains/{product-domain}/views/{view}/view.ttl` | `nav:includesTerm` and `nav:includesScope` triples only (Ontology Design Specification Section 16.7). Loaded as they are. | `view` |
| `nav:` vocabulary and `nav-shapes.ttl` | `semantic-model/shared/taxonomies/navigation/` | Loaded as they are. The vocabulary is not loaded into a `tbox` graph, so the reasoner does not read it. | `meta` |
| Provider binding modules: tool descriptors, provider profiles, system-of-record claims | `federated/product-domains/{product-domain}/provider-bindings/{binding}/` | TLV and `ent` triples. Loaded as they are. Payload mapping files stay as linked files. | `binding` |
| Output variants and response shapes (TLV and SHACL) | `federated/product-domains/{product-domain}/provider-bindings/{binding}/response-shapes/{variant}/shape.ttl` | Loaded as they are. SHACL shapes are data in this graph. The reasoner does not run on them. | `binding` |
| Process models (BPMN) | `process-models/{process}/{version}/process.bpmn` | Only the links that other content needs load: task IRI, process IRI, and `nav:implementsIntent`. A BPMN file is not loaded as RDF in full. | `profile` |
| Data model element references | Reviewed mappings that the catalog adapter exports | One record per mapping: source element identifier, object type, target, relation, model version. | `mapping` |
| Governance metadata: owner, maturity, version, provenance | Registry export | RDF with `ent:` and PROV-O | `meta` |

### F.3 Build and load architecture

```mermaid
flowchart LR
  subgraph SRC["Source (semantic-model/)"]
    T["Taxonomy schemes<br/>(SKOS Turtle)"]
    O["Ontologies<br/>(OWL Turtle)"]
    R["Rules, hints<br/>(RDF)"]
    P["Intent profiles<br/>(nav: Turtle)"]
    M["Mapping sets<br/>(SSSOM TSV)"]
    B["Provider bindings<br/>(TLV Turtle)"]
    C["Catalog mappings<br/>(data model references)"]
  end
  REL["Release candidate set<br/>(from the integration pipeline)"]
  subgraph BUILD["Graph builder (onto-graph build)"]
    S1["1 Select and pin"]
    S2["2 Parse and normalize"]
    S3["3 Convert mappings to RDF"]
    S4["4 Assign graph IRIs"]
    S5["5 Derive inferred triples"]
    S6["6 Write N-Quads and manifest"]
  end
  subgraph LOAD["Graph loader (onto-graph load)"]
    L1["Stage"]
    L2["Validate (shapes, checks)"]
    L3["Promote"]
  end
  ST[("Triple store<br/>(P-17)")]
  Q["Query pack and agent APIs<br/>(SPARQL)"]
  SRC --> REL --> S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> L1 --> L2 --> L3 --> ST --> Q
```

The graph builder and the graph loader are two separate programs. The builder has no store connection. The loader has no knowledge of the source formats. The graph manifest is the only link between them.

```mermaid
sequenceDiagram
  autonumber
  participant ECI as Integration pipeline
  participant GB as Graph builder
  participant RG as Registry
  participant GL as Graph loader
  participant ST as Triple store (staging)
  participant PR as Triple store (live)
  participant PUB as Release publisher

  ECI->>GB: Candidate set and release id
  GB->>RG: Read owner, version, maturity of each module
  GB->>GB: Parse, convert SSSOM, assign graph IRIs, derive inferred graph
  GB-->>ECI: Graph files, graph manifest, hashes
  ECI->>GL: Manifest
  GL->>ST: Load each named graph
  GL->>ST: Run load checks and shapes
  alt A check fails
    GL-->>ECI: Loader report with findings. Staging is dropped.
  else All checks pass
    GL->>PR: Promote the graphs of the release
    GL-->>PUB: Loader report and graph snapshot hash
  end
```

### F.4 Named graph design

**How to load them.** Put each module version, scheme version, and mapping set version in its own named graph. Keep the OWL axioms apart from the SKOS and `nav:` graphs. This prevents taxonomy links from acting as ontology axioms.

**Graph IRI pattern**

```text
{base}graph/{kind}/{module-id}/{version}
```

`{base}` is the enterprise base IRI (PH-01). `{kind}` is one graph kind from the table below. `{module-id}` is the module identifier in the registry. `{version}` is the semantic version.

| Graph kind | Content | Owner of the content | OWL reasoning | Included in the OWL 2 RL projection |
|---|---|---|---|---|
| `tbox` | Standards, Entity Schemas, alignments | Standards team, domain or sub-domain owner | Yes | Yes |
| `rules` | Rule Schemas, rule catalogs, hint catalogs | Domain or sub-domain owner | No | No. Executables are separate. |
| `taxonomy` | SKOS schemes, partition overlay, crosswalks | Taxonomy owner | No | No |
| `mapping` | Mapping records from SSSOM and catalog mappings | Mapping author, reviewed by the term owners | No | No |
| `profile` | Intent navigation profiles, process links | Product or service owner | No | No |
| `view` | Product-domain views | Product or service owner | No | No |
| `binding` | Provider binding modules | Product or service owner and data provider | No | No |
| `meta` | Governance metadata, graph manifest | Governance team | No | No |
| `inferred` | Triples that the builder derives from `tbox` graphs | Graph builder | Output only | n/a |

```mermaid
flowchart TB
  subgraph REL["Release graph set"]
    TB["tbox graphs<br/>(OWL axioms)"]
    TX["taxonomy graphs<br/>(SKOS)"]
    MP["mapping graphs<br/>(SSSOM as RDF)"]
    PF["profile graphs<br/>(nav:)"]
    VW["view graphs"]
    BD["binding graphs<br/>(TLV)"]
    RL["rules graphs"]
    IN["inferred graph"]
    MT["meta graph<br/>(manifest, owners, versions)"]
  end
  PF -- "nav:forIntent" --> TX
  PF -- "nav:usesDataConcept" --> TX
  PF -- "nav:requiresOntologyTerm" --> TB
  PF -- "nav:usesProductView" --> VW
  PF -- "nav:requiresSubdomain" --> TB
  MP -- "subject: data concept" --> TX
  MP -- "object: class or property" --> TB
  BD -- "binds to approved scope" --> TB
  BD -- "tool provides term" --> TB
  RL -- "operand scope" --> TB
  IN -. "derived from" .-> TB
  MT -. "describes every graph" .-> REL
```

The graphs link to each other by IRI only. A concept in a taxonomy graph refers to an ontology term by that term's IRI. No graph copies the content of another graph.

**The graph manifest.** The builder writes one manifest for each release. The manifest lists every named graph. The loader and the query pack read the manifest to know which graphs belong to the release.

```yaml
# build/graph/manifest.yaml
release: "{release-id}"
base_iri: "{{PH-01}}"
toolkit_image: "{pinned-image}"
graphs:
  - iri: "{base}graph/taxonomy/{scheme}/{version}"
    kind: taxonomy
    module: "{module-iri}"
    version: "{version}"
    owner: "{owner-id}"
    maturity: Release
    file: "taxonomy/{scheme}-{version}.nq"
    sha256: "{hash}"
    triples: 0          # filled by the builder
  - iri: "{base}graph/mapping/{mapping-set}/{version}"
    kind: mapping
    derived_from: "shared/taxonomies/mappings/to-ontology/{file}.sssom.tsv"
    sha256: "{hash}"
  - iri: "{base}graph/inferred/{release-id}"
    kind: inferred
    derived_from: ["{tbox graph iri}", "..."]
```

**REQ-GL-4.** Every named graph in a release SHALL have one entry in the manifest with its kind, module IRI, version, owner, maturity, source, and hash.

**REQ-GL-5.** A triple SHALL belong to exactly one source graph. A triple in the `inferred` graph SHALL NOT also be in a source graph.

**REQ-GL-6.** The graph IRI SHALL contain the module version. A new version is a new graph. The loader SHALL NOT edit a graph in place.

### F.5 Build procedure

The graph builder is the program `onto-graph build`. It runs in the toolkit image (Section 11).

| # | Step | Detail | Fails when |
|---|---|---|---|
| 1 | Select and pin | Read the candidate set from the integration pipeline. Keep Release-maturity content for a release graph. Keep Provisional content too for an integration graph. Record the versions. | A module version is missing in the registry |
| 2 | Parse and normalize | Parse each source file with the V-01 parsers. Write each graph as N-Quads. Sort the quads. Use fixed blank node labels. Use one language-tag case rule. | A parse error |
| 3 | Resolve base IRI | Replace `{{PH-01}}` only where the source file marks a template. Source files that already use a real IRI stay unchanged. | PH-01 is undecided |
| 4 | Convert mappings to RDF | Convert each SSSOM TSV file to RDF with the SSSOM tools. Make one `sssom:Mapping` resource for each record, with `sssom:subject_id`, `sssom:predicate_id`, `sssom:object_id`, `sssom:mapping_justification`, `sssom:confidence`, author, and the mapping set version. Convert the data model mapping records to the same form. Add `ext_` fields for the object type, the source identifier, and the model version or extraction time. | A record has no justification, no review status, or no relation (REQ-TAX-11) |
| 5 | Assign graph IRIs | Apply the pattern of Section F.4. | Two files claim one graph IRI |
| 6 | Derive inferred triples | Run the OWL reasoner on the reasoner input (Ontology Design Specification REQ-DT-3) of the merged `tbox` graphs only. Write only the new triples to the `inferred` graph. Run the OWL 2 RL projection of V-14 on the same input. | The reasoner finds an inconsistent ontology (V-13) |
| 7 | Add metadata | Write the `meta` graph from the registry: owner, steward, maturity, version, and PROV-O records (`prov:wasDerivedFrom` the source file, `prov:wasGeneratedBy` the build run). | none |
| 8 | Write outputs | Write the graph files, the manifest, and the hashes. | none |

**Mapping conversion example**

Source record (SSSOM TSV, shortened):

```text
subject_id          predicate_id   object_id        mapping_justification        confidence
dc:TransactionAct   {P-18}         fin:Transaction  semapv:ManualMappingCuration 0.9
```

Resulting triples (Turtle form):

```turtle
@prefix sssom: <https://w3id.org/sssom/> .
@prefix semapv: <https://w3id.org/semapv/vocab/> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix dc: <https://onto.example/test/tax/data-concept/> .
@prefix fin: <https://onto.example/test/dom/finance/fin/> .

# Example IRIs in the test namespace. The predicate is the P-18 value; rdfs:seeAlso is an example only.
<https://onto.example/graph/mapping/dc-to-ontology/1.0.0#m-0001>
    a sssom:Mapping ;
    sssom:subject_id dc:TransactionAct ;
    sssom:predicate_id rdfs:seeAlso ;
    sssom:object_id fin:Transaction ;
    sssom:mapping_justification semapv:ManualMappingCuration ;
    sssom:confidence 0.9 .
```

The predicate comes from the configuration (P-18). The builder does not choose it. The builder SHALL NOT emit `owl:sameAs`, `owl:equivalentClass`, or `skos:exactMatch` for a link between a SKOS concept and an OWL term (Ontology Design Specification Section 14.4).

**Build output layout**

```text
build/graph/
  manifest.yaml
  tbox/        {module}-{version}.nq
  rules/       {module}-{version}.nq
  taxonomy/    {scheme}-{version}.nq
  mapping/     {mapping-set}-{version}.nq
  profile/     {product-domain}-{profile}-{version}.nq
  view/        {product-domain}-{view}-{version}.nq
  binding/     {product-domain}-{binding}-{version}.nq
  inferred/    {release-id}.nq
  meta/        {release-id}.nq
  reports/     build-report.json
```

**REQ-GL-7.** The builder SHALL NOT load customer data, client data, or the content of the data model catalog. It SHALL load only the reviewed mapping records and the stable identifiers that they hold.

**REQ-GL-8.** The builder SHALL NOT change the source files. It SHALL write only to the `build/` area.

**Toolkit mapping**

| Step | Template component (D-43) |
|---|---|
| 2, 7 | An RDF library in `source/libs/rdf` |
| 4 | SSSOM tools, with the conversion in `source/libs/graph` |
| 6 | ROBOT with the reasoners of Table 25-2 |
| 8 | `source/libs/graph` writer and hasher |

The builder code goes in `source/libs/graph/`. The command-line program `onto-graph` goes in `source/apps/cli/onto-graph/`.

### F.6 Load procedure

The graph loader is the program `onto-graph load`. Use only standard store interfaces: the SPARQL 1.1 Graph Store HTTP Protocol or SPARQL Update (`LOAD ... INTO GRAPH`). Then P-17 can change without a change to the loader design.

```mermaid
stateDiagram-v2
  [*] --> Staged: load graph files into staging
  Staged --> Checked: run load checks and shapes
  Checked --> Failed: a blocking finding
  Checked --> Promoted: all checks pass
  Failed --> [*]: drop staging, write report
  Promoted --> Live: set the current pointer in the meta graph
  Live --> Retired: a newer release goes live
  Retired --> [*]
```

| # | Step | Detail |
|---|---|---|
| 1 | Verify files | Compare each file hash with the manifest. Stop on a mismatch. |
| 2 | Stage | Load each graph file into its named graph in a staging dataset. Do not write to the live dataset. |
| 3 | Count | Compare the triple count of each graph with the manifest. |
| 4 | Check | Run the load checks of Section F.9. |
| 5 | Promote | Copy the staged graphs of the release to the live dataset. Do this in one transaction when the store supports it. Otherwise use a new live dataset and switch the pointer. |
| 6 | Point | Write `{base}graph/meta/current` with the release id and the manifest hash. |
| 7 | Report | Write the loader report: graphs, counts, check results, timings. |

**REQ-GL-9.** A release graph set SHALL be immutable after promotion. A change is a new release.

**REQ-GL-10.** A failed load SHALL leave the live dataset unchanged.

**REQ-GL-11.** The loader SHALL keep at least the previous release graph set available for rollback. The rollback is a pointer change. The retention period is a configuration value that the platform lead decides. It is not in this document.

**REQ-GL-12.** The integration graph SHALL include Provisional content. The release graph SHALL include only Release-maturity content (Section 9.3, REQ-REL-1). The two graphs SHALL be in separate datasets. They SHALL NOT share a dataset.

**Integration graph and release graph**

| Item | Integration graph | Release graph |
|---|---|---|
| Built by | Integration pipeline, every candidate set | Release publisher, at cut-off |
| Maturity | Provisional and Release | Release only |
| Used by | Enterprise checks, detector, impact analyzer | Agents, runtime bundle, catalog APIs |
| Lifetime | Replaced on each build | Kept by the retention rule |

### F.7 Reasoning boundary

The design allows OWL reasoning only on `tbox` graphs. The taxonomy, mapping, profile, view, binding, and rules graphs are navigation and governance data. They are for queries. They are not for entailment.

| Graph kind | Reasoning | Reason |
|---|---|---|
| `tbox` | OWL consistency (V-13) and OWL 2 RL projection (V-14) | These are the logical axioms. |
| `taxonomy` | None. Use property paths in queries. | `skos:broader` is not `rdfs:subClassOf`. It is not transitive by default. |
| `mapping` | None | A mapping is a reviewed link. It is not an identity axiom. |
| `profile` | None | `nav:` links are annotation-style (Ontology Design Specification Section 14.7). |
| `rules` | None. Queries find rule instances by the path `rdf:type/rdfs:subClassOf*` across the `rules` and `tbox` graphs. | Rule instances are data. The CRV kinds are in the `tbox` graph (Ontology Design Specification Section 10.6). |
| Others | None | Descriptive data |

**Rules for the reasoner input**

1. The reasoner reads `tbox` graphs only, after the datatype transformation of Ontology Design Specification REQ-DT-3. The loaded graphs keep the original datatypes. The builder SHALL NOT merge a `taxonomy`, `mapping`, or `profile` graph into the reasoner input.
2. Do not materialize `skos:broaderTransitive`. Use the property path `skos:broader+` in queries.
3. Do not add `rdfs:subClassOf` for any `skos:broader` link.
4. Do not infer a class from a concept or a concept from a class.

**REQ-GL-13.** The builder SHALL give the reasoner only the union of `tbox` graphs. The loader SHALL fail when a SKOS term or a `nav:` term appears as the subject of an axiom in a `tbox` graph.

### F.8 Query patterns

Agents and tools use SPARQL over the release dataset. The manifest names the graphs. Queries SHALL use `FROM` and `FROM NAMED` clauses that the query pack and the runtime APIs generate from the release manifest. They SHALL NOT rely on the default graph of the store: stores differ, and a union default graph can mix the graphs of several releases. The queries below show the patterns. They use the prefixes of the Ontology Design Specification (Table 5-1).

**Pattern 1. From an intent to the resources of an agent route**

```sparql
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
PREFIX nav:  <{base}tax/nav/>

SELECT ?profile ?capability ?view ?term ?dataConcept ?scope
WHERE {
  ?profile a nav:IntentProfile ;
           nav:forIntent ?intent .
  ?intent skos:prefLabel ?label .
  FILTER (lang(?label) = "en" && CONTAINS(LCASE(STR(?label)), "transfer money"))
  OPTIONAL { ?profile nav:supportedByCapability ?capability }
  OPTIONAL { ?profile nav:usesProductView      ?view }
  OPTIONAL { ?profile nav:requiresOntologyTerm ?term }
  OPTIONAL { ?profile nav:usesDataConcept      ?dataConcept }
  OPTIONAL { ?profile nav:requiresSubdomain    ?scope }
}
```

**Pattern 2. From a data concept to ontology terms and data model elements**

```sparql
PREFIX sssom: <https://w3id.org/sssom/>

SELECT ?dataConcept ?term ?justification ?confidence
WHERE {
  GRAPH ?g {
    ?m a sssom:Mapping ;
       sssom:subject_id ?dataConcept ;
       sssom:object_id  ?term ;
       sssom:mapping_justification ?justification .
    OPTIONAL { ?m sssom:confidence ?confidence }
  }
  VALUES ?dataConcept { <{data-concept-iri}> }
}
```

Use the same pattern with the `ext_` object-type field to select data model elements. Filter by the object type (for example, a column or a metric) when the agent needs one level of the model.

**Pattern 3. All narrower concepts of an intent (no reasoning)**

```sparql
SELECT ?narrower WHERE { <{intent-iri}> ^skos:broader+ ?narrower }
```

**Pattern 4. From a canonical term to the tools that provide it**

```sparql
PREFIX tlv: <{framework-base}std/tlv/>

SELECT ?tool ?subdomain
WHERE {
  ?tool a tlv:DataSourceTool ;
        tlv:providesProperty <{property-iri}> ;
        tlv:boundToSubdomain ?subdomain .
}
```

The runtime resolves tools through the TLV descriptors and the provider bindings. The route of Pattern 1 does not link directly to a tool (Ontology Design Specification Section 14.7). Use `tlv:providesInstancesOf` to find tools by class.

**Pattern 5. Provenance of a graph**

```sparql
PREFIX prov: <http://www.w3.org/ns/prov#>

SELECT ?graph ?source ?run
WHERE { GRAPH ?meta { ?graph prov:wasDerivedFrom ?source ; prov:wasGeneratedBy ?run } }
```

**Pattern 6. Candidate output variants of a tool for a request context**

```sparql
PREFIX tlv:  <{framework-base}std/tlv/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?variant (COUNT(?context) AS ?contexts)
WHERE {
  ?variant tlv:variantOfTool <{tool-iri}> .
  OPTIONAL { ?variant tlv:forContext ?context }
  FILTER NOT EXISTS {
    ?variant tlv:forContext ?c .
    FILTER NOT EXISTS {
      VALUES ?request { <{segment-concept-iri}> <{channel-concept-iri}> <{jurisdiction-concept-iri}> }
      ?request skos:broader* ?c .
    }
  }
}
GROUP BY ?variant
ORDER BY DESC(?contexts)
```

The query returns the candidate variants. A variant that names a context that the request does not match is not in the result. The default variant has zero contexts and is always in the result. The runtime then breaks ties by the number of `skos:broader` steps (Ontology Design Specification Section 11.8). Use the property path on the `taxonomy` graph. Do not use reasoning.

**Query pack.** The release includes a query pack: the patterns above, with tests on the end-to-end fixture. The retrieval test runner (V-31) and the agent runtime SHOULD use the same pack.

**Retrieval support.** Agents match user words to concepts. For this, the release publisher SHOULD build a text index (and, if the platform lead approves, a vector index) over the labels, alternative labels, and definitions in the `taxonomy` graphs. The index is an agent view. It is not part of the graph.

### F.9 Validation of the loaded graph

The loader runs the checks below on the staged graphs. They add to the module and enterprise checks of Section 12.

| ID | Check | Method | Severity |
|---|---|---|---|
| GL-01 | File hash and triple count equal the manifest | Hash and count | Critical |
| GL-02 | Every graph has a manifest entry and every manifest entry has a graph | Manifest compare | Critical |
| GL-03 | No IRI is both `skos:Concept` and `owl:Class`, `owl:ObjectProperty`, or `owl:DatatypeProperty` | SPARQL ASK across `taxonomy` and `tbox` graphs | High |
| GL-04 | No `skos:broader` or `skos:narrower` link between a concept and an OWL term | SPARQL ASK | High |
| GL-05 | Every mapping record has a subject, an object, a relation, a justification, and review metadata | SHACL | High |
| GL-06 | Mapping subjects exist in a `taxonomy` graph. Mapping objects exist in a `tbox` graph or in the approved catalog identifier list. | SPARQL | High |
| GL-07 | No mapping uses `owl:sameAs`, `owl:equivalentClass`, or a SKOS mapping predicate with an OWL term | SPARQL ASK | High |
| GL-08 | Every `nav:` target has the type that the `nav-shapes.ttl` shape requires | SHACL (`nav-shapes.ttl`) | High |
| GL-09 | Every profile target exists in a graph of the same release | SPARQL | High |
| GL-10 | Every concept has a language-tagged preferred label and a definition (REQ-TAX-10) | SHACL | High |
| GL-11 | Every product-domain binding links to a sub-domain scope in the same release (V-25) | SPARQL | High |
| GL-12 | No axiom in a `tbox` graph has a SKOS term or a `nav:` term as its subject (REQ-GL-13) | SPARQL ASK | High |
| GL-13 | The `inferred` graph has no triple that is in a source graph (REQ-GL-5) | SPARQL | Medium |
| GL-14 | The query pack passes on the fixture | Query runner | High |
| GL-15 | No customer data, client data, or secret pattern in any graph | Pattern scan | Critical |
| GL-16 | Every `tlv:forContext` value is a concept of a `nav:ContextScheme` in a `taxonomy` graph of the same release, and every `tlv:variantOfTool` value is a tool in a `binding` graph of the same release | SPARQL | High |
| GL-17 | No graph of a release graph set has an IRI that starts with `{base}test/`, and no manifest entry is for a module with `test_only: true` (V-39) | SPARQL and manifest scan | Critical |

A Critical or High finding blocks promotion (REQ-GL-10). A Medium finding goes to the owner as a work item.

### F.10 Things to be aware of

| Topic | Risk | Design response |
|---|---|---|
| Mixed typing (punning) | An IRI that is both a `skos:Concept` and an `owl:Class` can confuse tools and reasoners. | Keep data concepts and canonical classes as separate IRIs. Link them with mapping records. Enforce with GL-03 and GL-04. |
| SKOS is not OWL | A `skos:broader` link looks like a subclass link. It is not. | Do not give SKOS graphs to the reasoner (F.7). Use property paths in queries. |
| SSSOM is not RDF | SSSOM TSV files are not triples until converted. | The build converts them (F.5, step 4). Agree on the P-18 relation before the first build. |
| Mapping meaning | A mapping can be read as an identity claim. | Use a non-SKOS relation. Do not emit identity predicates. Check with GL-07. |
| Data model elements | A full copy of the catalog gets stale and leaks detail. | Load only reviewed mapping records with source identifiers, object types, and model versions. The catalog stays the source (Ontology Design Specification Section 14.6). |
| Response shape is not access control | A reader can think that a shape hides data from a context. | A shape checks the response after entitlement filtering. The provider filters first (REQ-CTX-12). |
| Context is not a fact | A context concept can be read as a statement about a person. | Request context is runtime data. The graph holds only the concepts (REQ-TAX-18). |
| Catalog link is not access | A catalog link does not give a tool or a grant of access. | Runtime access uses provider bindings only (REQ-TAX-12). |
| OWL 2 RL projection | The projection covers Entity Schemas. It does not cover taxonomy or profile content. | Build the projection from `tbox` graphs only. |
| Client data | Client facts in the shared graph break confidentiality rules. | The graph holds governed content only. Facts stay in the working ABox. GL-15 scans for leaks. |
| Version drift | A profile can point to a removed concept. | GL-09 and V-19 find broken links. A removed node stays as a deprecated concept. |
| Store differences | Stores differ in the default graph, the union graph, and the support for transactions. | Use only standard interfaces (F.6). Test with the fixture before any store change. |
| Text search | Users use words that labels do not contain. | Build the text and vector index from labels and alternative labels (F.8). |

### F.11 Interfaces, configuration, and failure handling

**Command-line interface**

| Command | Function |
|---|---|
| `onto-graph build --candidates {file} --target integration\|release --out build/graph` | Run the build (F.5) |
| `onto-graph verify --manifest build/graph/manifest.yaml` | Check hashes and counts (GL-01, GL-02) |
| `onto-graph load --manifest {file} --store {profile} --dataset {name}` | Stage, check, and promote (F.6) |
| `onto-graph rollback --to {release-id}` | Move the current pointer to a retained release |
| `onto-graph query --pack {name} --manifest {file}` | Run the query pack |
| `onto-graph diff --from {release-id} --to {release-id}` | List added, removed, and changed graphs and triples |

**Configuration** (Appendix E)

| Key | Meaning | Status |
|---|---|---|
| `PH-01` | Enterprise base IRI | Undecided |
| `P-17` | Triple store product and version | Undecided |
| `P-18` | Predicate for taxonomy-to-ontology mappings | Undecided |
| Store connection profile | Endpoint and credentials reference. Credentials come from the enterprise secret manager. They are never in the repository. | Platform team decides |
| Retention of previous releases | Number or period | Platform lead decides (REQ-GL-11) |

**Failure handling**

| Failure | Action |
|---|---|
| Undecided parameter | Stop. Open a parameter decision work item (REQ-CFG-3). |
| Parse or conversion error | Fail the build. Report the file and line. |
| Check failure at load | Drop staging. Write the report. Open work items for the owners. |
| Store unavailable | Retry with a limit. Then fail. Do not promote a partial release. |
| Promotion interrupted | Do not move the pointer. Re-run the load. The load is safe to repeat (REQ-GL-6). |

### F.12 Acceptance tests

Run these tests on the end-to-end fixture (Section 12.4), the reference fixture, and the fixture of each domain pack.

| # | Test | Expected result |
|---|---|---|
| T-GL-1 | Build the fixture twice | The graph files and the manifest hashes are identical (REQ-GL-2). |
| T-GL-2 | Load the fixture | All graphs are in the store. Counts equal the manifest. |
| T-GL-3 | Query Pattern 1 for a fixture intent | The query returns the profile with its view, ontology terms, data concepts, and sub-domain scope. |
| T-GL-4 | Query Pattern 2 for a fixture data concept | The query returns the mapped canonical term and the mapped data model element reference. |
| T-GL-5 | Add a fixture IRI that is both a `skos:Concept` and an `owl:Class` | GL-03 blocks the load. |
| T-GL-6 | Add a `skos:broader` link from a concept to a class | GL-04 blocks the load. |
| T-GL-7 | Add a mapping with `owl:equivalentClass` | GL-07 blocks the load. |
| T-GL-8 | Add a profile that points to a missing concept | GL-09 blocks the load. |
| T-GL-9 | Add a SKOS broader chain and run the reasoner | The reasoner output has no new class from the chain (F.7). |
| T-GL-10 | Build a release graph from a set that has a Provisional rule | The release graph has no triple from that rule (REQ-GL-12). |
| T-GL-11 | Interrupt a load before promotion | The live dataset is unchanged (REQ-GL-10). |
| T-GL-12 | Roll back to the previous release | The current pointer changes. Queries return the previous content. |
| T-GL-13 | Run the build with PH-01 undecided | The build stops and reports PH-01 (REQ-GL-3). |
| T-GL-14 | Add a fake client data record to a source file | GL-15 blocks the load. |
| T-GL-15 | Run Pattern 6 for a fixture tool, with a request context of one segment concept and one channel concept | The result has the default variant, the variant of the broader segment concept, and the variants that match both concepts. It does not have a variant for a different channel. |
| T-GL-16 | Add an output variant with a `tlv:forContext` value that is not in a context scheme | GL-16 blocks the load. |

## Appendix G. Decision file schema

The enterprise decision file is the source of truth for enterprise decision outcomes (REQ-CFG-1, Section 25.6). `onto-gov init --pack <pack>` creates it with the outcomes of the pack. The enterprise adds its own outcomes.

```yaml
# governance/decisions.yaml
framework_version: "4.2"
template_version: "{{template version}}"   # also in governance/template.lock (REQ-UPG-1)
pack: financial-services            # or "none"
pack_version: "{{pack version}}"
decisions:
  - id: PH-01                       # an identifier of the decision catalog
    status: decided                 # open | decided
    outcome: "https://onto.example/"   # the value; free text for a question
    decided_on: "{{yyyy-mm-dd}}"
    decided_by: "{{owner role}}"
    source: enterprise              # enterprise | pack | framework-default
    odr: "governance/odr/ODR-0001.md"
  - id: Q27
    status: decided
    outcome: "OMG Commons Ontology Library"
    source: pack
    odr: "governance/odr/ODR-0002.md"
  - id: P-20
    status: open
overrides:                          # framework defaults that the enterprise changes (REQ-GATE-3)
  - id: D-42
    outcome: "{{other payload mapping language}}"
    odr: "governance/odr/ODR-0010.md"
```

## Appendix H. File formats of the decision catalog, the reference adapters, and the locks

Track A tools and the reference adapters share these formats. Each file has a `format` key with a version. A tool SHALL stop with exit code 2 on an unknown format or version. A change to a format is a change to the template (D-44), with a migration step when the file is enterprise-owned (REQ-UPG-3).

### H.1 Decision catalog

`governance/catalog/decision-catalog.yaml` is generated at Stage A0 from the enterprise decision records of the decision register (Section 4). It is template-owned.

```yaml
format: decision-catalog/1
framework_version: "4.2"
records:
  - id: PH-10
    title: Instance IRI policy
    phase: 0                  # 0, 1, or "2+"
    stage: 3                  # integer for Phase 0, otherwise null
    criticality: High         # Critical | High | Medium | Low
    owner: "Standards governance team, with data providers"
    guidance: "Define how payload mappings mint instance IRIs ..."
    pack_outcomes:            # outcomes of the packs in packs/ (empty when none)
      financial-services: null
    value_type: free-text     # free-text | iri | integer | number | boolean | duration | enum | object | map | list
    allowed_values: []        # for value_type enum
    value_schema: null        # the entry of Appendix H.1.1 for the record, or null for free-text
```

**REQ-CAT-1.** The generator SHALL read each record from its section `#### {ID} {Title}` in `decisions.md`: the `Phase`, `Criticality`, `Needed by`, `Owner`, `Guidance`, and `FS pack outcome` fields. The `Needed by` field is the only source of the stage.

**REQ-CAT-2.** The generator SHALL fail when a stage table of Section 4.1 of the register lists a record at a stage that differs from its `Needed by` field, when a record is in no table, when a record has no `Phase`, `Criticality`, `Needed by`, `Owner`, or `Guidance` field, or when a criticality is not Critical, High, Medium, or Low. The generator does not fill a missing field from another field. The stage tables are generated views of the record fields. They are not a second source.

**REQ-CAT-3.** A record has `value_type: free-text` unless `governance/catalog/decision-value-types.yaml` states another type for its identifier. The template ships this file with the content of Appendix H.1.1: an entry for each record that a tool reads as a value (Appendix E). Stage A0 copies it. `onto-gov decisions check` and `onto-gov config validate` validate an outcome against the type (REQ-GATE-2).

### H.1.1 Decision value types

`governance/catalog/decision-value-types.yaml` is template-owned. Copy it as it is. A change of a type is a change of this specification.

Types: `free-text` (any text), `iri` (an absolute IRI), `integer`, `number` (decimal), `boolean`, `duration` (ISO 8601 duration, for example `P2W`), `enum` (one of `allowed_values`), `object` (the keys of `fields`, each with its own type), `map` (keys that the enterprise names, each value of the type `values`), and `list` (items of the type `items`). `min` and `max` limit an `integer` or `number`. `ends_with` limits an `iri`.

```yaml
format: decision-value-types/1
records:
  PH-01: { value_type: iri, ends_with: "/" }                # enterprise base IRI
  PH-02:                                                    # pinned external releases (Appendix H.7)
    value_type: list
    items:
      value_type: object
      fields:
        id: { value_type: free-text }
        purpose: { value_type: free-text }
        release: { value_type: free-text }
        url: { value_type: iri }
        sha256: { value_type: free-text }
  PH-10: { value_type: free-text }                          # instance IRI policy
  P-01: { value_type: duration }                            # enterprise release cadence
  P-02: { value_type: duration }                            # release cut-off: time before the release date
  P-03: { value_type: duration }                            # council meeting cadence
  P-04:                                                     # forum cadences
    value_type: object
    fields:
      domain_triage: { value_type: duration }
      rule_and_hint_review: { value_type: duration }
      provider_binding_review: { value_type: duration }
      cross_domain_working_session: { value_type: duration }
  P-05: { value_type: duration }                            # expedited review response time
  P-06:                                                     # finding response times
    value_type: object
    fields:
      critical: { value_type: object, fields: { acknowledge: { value_type: duration }, resolve: { value_type: duration } } }
      high: { value_type: object, fields: { acknowledge: { value_type: duration }, resolve: { value_type: duration } } }
      medium: { value_type: object, fields: { acknowledge: { value_type: duration }, resolve: { value_type: duration } } }
  P-07: { value_type: duration }                            # publication objection window
  P-08: { value_type: duration }                            # minimum Provisional period
  P-09: { value_type: duration }                            # minimum deprecation period
  P-10: { value_type: integer, min: 1 }                     # minimum test cases per rule type
  P-11:                                                     # AI detector review
    value_type: object
    fields:
      cadence: { value_type: duration }
      precision_threshold: { value_type: number, min: 0, max: 1 }
  P-12: { value_type: duration }                            # standards review cadence
  P-13: { value_type: free-text }                           # metric targets (no check enforces them)
  P-14: { value_type: map, values: { value_type: duration } }   # phase durations, by phase
  P-15: { value_type: map, values: { value_type: duration } }   # taxonomy refresh cadences, by source
  P-16: { value_type: integer, min: 1 }                     # maximum expansion rounds
  P-17: { value_type: free-text }                           # triple store product and version
  P-18: { value_type: iri }                                 # taxonomy-to-ontology mapping predicate
  P-19:                                                     # test coverage thresholds
    value_type: object
    fields:
      ratio: { value_type: number, min: 0, max: 1 }
      uncovered_severity: { value_type: enum, allowed_values: [Critical, High, Medium, Low] }
  P-20:                                                     # test time budgets, by test level
    value_type: map
    values: { value_type: object, fields: { budget: { value_type: duration }, timeout: { value_type: duration } } }
  P-21: { value_type: integer, min: 1 }                     # context combination limit
  P-22:                                                     # OBQC rule thresholds
    value_type: object
    fields:
      catch_rate: { value_type: number, min: 0, max: 1 }
      false_alarm_rate: { value_type: number, min: 0, max: 1 }
      question_set_size: { value_type: integer, min: 1 }
  P-23:                                                     # intent selection threshold
    value_type: object
    fields:
      score: { value_type: number, min: 0, max: 1 }
      margin: { value_type: number, min: 0, max: 1 }
```

### H.2 Owners and groups (identity reference adapter)

```yaml
# governance/owners.yaml
format: owners/1
people:
  - { id: "alice", name: "Alice Example", roles: [domain-owner] }
groups:
  - { id: "standards-governance-team", members: ["alice"] }
paths:                             # input of the code owner file
  - pattern: "/semantic-model/shared/ontologies/core/"
    owners: ["standards-governance-team"]        # any one of these approves for GitHub
    required_approvals: ["standards-governance-team", "council"]   # every group must approve
```

**REQ-OWN-1.** `onto-gov owners check` SHALL verify, without access to an enterprise system, that every owner in a manifest resolves to a person or group of `governance/owners.yaml`, that every group in `paths` exists, and that every path pattern matches at least one folder. The change review and approval workflow (Table 25-3) SHALL verify, through the source control adapter, that each pull request has an approval from every group of `required_approvals` for each changed path. A code owner file cannot state "all of these groups". The generated code owner file lists all `owners` of a path on one line, and the check enforces the joint rule.

**REQ-OWN-2.** `onto-gov owners build` SHALL generate the code owner file `.github/CODEOWNERS` from `governance/owners.yaml` (Repository Design Specification). `onto-gov owners check` SHALL fail when the code owner file differs from the generated one.

### H.3 Adapter selection

```yaml
# governance/config/adapters.yaml
format: adapters/1
toolkit_image: "{image-registry}/{toolkit-image}@sha256:<64 hex digits>"
adapters:
  identity:         { kind: file,   path: governance/owners.yaml }
  source-control:   { kind: github }
  work-tracking:    { kind: file,   path: governance/work-items/ }
  messaging:        { kind: file,   path: build/notifications/ }
  data-catalog:     { kind: file,   path: build/catalog/ }
  tool-registry:    { kind: file,   path: registries/tools.yaml }
  policy-service:   { kind: file,   path: registries/scopes.yaml }
  taxonomy-source:  { kind: file,   path: inbox/taxonomies/ }
  artifact-source:  { kind: file,   path: vendor/ }
  signing:          { kind: file,   path: build/keys/ }
  artifact-store:   { kind: file,   path: build/releases/ }
  triple-store:     { kind: embedded, path: build/graph/ }
  portal:           { kind: file,   path: build/docs/ }
  llm:              { kind: off }
  ai-runner:        { kind: off }
  runtime-feedback: { kind: file,   path: inbox/runtime-feedback/ }
```

`kind: file`, `embedded`, and `github` name the reference adapters. `kind: off` is valid only for `llm` and `ai-runner`. Any other kind names an enterprise adapter, which needs contract tests that pass (REQ-CTL-7).

### H.4 Registries

```yaml
# registries/tools.yaml
format: tool-registry/1
tools:
  - { id: "agreement-list", kind: http, endpoint: "https://api.example/tools/agreement-list", owner: "provider-team" }
  - { id: "party-profile", kind: mcp, server: "mcp.example", tool: "PartyProfile", owner: "provider-team" }
```

```yaml
# registries/scopes.yaml
format: scope-registry/1
scopes:
  - { name: "fixture.agreement.read", owner: "security-team", status: approved }
```

```yaml
# registries/consumers.yaml
format: consumer-registry/1
consumers:
  - id: "advice-agent"
    owner: "ai-platform-team"
    uses_terms: ["https://onto.example/test/dom/agreement/agr/ServiceAgreement"]
    uses_tools: ["agreement-list"]
    contract_tests: ["tests/consumers/advice-agent/"]
```

**REQ-REG-1.** The file-based registry is an index that `onto-gov` rebuilds on each run from the manifests, the module files, the decision file, `governance/owners.yaml`, and the registry files above (REQ-GM-3). It writes the index to `build/registry/index.json`. Nobody commits or edits the index. Each key query of Section 19.2 reads the index.

### H.5 Work items and runtime feedback

```yaml
# governance/work-items/WI-0001.yaml
format: work-item/1
id: WI-0001
type: finding                 # finding | parameter-decision | release-task | runtime-signal | upgrade
key: "V-29:agrri:TotalMonthlyFees-v1"    # the idempotency key (REQ-CTL-6)
title: "Formula input has no tool"
owner: "business-rule-owner"
status: open                  # open | in-progress | closed
created_on: "2026-12-03"
evidence: "build/reports/onto-check.json#/findings/3"
```

A second run with the same `key` updates the existing file and creates no new file (REQ-CTL-6).

```json
{"format":"runtime-signal/1","signal":"no-tool-in-scope","class":"https://onto.example/dom/agreement/agr/ServiceAgreement","count":4,"at":"2026-12-03T10:00:00Z"}
```

Each line of a file in `inbox/runtime-feedback/` is one JSON object like this one. The signal names are the rows of Section 20.2.

### H.6 Locks

```yaml
# governance/template.lock
format: template-lock/1
template_version: "1.0.0"
framework_version: "4.2"
pack: financial-services
pack_version: "1.0.0"
base: "https://onto.example/"        # the enterprise base used to render the files (REQ-UPG-8)
files:
  - { path: "source/apps/cli/onto_gov/cli.py", class: template-owned, sha256: "<64 hex digits>" }
  - { path: "fixtures/financial-services/README.md", class: pack-owned, sha256: "<64 hex digits>" }
```

```yaml
# governance/agents.lock
format: agents-lock/1
targets: [claude-code, grok-build-desktop, grok-build-terminal, copilot]   # the keys of source/agents/targets.yaml
files:
  - { path: ".claude/skills/onto-review/SKILL.md", source: "source/skills/onto-review/SKILL.md", sha256: "<64 hex digits>" }
```

`class` is `template-owned` or `pack-owned` (REQ-UPG-1). The digest is SHA-256 over the bytes of the file as rendered with `base` (REQ-UPG-8).

### H.7 Pack decision file

The decision file of a pack (`docs/domains/{pack}/decisions.yaml` in the distribution, `packs/{pack}/decisions.yaml` in the template) keeps its `decisions` list. It has two more keys. `onto-gov init --pack` reads the file.

```yaml
pack: financial-services
pack_version: "1.0.0"
framework_version: "4.2"
supports_template_versions: ">=1.0.0 <2.0.0"
decisions: []                        # the pack outcomes, as in earlier versions
external_releases:                   # REQ-LIC-3; the releases that the pack fixture was tested with
  - id: omg-commons
    purpose: foundation ontology (Q27)
    release: "TBD-BEFORE-STAGE-A9"
    url: "TBD-BEFORE-STAGE-A9"
    sha256: "TBD-BEFORE-STAGE-A9"
  - id: fibo-production
    purpose: industry reference ontology (Q28)
    release: "TBD-BEFORE-STAGE-A9"
    url: "TBD-BEFORE-STAGE-A9"
    sha256: "TBD-BEFORE-STAGE-A9"
staging:                             # content that init does not copy into the enterprise model
  baseline_rules: catalog/baseline/  # copied to federated/domains/ when the domain owner confirms the domain (Phase 1)
```

**REQ-PACK-1.** Stage A9 SHALL replace each `TBD-BEFORE-STAGE-A9` value with a real release identifier, URL, and checksum. The framework owner supplies them. `onto-gov init` fails when a value is still `TBD-BEFORE-STAGE-A9`. The pack release pins are the default of PH-02. The enterprise confirms or replaces them in Phase 0, Stage 3.

**REQ-PACK-2.** `onto-gov init` gets each release in `external_releases` into `vendor/` through the artifact source adapter, and verifies its checksum. It fails closed on a mismatch. It SHALL NOT copy baseline rule content into `semantic-model/federated/domains/`. The fixture of the pack holds that content as samples (`test_only: true`) until the domain owner confirms a domain (Phase 1).

## Appendix I. JVM runner protocol

FEEL-Scala, DMN-Scala, ROBOT, ELK, and HermiT are JVM libraries. The Python CLIs call them through one JVM runner in the toolkit image. A fresh JVM for each call costs seconds, so the runner serves many requests in one process.

**REQ-JVM-1.** The toolkit image SHALL contain one executable, `onto-jvm`. Its source is in `source/pipelines/toolkit-image/jvm-runner/`. It has the pinned libraries of Table 25-2 on its class path.

**REQ-JVM-2.** A Python CLI SHALL start at most one `onto-jvm` process for each CLI run. It sends requests over standard input as JSON Lines. The runner answers each request with one JSON line on standard output, in request order. The runner writes logs only to standard error.

**REQ-JVM-3.** A request is `{"id": "<string>", "op": "<operation>", "args": { }}`. A response is `{"id": "<string>", "ok": true, "result": { }}` or `{"id": "<string>", "ok": false, "error": {"code": "<code>", "message": "<text>"}}`. An error code is `BAD_REQUEST`, `UNSUPPORTED`, `ENGINE_ERROR`, or `TIMEOUT`.

**REQ-JVM-4.** The runner SHALL support these operations:

| Operation | Arguments | Result |
|---|---|---|
| `owl.profile` | `files`, `profile` (`EL` or `RL`) | `in_profile` and the list of violating axioms |
| `owl.reason` | `files`, `reasoner` (`elk` or `hermit`) | `consistent`, `unsatisfiable`, and the inferred subsumptions |
| `owl.explain` | `files`, `axiom` | The justification of the axiom |
| `owl.extract`, `owl.merge` | `files`, the ROBOT options | The path of the output file |
| `feel.parse` | `expression`, `kind` (`expression` or `condition`) | `ok`, and `subset_violations` against Ontology Appendix H.4 |
| `feel.eval` | `expression`, `vars`, `functions` | The value |
| `dmn.validate` | `file` | `ok` and the findings |
| `dmn.eval` | `file`, `inputs` | The outputs |

**REQ-JVM-5.** The runner SHALL be deterministic. It sorts every list in a result, and it sets no clock-dependent value in a result.

**REQ-JVM-6.** A request has a time limit from the parameter P-20 (test time budgets). When P-20 has no outcome, for example in the template pipelines of Track A or before Phase 0, Stage 2, the request has no time limit of its own. The time limit of the job that runs the pipeline then applies, if any, and the report states that the budget is undecided (REQ-CFG-5). On a time limit, the runner answers `TIMEOUT` and keeps serving. When the runner dies, the CLI starts it once more and repeats the request. When it dies again, the CLI exits with code 2.

**REQ-JVM-7.** The Python wrapper is `source/libs/jvm/`. It offers one context manager. CLIs SHALL NOT start JVM tools in any other way (REQ-TK-2). The tests of the wrapper start the runner and run one request of each operation.
