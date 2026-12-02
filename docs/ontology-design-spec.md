# Enterprise Ontology Design Specification
## Structure, standards, FIBO relationships, rule and tool vocabularies, and domain templates for a federated enterprise ontology

| Item | Value |
|---|---|
| Document | Enterprise Ontology Design Specification |
| Version | 3.2 |
| Status | Draft for review. Includes the corrections of the peer reviews of sets 12022026-0900 and 12022026-1302. |
| Scope | The structure of the enterprise ontology and the common vocabularies that all teams use |
| Companion documents | Decision register (`decisions.md`); Enterprise Ontology Governance and Tooling Design Specification v3.2 (the "Governance and Tooling Specification"); Detailed Design Specification v2.2 for the runtime semantic query platform (the "runtime design", or "PD") |
| Replaces | Parts B and G of the Enterprise Ontology Governance Design Specification v2.2 |
| Writing standard | ASD-STE100 Simplified Technical English. Technical names keep their standard form. |

---

## Table of contents

- [How to use this document](#how-to-use-this-document)
- [Key terms](#key-terms)
- [Part A – Purpose and decisions](#part-a--purpose-and-decisions)
  - [1. Purpose](#1-purpose)
  - [2. Design principles](#2-design-principles)
  - [3. Design decisions](#3-design-decisions)
- [Part B – Model structure](#part-b--model-structure)
  - [4. Layered architecture](#4-layered-architecture)
  - [5. Namespaces and modules](#5-namespaces-and-modules)
    - [5.1 Base IRI](#51-base-iri)
    - [5.2 Module types](#52-module-types)
    - [5.3 Module manifest](#53-module-manifest)
  - [6. Dependency rules](#6-dependency-rules)
- [Part C – Standards layer](#part-c--standards-layer)
  - [7. Enterprise core](#7-enterprise-core)
    - [7.1 Purpose](#71-purpose)
    - [7.2 Core areas](#72-core-areas)
  - [8. FIBO and OMG Commons relationships](#8-fibo-and-omg-commons-relationships)
    - [8.1 Three modes of use](#81-three-modes-of-use)
    - [8.2 Adopted patterns](#82-adopted-patterns)
    - [8.3 The party-in-role pattern](#83-the-party-in-role-pattern)
    - [8.4 Known modeling differences with FIBO](#84-known-modeling-differences-with-fibo)
    - [8.5 External standards intake](#85-external-standards-intake)
  - [9. Relationship-Type Vocabulary (RTV)](#9-relationship-type-vocabulary-rtv)
    - [9.1 Purpose](#91-purpose)
    - [9.2 Starter set](#92-starter-set)
    - [9.3 OWL 2 profile split](#93-owl-2-profile-split)
  - [10. Common Rule Vocabulary (CRV)](#10-common-rule-vocabulary-crv)
    - [10.1 Purpose](#101-purpose)
    - [10.2 Class structure](#102-class-structure)
    - [10.3 Business rule kinds](#103-business-rule-kinds)
    - [10.4 Reasoning hint kinds](#104-reasoning-hint-kinds)
    - [10.5 Inputs, operands, and formulas](#105-inputs-operands-and-formulas)
    - [10.6 Retrieval routes](#106-retrieval-routes)
    - [10.7 Business rule metadata](#107-business-rule-metadata)
    - [10.8 Presentation properties](#108-presentation-properties)
  - [11. Tool Vocabulary (TLV)](#11-tool-vocabulary-tlv)
    - [11.1 Purpose](#111-purpose)
    - [11.2 Class structure](#112-class-structure)
    - [11.3 Properties](#113-properties)
    - [11.4 Requirements](#114-requirements)
    - [11.5 Tool binding model](#115-tool-binding-model)
    - [11.6 How an agent builds the working ABox](#116-how-an-agent-builds-the-working-abox)
    - [11.7 Tool selection decision table](#117-tool-selection-decision-table)
    - [11.8 Context-specific response shapes](#118-context-specific-response-shapes)
    - [11.9 Entitlement boundary](#119-entitlement-boundary)
  - [12. Annotation and governance vocabulary](#12-annotation-and-governance-vocabulary)
    - [12.1 Purpose](#121-purpose)
    - [12.2 Required annotations](#122-required-annotations)
    - [12.3 Agent guidance annotations](#123-agent-guidance-annotations)
  - [13. Modeling standards](#13-modeling-standards)
    - [13.1 Pattern library](#131-pattern-library)
    - [13.2 Logic profile](#132-logic-profile)
    - [13.3 The partition test: entity or rule?](#133-the-partition-test-entity-or-rule)
- [Part D – Taxonomy hub structure](#part-d--taxonomy-hub-structure)
  - [14. Taxonomy hub](#14-taxonomy-hub)
    - [14.1 Purpose](#141-purpose)
    - [14.2 Taxonomy roles](#142-taxonomy-roles)
    - [14.3 Structure](#143-structure)
    - [14.4 Crosswalks and ontology mappings](#144-crosswalks-and-ontology-mappings)
    - [14.5 Intent and journey schemes](#145-intent-and-journey-schemes)
    - [14.6 Data concept schemes and data assets](#146-data-concept-schemes-and-data-assets)
    - [14.7 Intent navigation profiles](#147-intent-navigation-profiles)
    - [14.8 Validation and release](#148-validation-and-release)
    - [14.9 Request context schemes](#149-request-context-schemes)
- [Part E – Domain templates](#part-e--domain-templates)
  - [15. Canonical domain ontology template](#15-canonical-domain-ontology-template)
    - [15.1 Definition](#151-definition)
    - [15.2 Candidate domain register](#152-candidate-domain-register)
    - [15.3 Two partitions](#153-two-partitions)
    - [15.4 Entity Schema template](#154-entity-schema-template)
    - [15.5 Rule Schema template](#155-rule-schema-template)
    - [15.6 Published interface](#156-published-interface)
  - [16. Sub-domain ontology template](#16-sub-domain-ontology-template)
    - [16.1 Kinds](#161-kinds)
    - [16.2 Extension contract](#162-extension-contract)
    - [16.3 Parents and depth](#163-parents-and-depth)
    - [16.4 Promotion to canonical](#164-promotion-to-canonical)
    - [16.5 Sub-domain Entity Schema template](#165-sub-domain-entity-schema-template)
    - [16.6 Provider binding module: the line of sight to data providers](#166-provider-binding-module-the-line-of-sight-to-data-providers)
    - [16.7 Product-domain view module](#167-product-domain-view-module)
  - [17. Rule catalog template](#17-rule-catalog-template)
    - [17.1 Content](#171-content)
    - [17.2 Maturity and effectiveness](#172-maturity-and-effectiveness)
    - [17.3 Executables](#173-executables)
    - [17.4 Rule catalog template](#174-rule-catalog-template)
- [Part F – Worked example](#part-f--worked-example)
  - [18. Worked example: household wealth planning](#18-worked-example-household-wealth-planning)
    - [18.1 Source and purpose](#181-source-and-purpose)
    - [18.2 Target structure](#182-target-structure)
    - [18.3 Term mapping](#183-term-mapping)
    - [18.4 Entity Schema excerpts](#184-entity-schema-excerpts)
    - [18.5 Provider binding module: tool descriptors](#185-provider-binding-module-tool-descriptors)
    - [18.6 Business rules](#186-business-rules)
    - [18.7 Reasoning hints and the question slot](#187-reasoning-hints-and-the-question-slot)
    - [18.8 Walkthrough: one question](#188-walkthrough-one-question)
    - [18.9 Changes from the demonstration](#189-changes-from-the-demonstration)
- [Part G – Consumption by agents](#part-g--consumption-by-agents)
  - [19. What the enterprise release gives agents](#19-what-the-enterprise-release-gives-agents)
- [Part H – Placeholders and open questions](#part-h--placeholders-and-open-questions)
  - [20. Placeholders](#20-placeholders)
  - [21. Open questions](#21-open-questions)
- [Part I – Implementation guide](#part-i--implementation-guide)
  - [22. Repository layout](#22-repository-layout)
  - [23. Work packages](#23-work-packages)
    - [WP-O1 Set up namespaces and repositories](#wp-o1-set-up-namespaces-and-repositories)
    - [WP-O2 Build the standards vocabularies](#wp-o2-build-the-standards-vocabularies)
    - [WP-O3 Build the FIBO and Commons modules](#wp-o3-build-the-fibo-and-commons-modules)
    - [WP-O4 Set up the taxonomy hub structure](#wp-o4-set-up-the-taxonomy-hub-structure)
    - [WP-O5 Create canonical domain skeletons](#wp-o5-create-canonical-domain-skeletons)
    - [WP-O6 Create sub-domains, product views, and provider binding modules](#wp-o6-create-sub-domains-product-views-and-provider-binding-modules)
    - [WP-O7 Create rule catalogs and hint catalogs](#wp-o7-create-rule-catalogs-and-hint-catalogs)
    - [WP-O8 Load the worked example as a test fixture](#wp-o8-load-the-worked-example-as-a-test-fixture)
  - [24. Definition of done](#24-definition-of-done)
  - [25. References](#25-references)
- [Appendices](#appendices)
  - [Appendix A. Common Rule Vocabulary 1.2 (Turtle)](#appendix-a-common-rule-vocabulary-12-turtle)
  - [Appendix B. Relationship-Type Vocabulary 1.2 (Turtle)](#appendix-b-relationship-type-vocabulary-12-turtle)
  - [Appendix C. Tool Vocabulary 1.1 (Turtle and SHACL)](#appendix-c-tool-vocabulary-11-turtle-and-shacl)
  - [Appendix D. Annotation and governance vocabulary (Turtle)](#appendix-d-annotation-and-governance-vocabulary-turtle)
  - [Appendix E. Module manifest templates](#appendix-e-module-manifest-templates)

---

### How to use this document

This document has two readers: people who design the ontology, and AI coding agents that build it.

The [Glossary](./glossary.md) defines the acronyms, terms, and identifier patterns that this document uses.

**Conventions**

| Convention | Meaning |
|---|---|
| SHALL, SHALL NOT | Mandatory. A pipeline check enforces the requirement, or a reviewer verifies it. |
| SHOULD | Recommended. Record the reason when you do not follow it. |
| MAY | Optional. |
| `REQ-xxx-n` | A requirement with a stable identifier. Checks and work packages refer to these identifiers. |
| `D-nn` | A design decision. The decision register (`decisions.md`) is the authoritative list. Section 3 lists the decisions that apply to this document. |
| `{{PH-nn}}` | A placeholder. The domain team or the named owner replaces it. The [decision register](./decisions.md) lists every placeholder and gives the instruction. |
| `P-nn` | A governance parameter. The [decision register](./decisions.md) holds the parameters. This document does not set values for parameters. |
| `V-nn` | A validation check. The Governance and Tooling Specification holds the check catalog. |
| Worked example | Content from the household wealth-planning demonstration, expressed in the enterprise structure (Part F). It shows the patterns. It is not approved enterprise content. |

**How an implementing agent uses this document**

1. Read Part B to learn the layers, the modules, and the dependency rules.
2. Read Parts C to E to learn the content of each layer and the templates.
3. Use Part F as the reference fixture. Your modules must pass the same checks as the worked example.
4. Do the work packages of Part I in their numbered order. Each work package gives inputs, steps, outputs, and acceptance checks.
5. Do not invent values for placeholders or parameters. When a work package needs a value that is not decided, stop that step and open a work item for the owner named in the [decision register](./decisions.md).

### Key terms

| Term | Meaning |
|---|---|
| TBox | The schema part of an ontology: classes, properties, and axioms. |
| ABox | The instance part: individuals and the facts about them. |
| Standards layer | The top-level modules that every domain builds on: the enterprise core, the Relationship-Type Vocabulary, the Common Rule Vocabulary, the Tool Vocabulary, and the annotation vocabulary. The standards governance team owns it. |
| Enterprise core | The shared classes that every domain uses with one meaning, for example person, account, and monetary amount. |
| Relationship-Type Vocabulary (RTV) | The small set of top-level relationship types. Every relationship in a domain specializes one of them. |
| Common Rule Vocabulary (CRV) | The meta-model for knowledge rules: business rules and reasoning hints. Every domain Rule Schema is built on it. |
| Tool Vocabulary (TLV) | The meta-model that describes data source tools (MCP tools and APIs): which classes and properties they return, which inputs they need, and how to call them. |
| Knowledge rule | A governed statement stored as data in the knowledge graph and retrieved with the facts it governs. A knowledge rule is a business rule or a reasoning hint. |
| Business rule | A knowledge rule that the business, a regulator, a contract, or a product owns: a constraint, derivation, decision, state transition, or policy. |
| Reasoning hint | A knowledge rule that tells an agent how to retrieve or present facts. It has no business authority. Examples: answer guideline, context gap, expansion hint. |
| Taxonomy hub | The registry that records source taxonomy owners and versions, holds approved crosswalks, and assembles approved schemes for release. It does not change source ownership. |
| Partitioning taxonomy | The one taxonomy that decides domain boundaries and ownership: the enterprise subject-area taxonomy. |
| Intent concept | A SKOS concept that represents a customer job or intended outcome. Labels and cues help an agent find it. It is not a fact about a customer. |
| Data concept | A SKOS concept that classifies an information subject for discovery. The canonical Entity Schema remains the authority for business meaning. |
| Intent navigation profile | A governed set of links from one intent to capabilities, product views, ontology terms, data concepts, and approved scopes. It guides discovery. It does not provide evidence. |
| Request context | The set of context concepts that describe one request: at most one concept from each context scheme (segment, channel, jurisdiction). It is runtime data, not a fact about a customer. |
| Context scheme | A REFERENCE concept scheme for one dimension of request context: segment, channel, or jurisdiction (D-24, in review). |
| Process model | A representation of ordered process activities, branches, and transitions. Use it when journey sequence matters. Do not use SKOS hierarchy for sequence. |
| Data asset | A dataset or data service described in an approved catalog. It is distinct from a business term and a provider field mapping. |
| Domain | A subject area of the business with one accountable owner. |
| Canonical domain ontology | An ontology that holds the enterprise-wide meaning for part of a domain. It does not refer to any source system. |
| Sub-domain ontology | An ontology that specializes one or more canonical ontologies for a line of business, product family, finer subject area, or regional variant. It is the line of sight to data providers. |
| Product-domain view | A product or service view that composes published terms from one or more canonical or sub-domain ontologies. It is a consumer view, not an ontology or ownership boundary. |
| Entity Schema | The TBox partition that defines business entities, attributes, and relationships. |
| Rule Schema | The TBox partition that defines the rule types and hint types of a domain, built on the CRV. |
| Rule catalog | The governed set of rule instances and hint instances (ABox) of a domain or sub-domain. |
| Provider binding module | A module that holds tool descriptors, payload mappings, provider profiles, and system-of-record claims for one or more sub-domain scopes. The data provider owns it. A product-domain folder may store the module. |
| Tool descriptor | An individual of `tlv:DataSourceTool`. It describes one MCP tool or API operation. |
| Output variant | An individual of `tlv:OutputVariant`. It gives the response shape of one tool for a set of context concepts. |
| Response shape | A SHACL node shape that states which classes and properties a tool response contains for one output variant. |
| Working ABox | The temporary graph of facts that an agent builds for one question from tool outputs. It is not part of the enterprise ontology. |
| Enterprise release | A signed, versioned assembly of approved modules. Production agents use only enterprise releases. |
| FIBO | The Financial Industry Business Ontology of the EDM Council. |
| OMG Commons | The OMG Commons Ontology Library. FIBO uses it for domain-independent concepts such as roles and identifiers. |

---

# Part A – Purpose and decisions

## 1. Purpose

This specification defines the structure of one enterprise ontology for a large financial services enterprise. The ontology is the semantic layer for AI agents and for the semantic query platform of the runtime design.

The semantic query platform understands financial services terms. It uses algorithms and models that are tuned to financial terminology. It supports use cases in wealth management, portfolio management, brokerage, workplace services, and transactions. It operates only inside the ontology-based enterprise knowledge graph. Guardrails stop it from answering from knowledge outside that graph.

This specification sets up the structure and the framework. It does not define the content of each domain. Domain content is a placeholder with instructions, so that domain teams can build their parts together and publish them into one enterprise ontology.

**In scope**

- The layers, modules, namespaces, and dependency rules.
- The standards layer: enterprise core, RTV, CRV, TLV, and annotation vocabulary.
- The relationships to FIBO and OMG Commons.
- The structure of the taxonomy hub.
- The templates for canonical domain ontologies, sub-domain ontologies, rule catalogs, and provider binding modules.
- Product-domain views that compose published canonical and sub-domain terms for a product or service.
- How an agent uses tool descriptors to call tools and build the working ABox.
- A worked example from the household wealth-planning demonstration.
- Work packages that an implementing agent can follow.

**Out of scope**

- Roles, decision rights, lifecycle, pipelines, checks, conflict detection, workflows, and the platform. The Governance and Tooling Specification covers these.
- Runtime question processing. The runtime design covers it.

## 2. Design principles

| # | Principle | Meaning |
|---|---|---|
| O1 | One meaning, one owner | Each concept has one definition, in one module, with one accountable owner. |
| O2 | Standards first | Every domain builds on the standards layer. A domain does not create its own top-level relationship types, rule kinds, or tool meta-model. |
| O3 | Reuse industry standards through insulation | Use FIBO and OMG Commons through extraction and alignment modules. Domain modules do not depend directly on the full external standard. |
| O4 | Extend, do not redefine | A sub-domain specializes canonical meaning. It never changes it. |
| O5 | Meaning and rules are separate | What a thing *is* goes in the Entity Schema. What the business *requires, derives, decides, or permits*, and how an agent must retrieve or present facts, goes in the Rule Schema and the rule catalog. |
| O6 | Rules are data | Every knowledge rule is an RDF individual. Engines execute business rules from their executables. The runtime holds no domain rules in code or prompts. |
| O7 | Canonical is provider-neutral | Canonical ontologies refer to no tool, API, or source system. Sub-domains define provider scope. Product-domain views compose published meanings for consumers and do not change ontology ownership. |
| O8 | Facts come only from tools | An agent builds its working ABox only from tool outputs that are aligned to the schema. It does not create facts. |
| O9 | Placeholders, not guesses | Undecided domain content and values stay as registered placeholders until the owner decides them. |

## 3. Design decisions

The [decision register](./decisions.md) holds every design decision, open question, parameter, and placeholder of the specification set. Each record gives the status, the criticality, the owner, the phase that needs it, and the section that specifies it. This document does not keep a copy.

This document specifies decisions D-01 to D-05, D-07, D-09 to D-17, D-21, and D-23 to D-31. Look up the status of a decision in the register before you rely on it.

---

# Part B – Model structure

## 4. Layered architecture

```mermaid
flowchart TB
  EXT["External standards<br/>FIBO Production release, OMG Commons,<br/>W3C vocabularies, ISO code sets"]
  STD["Standards layer<br/>enterprise core, RTV, CRV, TLV,<br/>annotation vocabulary, FIBO extraction<br/>and alignment modules"]
  HUB["Taxonomy hub<br/>partitioning taxonomy, intent and data lenses,<br/>reference schemes, mappings, navigation profiles"]
  CAN["Canonical domain ontologies<br/>Entity Schema and Rule Schema<br/>provider-neutral"]
  SUB["Sub-domain ontologies, depth 1 and 2<br/>Entity Schema and Rule Schema extensions"]
  CAT["Rule catalogs<br/>business rule instances, reasoning hints,<br/>executable artifacts"]
  PBM["Provider binding modules<br/>tool descriptors, payload mappings,<br/>system-of-record claims"]
  TOOLS["Data providers<br/>MCP tools and domain APIs"]
  REL["Enterprise release"]
  AG["AI agents and the semantic query platform"]
  WA["Working ABox<br/>one per question"]

  EXT -->|extract and align| STD
  STD -->|imported by| CAN
  CAN -->|extended by| SUB
  HUB -.->|partitions and classifies| CAN
  HUB -.->|classifies| SUB
  CAN -->|types| CAT
  SUB -->|types| CAT
  SUB -->|line of sight| PBM
  PBM -->|describes| TOOLS
  STD --> REL
  HUB --> REL
  CAN --> REL
  SUB --> REL
  CAT --> REL
  PBM --> REL
  REL --> AG
  AG -->|calls tools selected by descriptors| TOOLS
  TOOLS -->|payloads aligned to schema| WA
  AG -->|applies rules and hints to| WA
```

**Table 4-1. Layers**

| Layer | Content | Kind | Owner | Section |
|---|---|---|---|---|
| External standards | FIBO and OMG Commons releases, W3C vocabularies, ISO code sets | External | External bodies | 8 |
| Standards layer | Core, RTV, CRV, TLV, annotation vocabulary, extraction and alignment modules | TBox | Standards governance team | 6 to 13 |
| Taxonomy hub | SKOS concept schemes, crosswalks, data-concept mappings, and intent navigation profiles | Concept schemes and navigation metadata | Taxonomy, domain, and product owners | 14 |
| Canonical domain ontologies | Entity Schema and Rule Schema per subject area | TBox | Domain owner | 15 |
| Sub-domain ontologies | Specializations of canonical ontologies | TBox | Sub-domain steward | 16 |
| Rule catalogs | Business rule instances, reasoning hint instances, executables | ABox and files | Business rule owners, domain stewards | 17 |
| Provider binding modules | Tool descriptors, payload mappings, system-of-record claims | ABox and mapping files | Data providers | 16.6 |
| Working ABox | Facts for one question | Runtime graph | Runtime platform | 11.6 |

**Governance scope.** Every layer from the standards layer to the provider binding modules is governed. Each has owners, a lifecycle, automated checks, conflict detection, and inclusion in the signed enterprise release. The Governance and Tooling Specification defines these processes. The working ABox is not governed content. It is runtime data, and the runtime design controls it.

## 5. Namespaces and modules

### 5.1 Base IRI

All enterprise IRIs start with the base `{{PH-01}}`. This document uses `https://onto.example/` as the illustrative base.

### 5.2 Module types

**Table 5-1. Module types and IRI patterns**

| Module type | Layer | IRI pattern | Prefix pattern |
|---|---|---|---|
| Enterprise core | Standards | `{base}std/core/` | `core:` |
| Relationship-Type Vocabulary | Standards | `{base}std/rtv/` | `rt:` |
| Common Rule Vocabulary | Standards | `{base}std/crv/` | `crv:` |
| Tool Vocabulary | Standards | `{base}std/tlv/` | `tlv:` |
| Annotation and governance vocabulary | Standards | `{base}std/ent/` | `ent:` |
| Taxonomy navigation vocabulary | Taxonomy hub | `{base}tax/nav/` | `nav:` |
| Intent navigation profile | Taxonomy hub | `{base}tax/profile/{product-domain}/{profile}/` | `navp-{profile}:` |
| Context scheme | Taxonomy hub | `{base}tax/ctx-{dimension}/` | `ctx-{dimension}:` |
| External extraction module | Standards | `{base}std/ext/{name}/` | `ext-{name}:` |
| Alignment module | Standards | `{base}map/aln-{name}/` | `aln-{name}:` |
| Taxonomy scheme | Hub | `{base}tax/{scheme}/` | `{scheme}:` |
| Canonical Entity Schema | Domain | `{base}dom/{domain}/{prefix}/` | `{prefix}:` |
| Canonical Rule Schema | Domain | `{base}dom/{domain}/{prefix}r/` | `{prefix}r:` |
| Sub-domain Entity Schema | Sub-domain | `{base}sub/{subdomain}/{prefix}/` | `{prefix}:` |
| Sub-domain Rule Schema | Sub-domain | `{base}sub/{subdomain}/{prefix}r/` | `{prefix}r:` |
| Provider binding module | Binding (scoped to one or more sub-domains) | `{base}bind/{provider}/{binding}/` | `{prefix}t:` |
| Output variant module | Binding | `{base}bind/{provider}/{binding}/variant/{tool}/{variant}/` | `{prefix}tv:` |
| Product-domain view | Product domain | `{base}product/{product-domain}/view/` | `{prefix}v:` |
| Characteristics part of a module | Same as its module (Section 9.3) | `{module IRI}characteristics/` | The prefix of its module |
| Test fixture module | Test only | `{base}test/` followed by the pattern of the module type it copies | `t-{prefix}:` |
| Rule catalog | Domain or sub-domain | `{base}rules/{domain-or-subdomain}/` | `{prefix}ri:` |
| Instance IRIs in the working ABox | Runtime | `{{PH-10}}` | none |

**REQ-NS-1.** Each module SHALL have one owner, one namespace, and one semantic version.

**REQ-NS-2.** Term IRIs SHALL be version-independent. The module SHALL also have an `owl:versionIRI` with the version number.

**REQ-NS-3.** An IRI SHALL NOT be reused for a different meaning. A retired term keeps a tombstone.

**REQ-NS-4.** Prefixes SHALL be unique in the enterprise. The registry allocates them.

**REQ-NS-5.** The namespace `{base}test/` and module prefixes that start with `t-` are reserved for test fixtures (D-23). A production module SHALL NOT use them. A fixture module SHALL use them and SHALL have `test_only: true` in its manifest. The release publisher and the graph loader reject any module that has `test_only: true` or an IRI in `{base}test/` (checks V-39 and GL-17).

**REQ-NS-6.** The IRI of a provider binding module and of its output variants SHALL use the binding IRI space of Table 5-1 (D-25). The sub-domain scope is stated by `tlv:boundToSubdomain`, not by the IRI. The storage folder does not change the IRI.

### 5.3 Module manifest

Each module has a manifest file (`manifest.yaml`) next to its Turtle file. Appendix E gives the templates. The manifest also holds a short requirements record for the module: `purpose`, `scope`, `intended_users`, and the identifiers of its competency questions (`competency_questions`). The LOT methodology starts each iteration with such a record. The manifest states the module type, partition, IRI, version, owner, steward, maturity, imports, partitioning taxonomy nodes, and, for sub-domains, the parents and depth.

## 6. Dependency rules

```mermaid
flowchart BT
  EXTM["External extraction modules"]
  CORE["core"]
  RTV["rtv"]
  CRV["crv"]
  TLV["tlv"]
  ENT["ent"]
  ALN["Alignment modules"]
  ES1["Canonical Entity Schema A"]
  RS1["Canonical Rule Schema A"]
  ES2["Canonical Entity Schema B"]
  SES["Sub-domain Entity Schema"]
  SRS["Sub-domain Rule Schema"]
  PBM["Provider binding module"]
  CAT["Rule catalog"]

  CORE --> EXTM
  RTV --> CORE
  CRV --> CORE
  TLV --> CORE
  ALN --> EXTM
  ALN --> ES1
  ES1 --> CORE
  ES1 --> RTV
  ES2 --> CORE
  ES2 --> RTV
  ES2 -->|published terms only| ES1
  RS1 --> ES1
  RS1 --> CRV
  SES --> ES1
  SES -->|secondary parent| ES2
  SRS --> SES
  SRS --> RS1
  PBM --> SES
  PBM --> TLV
  CAT --> RS1
  CAT --> SRS
```

The arrow means "imports or references". `ent` is used by every module and is not drawn.

**Table 6-1. Dependency rules**

| Rule | Statement |
|---|---|
| DEP-1 | Imports point downward: sub-domain to canonical to standards to external. |
| DEP-2 | The import graph has no cycles. |
| DEP-3 | A module uses a term of another domain only if that term is `published`. |
| DEP-4 | The core imports only extracted, versioned subsets of external standards. |
| DEP-5 | Alignment axioms to external standards are only in alignment modules. |
| DEP-6 | Entity Schema modules do not import Rule Schema modules, the CRV, or the TLV. |
| DEP-7 | Rule Schema modules import their own Entity Schema and the CRV. |
| DEP-8 | A sub-domain obeys the extension contract and the depth rules (Section 16). |
| DEP-9 | Rule catalogs reference rule types and hint types. TBox modules do not import rule catalogs. |
| DEP-10 | Taxonomy schemes are referenced by classification annotations. TBox modules do not import taxonomy schemes as class hierarchies. |
| DEP-11 | Tool descriptors, payload mappings, provider profiles, and system-of-record claims reference sub-domain terms, and canonical terms only through a sub-domain that imports them. Canonical modules reference no tools, APIs, or source systems. |
| DEP-12 | Only provider binding modules and their output variant modules import the TLV. Only rule catalogs and Rule Schemas use CRV terms. |
| DEP-13 | Intent navigation profiles may reference the taxonomy navigation vocabulary, SKOS concepts, published ontology terms, product-domain views, and approved sub-domain scopes. Canonical and sub-domain Entity Schemas SHALL NOT import or depend on intent profiles. |
| DEP-14 | Output variant modules import their provider binding module and the TLV. They reference sub-domain terms, SHACL terms, and context concept IRIs. Entity Schemas, Rule Schemas, and rule catalogs SHALL NOT import or depend on output variants or context schemes. |
| DEP-15 | No module imports a characteristics part. The closure builder adds the characteristics parts to the full closure (REQ-PROF-5). |

---

# Part C – Standards layer

## 7. Enterprise core

### 7.1 Purpose

The enterprise core holds the concepts that every domain uses with one enterprise definition. It has an Entity Schema partition only. The core adopts a small set of FIBO and OMG Commons patterns (Section 8).

### 7.2 Core areas

**Table 7-1. Core areas.** The definitions are placeholder `{{PH-08}}`. The standards governance team writes them.

| Core area | Classes | Adopted external pattern |
|---|---|---|
| Party and role | `core:Party`, `core:Person`, `core:Organization`, `core:Household`, `core:PartyInRole` | FIBO people and organizations; OMG Commons roles |
| Agreement and account | `core:Agreement`, `core:Account`, `core:AccountHolder` | FIBO agreements; FIBO clients and accounts |
| Product and instrument | `core:Product`, `core:Instrument`, `core:Asset`, `core:Position` | FIBO financial instruments (to be confirmed by `{{PH-03}}`) |
| Quantity and money | `core:MonetaryAmount`, `core:Quantity`, `core:Rate`, `core:Currency` | FIBO currency amount |
| Time | `core:Period`, `core:AsOfTime` | W3C OWL-Time (optional) |
| Identification | `core:Identifier`, `core:IdentificationScheme` | OMG Commons identifiers |
| Events and states | `core:Event`, `core:State`, `core:Process` | none |
| Intent and objective | `core:Objective` | none |
| Place and document | `core:Location`, `core:Document` | none |

**REQ-CORE-1.** Every class in a domain Entity Schema SHALL be a subclass, directly or indirectly, of a core class.

**REQ-CORE-2.** The core SHALL NOT contain rule types. Enterprise-wide rule kinds are in the CRV.

**REQ-CORE-3.** A household is a group of parties for planning and servicing. It is not a party in a role, an investor, or an account holder. (This statement comes from the worked example. The standards governance team confirms it as part of `{{PH-08}}`.)

## 8. FIBO and OMG Commons relationships

### 8.1 Three modes of use

The enterprise uses FIBO as the reference ontology for financial services. It uses OMG Commons for domain-independent concepts, as FIBO does. The enterprise uses these standards in three modes.

```mermaid
flowchart LR
  subgraph EXTERNAL["External standards - pinned versions"]
    FIBO["FIBO Production release<br/>Release-maturity ontologies only"]
    CMNS["OMG Commons Ontology Library"]
  end
  subgraph STDL["Standards layer"]
    EXT["Extraction modules<br/>only the terms in use"]
    CORE["Enterprise core"]
    ALN["Alignment modules<br/>SSSOM sets and OWL axioms"]
  end
  subgraph DOML["Domain layer"]
    CAN["Canonical Entity Schemas"]
    SUBD["Sub-domain Entity Schemas"]
  end
  FIBO -->|"1 EXTRACT"| EXT
  CMNS -->|"1 EXTRACT"| EXT
  EXT -->|"2 ADOPT: core class is a<br/>subclass of the FIBO class"| CORE
  CORE --> CAN
  CAN --> SUBD
  CAN -.->|"3 ALIGN: domain term<br/>mapped to a FIBO term"| ALN
  ALN -.-> EXT
```

**Table 8-1. Modes**

| Mode | What it does | Where the axioms are | Who owns it |
|---|---|---|---|
| EXTRACT | Copies the needed FIBO and Commons terms, with their definitions and the axioms between them, into a versioned extraction module. | Extraction module | Standards governance team |
| ADOPT | Makes an enterprise core class or property a specialization of a FIBO or Commons term. The core is then committed to the meaning of that term. | Enterprise core | Standards governance team |
| ALIGN | States the relationship between a domain term and a FIBO term (exact, close, broader, narrower, related) without a logical commitment in the domain module. | Alignment module | Standards governance team, with the domain steward |

**REQ-FIBO-1.** The enterprise SHALL use only FIBO ontologies with Release maturity, from a pinned FIBO Production release `{{PH-02}}`.

**REQ-FIBO-2.** The enterprise SHALL NOT import all of FIBO. Extraction modules hold only the terms that the core or an alignment uses.

**REQ-FIBO-3.** Domain and sub-domain modules SHALL use core and RTV IRIs. FIBO and Commons IRIs appear only in extraction modules, in the core (for ADOPT axioms), and in alignment modules. This insulates domains from changes in FIBO.

**REQ-FIBO-4.** Every adopted or aligned FIBO or Commons IRI SHALL be verified against the pinned release before use `{{PH-03}}`. The IRIs in this document are illustrative and come from the worked example.

**REQ-FIBO-5.** An ADOPT axiom SHALL NOT make a core class unsatisfiable or change the meaning of the FIBO term. The reasoner check runs on the core with its extraction modules.

### 8.2 Adopted patterns

**Table 8-2. Adopted FIBO and Commons patterns.** Verify each IRI with `{{PH-03}}`.

| Pattern | Enterprise term | FIBO or Commons term (illustrative) | Mode |
|---|---|---|---|
| Person | `core:Person` | `fibo-fnd-aap-ppl:Person` | ADOPT |
| Person name | `core:hasPersonName` | `fibo-fnd-aap-ppl:hasPersonName` | ADOPT |
| Organization | `core:Organization` | `fibo-fnd-org-fm:FormalOrganization` | ADOPT |
| Role | `core:PartyInRole` | `cmns-rlcmp:Role` | ADOPT |
| Role player | `rt:isPlayedBy` | `cmns-rlcmp:isPlayedBy` | ALIGN (equivalent property) |
| Agreement | `core:Agreement` | `fibo-fnd-agr-agr:Agreement` | ADOPT |
| Account | `core:Account` | `fibo-fbc-pas-caa:Account` | ADOPT |
| Account holder | `core:AccountHolder` | `fibo-fbc-pas-caa:AccountHolder` | ADOPT |
| Monetary amount | `core:MonetaryAmount` | `fibo-fnd-acc-cur:MonetaryAmount` | ADOPT |
| Identifier | `core:Identifier` | `cmns-id:Identifier` | ADOPT |
| Investment account | `acct:InvestmentAccount` | `fibo-fbc-pas-caa:InvestmentAccount` | ALIGN |
| Customer account holder | `acct:CustomerAccountHolder` | `fibo-fbc-pas-caa:CustomerAccountHolder` | ALIGN |
| Primary and secondary holder | `acct:hasPrimaryAccountHolder`, `acct:hasSecondaryAccountHolder` | `fibo-fbc-pas-caa:hasPrimaryAccountHolder`, `fibo-fbc-pas-caa:hasSecondaryAccountHolder` | ALIGN |

### 8.3 The party-in-role pattern

The party-in-role pattern is the most important adopted pattern. A person or organization is a party. A client, account holder, household member, plan participant, beneficiary, or advisor is a role that a party plays in a context. Do not make a subclass of `core:Person` for a role.

```mermaid
classDiagram
  class cmns_rlcmp_Role["cmns-rlcmp:Role"]
  class fibo_Person["fibo-fnd-aap-ppl:Person"]
  class core_PartyInRole["core:PartyInRole"]
  class core_Person["core:Person"]
  class core_Household["core:Household"]
  class core_Account["core:Account"]
  class core_AccountHolder["core:AccountHolder"]
  class hh_HouseholdRole["hh:HouseholdRole"]
  class acct_CustomerAccountHolder["acct:CustomerAccountHolder"]

  cmns_rlcmp_Role <|-- core_PartyInRole : ADOPT
  fibo_Person <|-- core_Person : ADOPT
  core_PartyInRole <|-- core_AccountHolder
  core_PartyInRole <|-- hh_HouseholdRole
  core_AccountHolder <|-- acct_CustomerAccountHolder
  core_PartyInRole --> core_Person : rt isPlayedBy
  hh_HouseholdRole --> core_Household : hh roleAppliesWithinHousehold
  acct_CustomerAccountHolder --> core_Account : acct appliesToAccount
```

Rules of the pattern:

1. A role individual is played by exactly one party (`rt:isPlayedBy`).
2. A role individual has a context: the household, account, plan, or agreement in which it applies.
3. Authority does not follow from a role unless a rule states it. For example, a wealth-planning lead does not have trading authority because of that role.
4. To find the person who plays a role, an agent follows `rt:isPlayedBy`. The worked example has an expansion hint for this (Section 18.7).

### 8.4 Known modeling differences with FIBO

Record each difference between an enterprise term and FIBO in the alignment module, with a scope note. The worked example has one:

| Topic | FIBO | Enterprise choice | Reason |
|---|---|---|---|
| Date of birth | `fibo-fnd-aap-ppl:hasDateOfBirth` refers to a date-of-birth individual | `core:dateOfBirth` is a literal of type `xsd:date` | Formulas need a literal operand. The alignment module records the difference. |

### 8.5 External standards intake

The standards governance team runs an intake for each new FIBO Production release and Commons release. The Governance and Tooling Specification defines the intake workflow. The intake updates the extraction modules and alignment modules. It does not change domain modules directly (REQ-FIBO-3).

## 9. Relationship-Type Vocabulary (RTV)

### 9.1 Purpose

The RTV is a small hierarchy of top-level object properties. It gives every relationship a consistent type. Agents and query tools can then reason about relationship kinds across domains, for example "follow all part-of relationships" or "follow all role-player relationships".

**REQ-RTV-1.** Every object property in an Entity Schema SHALL be `rdfs:subPropertyOf` exactly one RTV type, directly or through a canonical property.

**REQ-RTV-2.** A domain SHALL NOT declare a top-level relationship type. It requests a new RTV type from the standards governance team.

### 9.2 Starter set

```mermaid
flowchart TB
  R["rt:relatesTo"]
  R --> HP["rt:hasPart / rt:isPartOf"]
  R --> PR["rt:playsRole / rt:isPlayedBy"]
  R --> PT["rt:isPartyTo / rt:hasParty"]
  R --> HO["rt:holds"]
  R --> RF["rt:refersTo"]
  R --> GB["rt:governedBy"]
  R --> DF["rt:derivedFrom"]
  R --> CA["rt:classifiedAs"]
  R --> ID["rt:identifiedBy"]
  R --> HS["rt:hasState"]
  R --> TR["rt:triggers / rt:triggeredBy"]
  R --> PC["rt:precedes"]
  R --> LI["rt:locatedIn"]
  R --> HM["rt:hasMeasure"]
  R --> AW["rt:appliesWithin / rt:isContextFor"]
  R --> RW["rt:hasRelationshipWith"]
  R --> SP["rt:supports"]
```

**Table 9-1. RTV starter set**

| RTV type | Meaning | Characteristics | Example from the worked example |
|---|---|---|---|
| `rt:hasPart` / `rt:isPartOf` | Composition | Transitive; inverse pair | `hld:hasHolding` / `hld:heldIn` (a holding is part of an account) |
| `rt:playsRole` / `rt:isPlayedBy` | A party plays a role | Inverse pair; `rt:isPlayedBy` is functional | role player of a household role |
| `rt:appliesWithin` / `rt:isContextFor` | A role or rule applies within a context | Inverse pair | `hh:roleAppliesWithinHousehold`, `acct:appliesToAccount`; inverse `hh:hasHouseholdRole` |
| `rt:hasRelationshipWith` | A party has a personal or business relationship with another party | Symmetric | `hh:spouseOf` |
| `rt:isPartyTo` / `rt:hasParty` | A party in a role participates in an agreement or event | Inverse pair | `acct:hasPrimaryAccountHolder` (specializes `rt:hasParty`) |
| `rt:holds` | Ownership or custody of an asset | none | `{{domain}}`: an account holds an instrument |
| `rt:refersTo` | Reference without ownership | none | `fpl:includesAccount` |
| `rt:governedBy` | Subject to an agreement, policy, plan, or rule | none | `fpl:hasWealthPlan` |
| `rt:derivedFrom` | Calculated or inferred from | Transitive | rule outputs |
| `rt:classifiedAs` | Classified under a SKOS concept | Range is `skos:Concept` | `acct:hasTaxTreatment` |
| `rt:identifiedBy` | Has an identifier | none | account identifiers |
| `rt:hasState` | Current or historical state | none | account status |
| `rt:triggers` / `rt:triggeredBy` | Event causes event or state change | Inverse pair | settlement |
| `rt:precedes` | Order in time or sequence | Transitive | vesting before distribution |
| `rt:locatedIn` | Location | Transitive | residence |
| `rt:hasMeasure` | Has a quantity or monetary amount | Range is a core quantity | market value |
| `rt:supports` | One thing serves the purpose of another | none | `fpl:fundsGoal` |

`rt:appliesWithin`, `rt:isContextFor`, `rt:hasRelationshipWith`, and `rt:supports` are new in this version. They come from the worked example. The standards governance team confirms them (Q-O3).

Appendix B gives the RTV in Turtle.

### 9.3 OWL 2 profile split

The fast reasoning profile uses an OWL 2 EL reasoner (Test Design Specification Section 11). Such a reasoner is complete only for OWL 2 EL. Some property characteristics are not in OWL 2 EL: inverse properties, and symmetric, asymmetric, functional, inverse functional, and irreflexive object properties. The runtime needs them, and they are in OWL 2 RL. To keep most modules in OWL 2 EL, a module puts these characteristics in a separate part (D-30).

```mermaid
flowchart LR
  subgraph MOD["One module, one version"]
    MAIN["Main part<br/>{prefix}.ttl<br/>OWL 2 EL"]
    CHR["Characteristics part<br/>{prefix}-characteristics.ttl<br/>OWL 2 RL characteristics only"]
  end
  MAIN --> ELC["EL closure<br/>main parts only"]
  MAIN --> FC["Full closure<br/>main and characteristics parts"]
  CHR --> FC
  ELC --> FAST["Fast profile:<br/>module-level tests and V-13"]
  FC --> FULL["Full and RL profiles, V-14,<br/>integration V-13, graph build, runtime"]
```

**REQ-PROF-1.** The main part of the core, the RTV, and every Entity Schema SHOULD be in OWL 2 EL. The profile test leaves out data property ranges and literal datatypes, because the fast reasoner does not use them. SHACL shapes and V-40 check datatypes. Check V-41 reports a main part outside OWL 2 EL as an advisory finding.

**REQ-PROF-2.** A module SHALL put the property characteristics that are not in OWL 2 EL in its characteristics part: `owl:inverseOf`, and `owl:SymmetricProperty`, `owl:AsymmetricProperty`, `owl:FunctionalProperty` (on object properties), `owl:InverseFunctionalProperty`, and `owl:IrreflexiveProperty`. A functional data property is in OWL 2 EL and stays in the main part.

**REQ-PROF-3.** The characteristics part SHALL be one file, `{prefix}-characteristics.ttl`, with the ontology IRI `{module IRI}characteristics/` and the same version as its module. It SHALL contain only the axioms of REQ-PROF-2 about the properties of its own module, and its ontology header. It SHALL be in OWL 2 RL. It has no `owl:imports`. The manifest of the module names it (`characteristics_part`). Check V-41 rejects any other axiom.

**REQ-PROF-4.** Other axioms outside OWL 2 EL, for example a union in a domain, a universal restriction, or a cardinality restriction, SHOULD NOT be in an Entity Schema. Use a constraint rule (SHACL) for such a check. When the owner needs one, the main part is outside OWL 2 EL, and the fast profile applies by the kind of claim (Test Design Specification Section 11).

**REQ-PROF-5.** The closure builder SHALL build two closures from the import closure of a module:

- the **EL closure**: the main parts only. The fast profile and module-level V-13 use it;
- the **full closure**: the main parts and the characteristics parts of all modules in the import closure. The full and RL profiles, V-14, the integration-level V-13, the graph build, and the runtime use it.

**Effect.** The fast profile is complete for the EL closure. It does not see the characteristics. A test result that needs a characteristic, for example a triple that an inverse property gives, comes from the full profile (Test Design Specification Section 11, rule 3). An inconsistency that a characteristic causes is found by V-13 at integration level, on the full closure.

## 10. Common Rule Vocabulary (CRV)

### 10.1 Purpose

The CRV is the meta-model for knowledge rules. A knowledge rule is a governed statement that is stored as data in the knowledge graph and retrieved with the facts it governs. The runtime holds no domain rules. It retrieves rule individuals from the graph and applies them in the same way for all domains.

The CRV has two branches (D-11):

- **Business rules** state what the business requires, derives, decides, or permits. They have an authority, effective dates, test cases, and executables.
- **Reasoning hints** tell an agent how to retrieve, expand, or present facts, and which facts the graph does not record. They have no business authority. They have owners and retrieval tests.

### 10.2 Class structure

```mermaid
classDiagram
  class KnowledgeRule {
    <<abstract>>
    +ruleText
    +owner
    +maturity
  }
  class RetrievalRoute {
    <<route properties>>
    +governsProperty
    +retrievalCue
    +cueFromProperty
    +appliesAlways
  }
  class BusinessRule {
    <<abstract>>
    +authority
    +effectiveFrom
    +effectiveTo
    +jurisdiction
    +precedence
  }
  class ReasoningHint {
    <<abstract>>
    +answerTemplate
    +presentationOrder
  }
  class ConstraintRule
  class DerivationRule
  class DecisionRule
  class StateTransitionRule
  class PolicyRule
  class AnswerGuideline
  class ContextGap
  class ExpansionHint
  class FactSummary
  class ContextSeedHint
  class InferenceHint

  KnowledgeRule <|-- BusinessRule
  KnowledgeRule <|-- ReasoningHint
  KnowledgeRule ..> RetrievalRoute : retrieved by
  BusinessRule <|-- ConstraintRule
  BusinessRule <|-- DerivationRule
  BusinessRule <|-- DecisionRule
  BusinessRule <|-- StateTransitionRule
  BusinessRule <|-- PolicyRule
  ReasoningHint <|-- AnswerGuideline
  ReasoningHint <|-- ContextGap
  ReasoningHint <|-- ExpansionHint
  ReasoningHint <|-- FactSummary
  ReasoningHint <|-- ContextSeedHint
  ReasoningHint <|-- InferenceHint
```

### 10.3 Business rule kinds

**Table 10-1. Business rule kinds (version 1, D-07)**

| Kind | Meaning | Financial services examples | Default executable | Default binding |
|---|---|---|---|---|
| `crv:ConstraintRule` | Data SHALL satisfy a condition. A violation has a severity. | A position has exactly one instrument. A trade date is on or before the settlement date. | SHACL shape | Generated |
| `crv:DerivationRule` | A value is calculated from other values. | Market value, Roth earnings, tax on a taxable sale, goal shortfall | Formula contract (expression in the enterprise expression language) | Generated; linked for complex algorithms with test vectors |
| `crv:DecisionRule` | Inputs are classified or decided: classification, threshold, eligibility. | Holding period is long-term or short-term; concentration limit exceeded; early-distribution additional tax applies | DMN decision table | Generated for one table; linked for multi-table models |
| `crv:StateTransitionRule` | Which lifecycle transitions are allowed, with trigger and guard. | Account: pending to open to restricted to closed | Transition table | Generated |
| `crv:PolicyRule` | Who may do what with what, for which purpose (access and usage policy). | Advisors may read accounts only in their book of business. | Policy decision point code, ODRL | Linked; the security team co-owns |

**Policy rules and the entitlement boundary.** A `crv:PolicyRule` instance describes a policy and links to the policy decision point that enforces it. The agent runtime does not evaluate a policy rule to grant or deny access (REQ-CTX-11, Section 11.9).

**Name collision.** In the CRV, `crv:PolicyRule` means an access or usage policy. The worked example used "policy rule" for a business or tax policy statement. In the enterprise structure, a business or tax policy statement is a business rule of the kind that matches its logic: derivation, decision, or constraint. Its plain-language statement is `crv:ruleText`. Its source (for example a tax regulation) is `crv:authority`. Section 18.6 shows the mapping.

### 10.4 Reasoning hint kinds

**Table 10-2. Reasoning hint kinds (proposed, D-11)**

| Kind | Meaning | Key properties | Passed to the language model |
|---|---|---|---|
| `crv:AnswerGuideline` | How to compare or present retrieved facts | `crv:ruleText`, retrieval route, `crv:relatedRule` | Yes |
| `crv:ContextGap` | A fact that the knowledge graph deliberately does not record. The answer says that the fact is not in the retrieved context. | `crv:ruleText`, `crv:answerTemplate` | Yes |
| `crv:ExpansionHint` | A frontier property that the agent follows for a kind of question | `crv:expandsProperty` | No. The retrieval step applies it. |
| `crv:FactSummary` | How to summarize retrieved facts in a deterministic answer | `crv:summarizesProperty`, `crv:displayNameProperty`, `crv:answerTemplate` | No. The answer composer applies it. |
| `crv:ContextSeedHint` | Individuals of a class are grounding seeds for every question | `crv:seedsClass` | No. The retrieval step applies it. |
| `crv:InferenceHint` | Show an inference as an explanation step, for example a subproperty inference | `crv:inferredProperty`, `crv:inferenceSubjectClass` | No. The explanation step applies it. |

**REQ-CRV-1.** Every rule type and hint type in a Rule Schema SHALL be `rdfs:subClassOf` exactly one CRV kind.

**REQ-CRV-2.** Properties that the CRV applies to rule type *classes* (for example `crv:appliesTo` and `crv:outputScheme`) SHALL be annotation properties. Properties applied to rule *instances* are object or data properties. This keeps the Rule Schema in the OWL 2 RL runtime profile.

**REQ-CRV-3.** Business policy SHALL NOT be encoded as OWL axioms. The CRV describes rules as data. Engines execute them.

**REQ-CRV-4.** A new rule kind or hint kind needs council approval.

**REQ-CRV-5.** A reasoning hint SHALL NOT contradict a business rule or a definition. When a hint needs a calculation, it refers to the business rule with `crv:relatedRule`. It does not state the calculation itself.

**REQ-CRV-6.** A reasoning hint SHALL NOT state a fact about an individual. Facts come only from tools (principle O8).

### 10.5 Inputs, operands, and formulas

Derivation rules and decision rules read inputs. The CRV binds each input to where its value comes from. This is the **operand scope** (D-12).

```mermaid
classDiagram
  class DerivationRule
  class Formula {
    +applicabilityCondition
    +expressionLanguage
  }
  class InputBinding {
    +inputName
    +boundTo
    +bindingScope
    +linkedVia
    +fromSlot
    +fromParameter
    +isOptional
    +defaultValue
  }
  class FormulaOutput {
    +outputName
    +expression
    +precision
    +boundTo
  }
  class OperandScope {
    <<enumeration>>
    SubjectScope
    LinkedScope
    NeighborhoodScope
    QuestionSlotScope
    ParameterScope
    RuleOutputScope
  }
  class QuestionSlot {
    +slotValueKind
    +slotCue
  }
  class QuestionValueKind {
    <<enumeration>>
    MoneyValue
    YearValue
    DateValue
    PercentValue
    NumberValue
  }
  class Parameter {
    +parameterName
    +value
    +datatype
    +unit
  }
  DerivationRule --> Formula : hasFormula
  DerivationRule "1" --> "*" InputBinding : hasInputBinding
  Formula --> "1..*" FormulaOutput : hasOutputs ordered list
  InputBinding --> OperandScope : bindingScope
  InputBinding --> QuestionSlot : fromSlot
  InputBinding --> Parameter : fromParameter
  QuestionSlot --> QuestionValueKind : slotValueKind
```

**Table 10-3. Operand scopes**

| Scope | Where the value comes from | Required properties |
|---|---|---|
| `crv:SubjectScope` | A literal on the formula subject. The subjects are the retrieved nodes that carry every required subject operand. | `crv:boundTo` |
| `crv:LinkedScope` | A literal on a retrieved node that links to the subject. The value node is the subject of the `crv:linkedVia` property, and the formula subject is its object. | `crv:boundTo`, `crv:linkedVia` |
| `crv:NeighborhoodScope` | The literal of the property anywhere in the retrieved neighborhood, for example a household rate or the as-of date. Exactly one value SHALL exist. | `crv:boundTo` |
| `crv:QuestionSlotScope` | A number in the question that fills a question slot | `crv:fromSlot` |
| `crv:ParameterScope` | A governed parameter value of the rule, for example a holding-period threshold | `crv:fromParameter` |
| `crv:RuleOutputScope` | The output of another rule instance for the same subject, for example the days held, read by a holding-term decision | `crv:boundTo` (the rule instance), `crv:inputName` equal to the output name |

**Aggregation.** A `crv:LinkedScope` or `crv:NeighborhoodScope` input can have more than one value, for example the balances of all accounts that fund one goal. Such an input SHALL name an aggregation function with `crv:aggregation` (D-28). The function turns the values into one value:

| Aggregation | Result | Result when there is no value |
|---|---|---|
| `crv:Sum` | The sum of the values | `0` in the unit of the property |
| `crv:Count` | The number of values | `0` |
| `crv:Min` | The smallest value | No value. REQ-FRM-1 applies. |
| `crv:Max` | The largest value | No value. REQ-FRM-1 applies. |

Values in different units are not added. When the values of a `crv:Sum`, `crv:Min`, or `crv:Max` input have more than one `ent:unit` value, the formula does not run, and the runtime records the ambiguity.

**REQ-FRM-1.** A formula SHALL run only when every required input has a value from its scope. When a required input has no value, the formula does not run, and the answer states which fact is missing.

**REQ-FRM-2.** Regulatory and policy constants SHALL be `crv:Parameter` individuals with an authority. They SHALL NOT be literals inside an expression.

**REQ-FRM-3.** Expressions SHALL use the enterprise expression language: a FEEL subset plus the enterprise function library `{{PH-09}}`. Each library function has a definition and test vectors.

**Linked code.** The FEEL subset is the default formula language. A complex derivation MAY link to code instead of a FEEL expression. The linked code SHALL have test vectors, and check V-10 runs them (Q5).

**REQ-FRM-4.** Outputs are an ordered RDF list. A later output MAY use an earlier output. An output SHALL NOT use a later output.

**REQ-FRM-5.** `crv:applicabilityCondition` states when the formula applies. When the condition is false, the formula produces no outputs.

**REQ-FRM-6.** A `crv:NeighborhoodScope` input without `crv:aggregation` that has more than one value in the working ABox is an error. The formula does not run, and the runtime records the ambiguity.

**REQ-FRM-7.** A `crv:LinkedScope` input without `crv:aggregation` SHALL have at most one value for each formula subject. More than one value is an error, as in REQ-FRM-6. An input of any other scope SHALL NOT have `crv:aggregation`.

**REQ-FRM-8.** Rules that read the outputs of other rules (`crv:RuleOutputScope`) SHALL run in the order of these dependencies. The dependencies SHALL NOT form a cycle. Check V-29 rejects a cycle (D-29).

**Question slots and value kinds.** A question slot is a value that a formula reads from the question, for example "the amount of cash to raise". The standards layer defines the value kinds (money, year, date, percent, number). A domain defines its slots with cue words. The runtime query parser decides the kind of each number from its form and the words next to it, and fills the slots. Slot cues are language-tagged.

### 10.6 Retrieval routes

A knowledge rule is retrieved for a question by one or more retrieval routes.

**Table 10-4. Retrieval routes**

| Route property | The rule is retrieved when | Example |
|---|---|---|
| `crv:governsProperty` | The working ABox has a triple with this predicate | A rule about Roth basis is retrieved when `acct:rothContributionBasis` is in the neighborhood. |
| `crv:retrievalCue` | The question contains this phrase as whole words | "early withdrawal" |
| `crv:cueFromProperty` | The question names a value of this property | A person's name, through `core:hasPersonName` |
| `crv:appliesAlways` | Always (value `true`) | The scope-of-answers guideline |

**REQ-RTE-1.** Every knowledge rule SHALL have at least one retrieval route.

**REQ-RTE-2.** A `crv:governsProperty` or `crv:cueFromProperty` value SHALL be a published property in the release.

**REQ-RTE-3.** Every `crv:retrievalCue` SHALL have a language tag. Retrieval cues SHOULD also be in the lexicon as alternative labels or disambiguation entries, so that grounding and rule retrieval use the same words.

**REQ-RTE-4.** `crv:appliesAlways true` SHALL be used only for answer guidelines with enterprise or domain scope. The domain owner approves it.

**Finding rule instances.** No reasoner runs on the `rules` graph (Governance and Tooling Specification, Appendix F.7). Rule retrieval and the CRV meta-shapes find rule instances through the class path `rdf:type/rdfs:subClassOf*` from the instance to its CRV kind. The path crosses the `rules` graph (rule types) and the `tbox` graph (CRV). SHACL `sh:targetClass` follows the same path in the data graph, so the meta-shapes need no reasoner either.

### 10.7 Business rule metadata

Business rules keep the metadata of the v2.2 meta-model:

| Concept | Rule |
|---|---|
| `crv:InputBinding`, `crv:OutputBinding` | Inputs and outputs use only published terms. |
| `crv:Parameter` | A governed value that the business can change without a change to the rule logic. It has a datatype and a unit or currency. |
| `crv:Authority` | The source of the rule: regulation, internal policy, contract, or product terms, with a citation. |
| `crv:effectiveFrom`, `crv:effectiveTo` | The runtime evaluates the rule version in effect at the question's as-of time. |
| `crv:jurisdiction` | Where the rule applies: a concept of the jurisdiction context scheme `ctx-jurisdiction` (D-27). A rule with no value applies in all jurisdictions. A rule for a broader jurisdiction concept also applies to its narrower concepts. |
| `crv:precedence`, `crv:overrides` | Resolve overlaps between rules. `crv:overrides` needs a recorded decision. |
| `crv:ExecutableArtifact` | The executable, with engine, binding mode (GENERATED or LINKED), location, and content hash. |
| `crv:TestCase` | Inputs and expected outputs. Every business rule instance has test cases. The minimum number is parameter P-10. |
| `crv:ruleText` | The rule in plain language. Agents use it to explain an answer. Engines do not execute it. |

### 10.8 Presentation properties

| Property | Applies to | Rule |
|---|---|---|
| `crv:answerTemplate` | Derivation rules, context gaps, fact summaries | A sentence with placeholders for input and output names, or `{subject}`, `{predicate}`, `{object}`, `{values}` for a fact summary. The runtime fills it from evidence. Each filled value keeps its evidence reference. The ontology owns the template text. The runtime fills it with evidence references (Q-O9). |
| `crv:presentationOrder` | Derivation rules, reasoning hints | Order of the sentence in a deterministic answer |

Appendix A gives the CRV in Turtle.

## 11. Tool Vocabulary (TLV)

### 11.1 Purpose

The Tool Vocabulary is the common definition of data source tools (D-10). A data source tool is an MCP tool or an API operation that returns instance data for ontology classes. A tool descriptor states, in the ontology itself:

- which classes the tool returns instances of, and which properties it returns;
- which inputs the tool needs, and where the agent gets each input;
- how to call the tool (MCP or HTTP);
- how to align the payload to the schema;
- which sub-domain the tool binds to;
- which response shape applies for each request context (Section 11.8).

With this information, an agent goes from a grounded class to the tool that returns its instances. It calls the tool and adds the facts to its working ABox. The agent does not need tool knowledge in code or in prompts.

The TLV generalizes the `DataSourceTool` pattern of the worked example (`toolName`, `endpointPath`, `selectionOrder`, `providesInstancesOf`, and its inverse `providedByTool`).

### 11.2 Class structure

```mermaid
classDiagram
  class DataSourceTool {
    +toolName
    +toolVersion
    +selectionOrder
    +supportsAsOf
    +authorizationScope
    +owner
    +maturity
  }
  class Invocation {
    <<abstract>>
  }
  class McpInvocation {
    +mcpServer
    +mcpToolName
  }
  class HttpInvocation {
    +httpMethod
    +endpointPath
    +apiSpecification
    +operationId
  }
  class ToolInput {
    +inputName
    +inputBoundTo
    +inputSource
    +fromSlot
    +isRequired
  }
  class PayloadMapping {
    +mappingLanguage
    +mappingLocation
    +responseSchema
  }
  class OwlClass["rdfs:Class (punned)"]
  class RdfProperty["rdf:Property (punned)"]
  class SubDomainOntology["Sub-domain ontology"]

  DataSourceTool --> Invocation : hasInvocation
  Invocation <|-- McpInvocation
  Invocation <|-- HttpInvocation
  DataSourceTool "1" --> "*" ToolInput : hasInput
  DataSourceTool --> PayloadMapping : hasPayloadMapping
  DataSourceTool "*" --> "1..*" OwlClass : providesInstancesOf
  OwlClass --> DataSourceTool : providedByTool (inverse)
  DataSourceTool "*" --> "*" RdfProperty : providesProperty
  DataSourceTool --> SubDomainOntology : boundToSubdomain
```

**Punning.** The values of `tlv:providesInstancesOf` are class IRIs. The values of `tlv:providesProperty` are property IRIs. The class or property IRI is also used as an individual. OWL 2 permits this ("punning"). The OWL 2 RL reasoner derives the inverse `tlv:providedByTool` triples, so a graph walk goes from a grounded class to its tools in one step.

### 11.3 Properties

**Table 11-1. TLV properties**

| Property | Domain | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `tlv:toolName` | `tlv:DataSourceTool` | `xsd:string` | 1 | Stable name of the tool. Unique in the release. |
| `tlv:toolVersion` | `tlv:DataSourceTool` | `xsd:string` | 1 | Version of the tool contract. |
| `tlv:hasInvocation` | `tlv:DataSourceTool` | `tlv:Invocation` | 1 | How to call the tool. |
| `tlv:mcpServer` | `tlv:McpInvocation` | `xsd:anyURI` | 1 | Registered MCP server `{{PH-14}}`. |
| `tlv:mcpToolName` | `tlv:McpInvocation` | `xsd:string` | 1 | Tool name on the MCP server. |
| `tlv:httpMethod` | `tlv:HttpInvocation` | `xsd:string` | 1 | `GET` or `POST`. |
| `tlv:endpointPath` | `tlv:HttpInvocation` | `xsd:anyURI` | 1 | Endpoint path or URI template. |
| `tlv:apiSpecification` | `tlv:HttpInvocation` | `xsd:anyURI` | 0..1 | OpenAPI document of the API. |
| `tlv:operationId` | `tlv:HttpInvocation` | `xsd:string` | 0..1 | Operation in the OpenAPI document. |
| `tlv:hasInput` | `tlv:DataSourceTool` | `tlv:ToolInput` | 0..* | An input that the tool needs. |
| `tlv:inputName` | `tlv:ToolInput` | `xsd:string` | 1 | Parameter name in the tool call. |
| `tlv:inputBoundTo` | `tlv:ToolInput` | `rdf:Property` | 0..1 | The schema property whose value the input takes, for example an identifier property. |
| `tlv:inputSource` | `tlv:ToolInput` | `tlv:InputSource` | 1 | Where the agent gets the value (Table 11-2). |
| `tlv:fromSlot` | `tlv:ToolInput` | `crv:QuestionSlot` | 0..1 | For `tlv:QuestionSlotSource`: the slot. |
| `tlv:isRequired` | `tlv:ToolInput` | `xsd:boolean` | 1 | The tool cannot run without this input. |
| `tlv:providesInstancesOf` | `tlv:DataSourceTool` | `rdfs:Class` | 1..* | A schema class whose individuals the tool returns. |
| `tlv:providedByTool` | `rdfs:Class` | `tlv:DataSourceTool` | inverse | From a grounded class, the tool that returns its instances. |
| `tlv:providesProperty` | `tlv:DataSourceTool` | `rdf:Property` | 1..* | A schema property whose values the tool returns. |
| `tlv:hasPayloadMapping` | `tlv:DataSourceTool` | `tlv:PayloadMapping` | 1 | How the payload becomes triples. |
| `tlv:mappingLanguage` | `tlv:PayloadMapping` | `xsd:string` | 1 | `{{PH-15}}`, for example RML. |
| `tlv:mappingLocation` | `tlv:PayloadMapping` | `xsd:anyURI` | 1 | Location of the mapping file in the provider binding module. |
| `tlv:responseSchema` | `tlv:PayloadMapping` | `xsd:anyURI` | 0..1 | JSON Schema of the payload. |
| `tlv:selectionOrder` | `tlv:DataSourceTool` | `xsd:integer` | 0..1 | Tie-breaker for call order when input dependencies do not decide the order. |
| `tlv:supportsAsOf` | `tlv:DataSourceTool` | `xsd:boolean` | 1 | The tool accepts an as-of time and returns facts valid at that time. |
| `tlv:authorizationScope` | `tlv:DataSourceTool` | `xsd:string` | 1..* | Scope that the on-behalf-of token needs `{{PH-11}}`. |
| `tlv:boundToSubdomain` | `tlv:DataSourceTool` | `owl:Ontology` | 1..* | The sub-domain ontology that the tool binds to (D-09). |
| `tlv:schemaDigest` | `tlv:DataSourceTool` | `xsd:string` | 1 | Digest of the approved tool definition (D-21): `sha256:` followed by 64 lowercase hexadecimal digits. For an MCP tool, the digest covers the tool name, description, and input schema, in canonical JSON. For an API operation, it covers the OpenAPI operation object, in canonical JSON. |
| `tlv:claimsProperty` | `tlv:SystemOfRecordClaim` | `rdf:Property` | 1 | The property that the system-of-record claim is about. |
| `tlv:claimScope` | `tlv:SystemOfRecordClaim` | `owl:Ontology` | 1 | The sub-domain scope of the claim (REQ-LOS-3). |
| `tlv:primarySource` | `tlv:SystemOfRecordClaim` | `tlv:DataSourceTool` | 1 | The tool whose value has precedence in the scope. |
| `tlv:secondarySource` | `tlv:SystemOfRecordClaim` | `tlv:DataSourceTool` | 0..* | Another tool that provides the property in the scope. |

Each tool descriptor also has `ent:owner` (the data provider), `ent:maturity`, `skos:prefLabel`, and `skos:definition`.

**System-of-record claims.** A `tlv:SystemOfRecordClaim` states which tool has precedence for one property in one sub-domain scope (REQ-TLV-7). The provider binding module keeps its claims in `sor-claims.ttl`. The primary domain owner approves a claim (Governance and Tooling Specification Section 4).

**Table 11-2. Input sources**

| Input source | The agent gets the value from |
|---|---|
| `tlv:SessionContext` | The authenticated session, for example the client or household identifier of the on-behalf-of identity |
| `tlv:PriorToolOutput` | The working ABox, from a value of `tlv:inputBoundTo` that another tool returned |
| `tlv:QuestionSlotSource` | A question slot (`tlv:fromSlot`) |
| `tlv:AsOfTime` | The as-of time of the question |

**Operational limits.** Timeouts, retries, rate limits, and caching are runtime configuration. They are not in the ontology. The runtime tool registry holds them (runtime design).

### 11.4 Requirements

**REQ-TLV-1.** Every data source tool that an agent may call SHALL have a tool descriptor in a provider binding module.

**REQ-TLV-2.** A tool descriptor SHALL bind to one or more sub-domain ontologies (`tlv:boundToSubdomain`). Every value of `tlv:providesInstancesOf` and `tlv:providesProperty` SHALL be a term of a bound sub-domain, or a canonical term that a bound sub-domain imports (DEP-11).

**REQ-TLV-3.** Every required input SHALL be resolvable: from the session context, from the as-of time, from a question slot, or from a property that another tool in the same sub-domain scope provides. The input dependencies SHALL NOT form a cycle.

**REQ-TLV-4.** The payload mapping SHALL produce only triples whose predicates are in `tlv:providesProperty` (plus `rdf:type` with a class in `tlv:providesInstancesOf`).

**REQ-TLV-5.** The payload mapping SHALL mint instance IRIs by the enterprise instance IRI policy `{{PH-10}}`. Two tools that return the same real-world thing SHALL produce the same IRI, so that their facts join on one node. Sources often do not share a natural key. The policy then needs a shared enterprise identifier. One pattern is an identity resolution tool: a tool that returns the enterprise identifier for a source key. Other tools take the enterprise identifier as a `tlv:PriorToolOutput` input, and their mappings mint IRIs from it. PH-10 decides the pattern.

**REQ-TLV-6.** The payload mapping SHALL attach provenance to every triple: the tool, the tool version, the call identifier, the retrieval time, and the as-of time (PROV-O).

**REQ-TLV-7.** When two tools in one sub-domain scope provide the same property, a system-of-record claim (`tlv:SystemOfRecordClaim`) SHALL state which source has precedence for that scope.

**REQ-TLV-11.** When the primary source and a secondary source give different values for a claimed property, the working ABox SHALL keep the value of the primary source. The runtime records the other value as a finding. A value that only a secondary source gives is kept, with its provenance.

**REQ-TLV-8.** Every tool descriptor SHALL conform to the TLV shape (Appendix C). The pipeline runs the check.

**REQ-TLV-9.** The runtime SHALL NOT place a tool description or parameter description that a server supplies in the model context. Agents use the governed `skos:definition` of the descriptor. Text values in tool payloads are data. The runtime SHALL NOT treat them as instructions. MCP security guidance names tool poisoning through descriptions, schemas, and return values as a main risk.

**REQ-TLV-10.** Before each call, the runtime SHALL compute the digest of the live tool definition (from the MCP `tools/list` result or from the OpenAPI document) and compare it with `tlv:schemaDigest`. When the digests differ, the runtime SHALL NOT call the tool. It SHALL record a finding for the data provider and state a context gap. A data provider changes the digest only through a new version of the provider binding module.

### 11.5 Tool binding model

```mermaid
flowchart LR
  subgraph CANON["Canonical ontologies - provider-neutral"]
    C1["core:Household"]
    C2["acct:InvestmentAccount"]
    C3["fpl:WealthPlan"]
  end
  subgraph SUBD["Sub-domain hwp - Household Wealth Planning"]
    S1["imports and specializes<br/>the canonical terms"]
  end
  subgraph PBM["Provider binding module hwpt"]
    T1["Tool descriptor<br/>CustomerProfile"]
    T2["Tool descriptor<br/>WealthPlanning"]
    T3["Tool descriptor<br/>AccountData"]
    M["Payload mappings"]
    SOR["System-of-record claims"]
  end
  subgraph PROV["Data providers"]
    P1["MCP server or API:<br/>customer profile"]
    P2["MCP server or API:<br/>planning"]
    P3["MCP server or API:<br/>account data"]
  end
  CANON --> SUBD
  SUBD --> PBM
  T1 -->|providesInstancesOf| C1
  T2 -->|providesInstancesOf| C3
  T3 -->|providesInstancesOf| C2
  T1 --> P1
  T2 --> P2
  T3 --> P3
  T1 --- M
  T2 --- M
  T3 --- M
```

### 11.6 How an agent builds the working ABox

The agent builds a working ABox for each question (D-13). It uses only the enterprise release and tool outputs. The procedure below is the contract between the ontology and the runtime. The runtime design implements it in its planning and execution stages.

```mermaid
sequenceDiagram
  autonumber
  participant U as User question
  participant A as Agent runtime
  participant R as Enterprise release<br/>TBox, rules, tool descriptors
  participant T as Data source tools<br/>MCP or API
  participant W as Working ABox
  participant E as Rule engines

  U->>A: Question
  A->>R: Ground terms to classes and properties (lexicon)
  A->>R: Resolve sub-domain scope
  A->>R: Add context seeds and the classes needed by retrieved rule inputs
  A->>R: For each needed class, follow tlv:providedByTool
  R-->>A: Candidate tools in scope
  A->>A: Filter by scope, maturity, and authorization
  A->>R: Select the output variant of each tool by request context
  A->>A: Keep tools whose effective contract covers the class
  A->>A: Order by input dependencies, then tlv:selectionOrder
  loop Each tool in order
    A->>A: Bind inputs from session, slot, as-of time, or prior output
    A->>T: Compare the live tool definition with tlv:schemaDigest
    A->>T: Call through MCP or HTTP
    T-->>A: Payload
    A->>W: Align payload to schema with provenance
  end
  A->>R: Validate the working ABox (constraint rules)
  A->>R: Retrieve knowledge rules by retrieval routes
  opt Expansion hints add frontier properties
    A->>T: Call more tools for the new classes
    T-->>W: More facts
  end
  A->>E: Run derivation and decision rules whose inputs are all present
  E-->>A: Outputs with evidence references
  A->>U: Answer from evidence, with context gaps stated
```

**Procedure**

1. **Ground.** Link the words of the question to classes, properties, and individuals through the lexicon.
2. **Resolve scope.** Decide the sub-domain scope of the question, for example managed or self-directed. A question at canonical scope covers every sub-domain that specializes the grounded terms. How the facts of several sub-domains merge for one shared entity is open (Q26).
3. **Compute the needed classes.** Take the union of:
   1. the grounded classes;
   2. the classes named by `crv:seedsClass` in context seed hints;
   3. the classes that hold the inputs of the rules that the question alone retrieves. The question alone retrieves a rule by a retrieval cue, a named value, `crv:appliesAlways`, or `crv:governsProperty` on a grounded property. Include the rules that these hints name with `crv:relatedRule`.
4. **Select tools and their variants.** For each needed class C (D-26):
   1. Take the candidate tools T where T `tlv:providesInstancesOf` C or a subclass of C.
   2. Keep only tools that are bound to a sub-domain in scope, have Release maturity, and have an authorization scope that the on-behalf-of token has.
   3. For each kept tool that has output variants, select the variant by the request context (Section 11.8). Record the variant IRI and its version.
   4. Compute the **effective contract** of each kept tool: the classes and properties of the response shapes of the selected variant. A tool without variants uses its tool contract.
   5. Keep the tool only when its effective contract covers C. When no kept tool covers C, record a context gap now and do not plan a call for C.
   6. Find each rule of step 3 whose required input property is outside every effective contract. Record a context gap for that rule now. The rule does not run (REQ-FRM-1).
5. **Order the calls.** Build a graph of input dependencies (an input with `tlv:PriorToolOutput` depends on the tools that provide its `tlv:inputBoundTo` property). Call tools in topological order. Use `tlv:selectionOrder` only to order tools that have no dependency between them.
6. **Bind inputs.** Take each input value from its input source. When a required input has no value, do not call the tool. Record the missing input.
7. **Call.** Compare the digest of the live tool definition with `tlv:schemaDigest` (REQ-TLV-10). When they differ, do not call the tool. Otherwise call the tool through its invocation (MCP or HTTP) with the on-behalf-of token. Pass the as-of time when `tlv:supportsAsOf` is true.
8. **Align.** Run the payload mapping. Check each triple against the selected output variant (Section 11.8). Add only the conforming triples to the working ABox, in a named graph for the call, with provenance (REQ-TLV-6). Drop each triple that is outside the variant and record a finding. This check is a second defense. Step 4 already planned only the facts that the variant gives.
9. **Validate.** Run the constraint rule executables (SHACL) and the provider profile on the working ABox. Mark facts that fail. Do not include response shapes in this run (REQ-CTX-14).
10. **Retrieve rules and hints.** Retrieve knowledge rules by their retrieval routes (Section 10.6) over the working ABox and the question.
11. **Expand.** For each retrieved expansion hint, follow `crv:expandsProperty` from the frontier. Also find each rule retrieved in step 10 that needs an input of a class that is not yet in the working ABox. For these classes, repeat steps 4 to 10. The maximum number of expansion rounds is parameter P-16.
12. **Execute.** Order the derivation and decision rules by their rule output dependencies (REQ-FRM-8). Run each rule whose required inputs are all present (REQ-FRM-1), in that order. Record the rule instance IRI, its version, and the artifact hash.
13. **Answer.** Compose the answer only from the working ABox and the rule outputs. Every value has an evidence reference. State each retrieved context gap.
14. **Discard.** Discard the working ABox after the audit record is written. The audit record keeps the evidence that the answer used (runtime design).

**REQ-ABX-1.** The working ABox SHALL contain only triples from tool payloads (with provenance), triples inferred by the OWL 2 RL reasoner from them, and rule outputs (with the rule instance IRI).

**REQ-ABX-2.** The agent SHALL NOT add a fact from model knowledge, from a reasoning hint, or from the question text. The only exception is a question slot value. Its evidence is the question.

**REQ-ABX-3.** When no tool in scope provides a needed class, the agent SHALL state that the fact is not available. It SHALL NOT call a tool of another sub-domain scope.

### 11.7 Tool selection decision table

The tool selection in step 4 is deterministic. The runtime design implements it as a decision table with hit policy COLLECT:

| # | Tool provides needed class or subclass | Bound to sub-domain in scope | Maturity is Release | Token has authorization scope | Effective contract covers needed class | Result |
|---|---|---|---|---|---|---|
| 1 | No | any | any | any | any | Not selected |
| 2 | Yes | No | any | any | any | Not selected |
| 3 | Yes | Yes | No | any | any | Not selected |
| 4 | Yes | Yes | Yes | No | any | Not selected; record "not authorized" |
| 5 | Yes | Yes | Yes | Yes | No | Not selected; record a context gap for the class |
| 6 | Yes | Yes | Yes | Yes | Yes | Selected |

The fifth condition needs the selected output variant of the tool (Section 11.8). The runtime selects the variant before it evaluates the table (D-26). Row 6 selects the tool. Appendix C gives the TLV in Turtle, with the SHACL shape for tool descriptors and output variants.

### 11.8 Context-specific response shapes

One tool can give different data to different requests. For example, a self-directed investor can receive holdings and cost basis. A customer in another segment can receive only the account balance. The ontology is the same for both requests. Only the shape of the response is different.

An **output variant** states the response shape of one tool for one request context. The data provider owns the output variants of its tools (D-16).

**Table 11-3. Terms of context-specific response shapes**

| Term | Meaning |
|---|---|
| Request context | The set of context concepts that describe one request. It has at most one concept from each context scheme: segment, channel, and jurisdiction (Section 14.9). |
| Tool contract | The classes and properties that the tool descriptor lists in `tlv:providesInstancesOf` and `tlv:providesProperty`. It is the largest response that the tool can give. |
| Output variant | An individual of `tlv:OutputVariant`. It names one tool, a set of context concepts, and one response shape. |
| Response shape | A SHACL node shape. It states the classes and properties that the response contains for the variant. |
| Default variant | An output variant that has no `tlv:forContext` value. It is the response shape for a request that no context-specific variant matches. |

A provider profile (Section 16.6) checks the quality of the facts. A response shape states which facts a context receives. They are different checks. Both can apply to one response.

```mermaid
classDiagram
  class DataSourceTool
  class OutputVariant {
    +variantOfTool
    +forContext
    +responseShape
    +owner
    +maturity
  }
  class ContextConcept["skos:Concept in a context scheme"]
  class ResponseShape["sh:NodeShape"]
  DataSourceTool "1" <-- "1..*" OutputVariant : variantOfTool
  OutputVariant --> "0..*" ContextConcept : forContext
  OutputVariant --> "1..*" ResponseShape : responseShape
```

**Table 11-4. Output variant properties (TLV additions)**

| Property | Domain | Range | Cardinality | Meaning |
|---|---|---|---|---|
| `tlv:variantOfTool` | `tlv:OutputVariant` | `tlv:DataSourceTool` | 1 | The tool that the variant describes. |
| `tlv:hasOutputVariant` | `tlv:DataSourceTool` | `tlv:OutputVariant` | inverse | From a tool, its output variants. |
| `tlv:forContext` | `tlv:OutputVariant` | `skos:Concept` | 0..* | A context concept that the request context must match. At most one value for each context scheme. |
| `tlv:responseShape` | `tlv:OutputVariant` | `sh:NodeShape` | 1..* | A response shape of the variant. One shape for each class that the variant covers. |

Each output variant also has `ent:owner` (the data provider), `ent:maturity`, `skos:prefLabel`, and `skos:definition`.

**Response shape rules**

1. A response shape uses SHACL Core only. It does not use SHACL-SPARQL or SHACL rules.
2. A response shape has one `sh:targetClass` for each class that the variant covers. Each target class is a value of `tlv:providesInstancesOf`, or a subclass of one.
3. Each `sh:path` is a value of `tlv:providesProperty`.
4. A response shape SHOULD be closed (`sh:closed true`, with `rdf:type` in `sh:ignoredProperties`). A closed shape finds a property that the variant does not allow.
5. A variant MAY remove properties and classes of the tool contract. It MAY make a property required (`sh:minCount`) or limit its count. It SHALL NOT add a property or class that is outside the tool contract. It SHALL NOT change a datatype or relax a constraint of the canonical term.

A triple is **inside** a variant when two conditions are true. Its subject is an instance of a covered class. Its predicate is a `sh:path` of the shape for that class, or `rdf:type`. All other triples are **outside** the variant.

**Selection of the variant**

The runtime selects the variant while it selects the tools, before it plans the calls (step 4 of Section 11.6, D-26). The rules are deterministic.

1. **Find candidates.** A variant is a candidate when each of its `tlv:forContext` concepts matches the request context. A variant concept *matches* a request concept of the same scheme in two cases. The two concepts are the same. Or the variant concept is a `skos:broader` ancestor (direct or indirect) of the request concept. The default variant is always a candidate.
2. **Rank.** Rank the candidates by the number of `tlv:forContext` concepts (more is more specific). For equal numbers, rank by the total number of `skos:broader` steps between each request concept and the matching variant concept (fewer is more specific). A context concept has at most one `skos:broader` value (REQ-TAX-17), so the number of steps has one value.
3. **Select.** Use the highest-ranked candidate.

A request context that has no value for a dimension does not match a variant that names that dimension. The runtime treats a request concept that is not in a released context scheme as not supplied. The runtime records a finding.

**Table 11-5. Selection example (illustration only)**

The tool has the variants below. The context concepts are illustrations. The scheme owners decide the real concepts (PH-19).

| Variant | `tlv:forContext` | Candidate when the request is segment = self-directed investor, channel = mobile app? | Rank |
|---|---|---|---|
| default | none | Yes | 0 concepts |
| V1 | segment = retail client (broader than self-directed investor) | Yes, 1 step | 1 concept, distance 1 |
| V2 | segment = self-directed investor | Yes, 0 steps | 1 concept, distance 0 |
| V3 | segment = self-directed investor, channel = web | No (channel does not match) | not a candidate |
| V4 | segment = self-directed investor, channel = mobile app | Yes | 2 concepts, distance 0 |

The runtime selects V4. Without V4, the runtime selects V2, because V2 is closer than V1.

Two variants of one tool can be equally specific for one request. For example, a variant for segment A and a variant for channel B tie when the request has A and B. The check V-37 finds such cases at build time. The owner resolves each case by adding a variant for the combination.

```mermaid
flowchart LR
  SES["Session and platform<br/>request context"] --> RES["Variant selection<br/>Section 11.8"]
  TL["Selected tool"] --> RES
  VAR["Output variants of the tool<br/>default and context-specific"] --> RES
  RES --> SH["Selected response shape"]
  PAY["Provider payload<br/>already filtered by entitlement"] --> AL["Payload mapping"]
  AL --> CHK["Check triples against the shape"]
  SH --> CHK
  CHK -->|inside the variant| ABX["Working ABox"]
  CHK -->|outside the variant| DR["Drop the triple<br/>record a finding"]
  CHK -->|required property missing| GAP["Record a context gap"]
```

**Example.** The account tool of Section 18.5 has a default variant and a variant for self-directed investors. The IRIs are in the test namespace of the worked example (D-23). The segment IRIs are illustrations.

```turtle
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix sh:   <http://www.w3.org/ns/shacl#> .
@prefix tlv:  <https://onto.example/std/tlv/> .
@prefix ent:  <https://onto.example/std/ent/> .
@prefix acct: <https://onto.example/test/dom/account/acct/> .
@prefix hld:  <https://onto.example/test/dom/holdings/hld/> .
@prefix hwpt:  <https://onto.example/test/bind/example-provider/household-planning/> .
@prefix hwptv: <https://onto.example/test/bind/example-provider/household-planning/variant/> .
@prefix ctx-segment: <https://onto.example/test/tax/ctx-segment/> .

# Default variant: the response for a request with no matching context.
hwptv:AccountData-default a tlv:OutputVariant ;
  skos:prefLabel "account data tool, default response"@en ;
  tlv:variantOfTool hwpt:AccountData ;
  tlv:responseShape hwptv:AccountData-default-shape ;
  ent:owner <https://onto.example/test/party/example-data-provider> ;
  ent:maturity ent:Provisional .

hwptv:AccountData-default-shape a sh:NodeShape ;
  sh:targetClass acct:InvestmentAccount ;
  sh:closed true ; sh:ignoredProperties ( rdf:type ) ;
  sh:property [ sh:path acct:accountId ; sh:minCount 1 ] ;
  sh:property [ sh:path acct:institutionName ] ;
  sh:property [ sh:path acct:balance ] ;
  sh:property [ sh:path acct:hasTaxTreatment ] .

# Context-specific variant: adds holdings for self-directed investors.
hwptv:AccountData-selfdirected a tlv:OutputVariant ;
  skos:prefLabel "account data tool, self-directed investor response"@en ;
  tlv:variantOfTool hwpt:AccountData ;
  tlv:forContext ctx-segment:SelfDirectedInvestor ;
  tlv:responseShape hwptv:AccountData-selfdirected-account-shape ,
                    hwptv:AccountData-selfdirected-holding-shape ;
  ent:owner <https://onto.example/test/party/example-data-provider> ;
  ent:maturity ent:Provisional .

hwptv:AccountData-selfdirected-account-shape a sh:NodeShape ;
  sh:targetClass acct:InvestmentAccount ;
  sh:closed true ; sh:ignoredProperties ( rdf:type ) ;
  sh:property [ sh:path acct:accountId ; sh:minCount 1 ] ;
  sh:property [ sh:path acct:institutionName ] ;
  sh:property [ sh:path acct:balance ] ;
  sh:property [ sh:path acct:hasTaxTreatment ] ;
  sh:property [ sh:path acct:hasRegistrationType ] ;
  sh:property [ sh:path hld:hasHolding ] .

hwptv:AccountData-selfdirected-holding-shape a sh:NodeShape ;
  sh:targetClass hld:Holding ;
  sh:closed true ; sh:ignoredProperties ( rdf:type ) ;
  sh:property [ sh:path hld:holdingName ; sh:minCount 1 ] ;
  sh:property [ sh:path hld:marketValue ] ;
  sh:property [ sh:path hld:costBasis ] ;
  sh:property [ sh:path hld:acquiredOn ] .
```

A variant has one response shape for each class that it covers. In the example, the default variant does not cover `hld:Holding`. The runtime drops each triple about a holding when it uses the default variant (REQ-CTX-7).

**Requirements**

**REQ-CTX-1.** A tool MAY have output variants. A tool without output variants uses its tool contract as its only response shape.

**REQ-CTX-2.** A tool that has an output variant SHALL have exactly one default variant. Two variants of one tool SHALL NOT have the same set of `tlv:forContext` values.

**REQ-CTX-3.** Each output variant SHALL have exactly one `tlv:variantOfTool` value and at least one `tlv:responseShape` value. Each `tlv:forContext` value SHALL be a concept of a registered context scheme. A variant SHALL NOT have two `tlv:forContext` values from the same scheme.

**REQ-CTX-4.** An output variant SHALL narrow the tool contract. Every `sh:path` and every `sh:targetClass` of its response shapes SHALL satisfy the response shape rules above (check V-38).

**REQ-CTX-5.** The variants of one tool SHALL be unambiguous. Take every request context that you can build from the concepts that the variants use and their narrower concepts. For each one, one variant SHALL be the most specific (check V-37).

**REQ-CTX-6.** The runtime SHALL take the request context from the authenticated session and the platform. It SHALL NOT take it from the text of the question, or from a statement of the user in the conversation.

**REQ-CTX-7.** The runtime SHALL add to the working ABox only the triples that are inside the selected variant (REQ-ABX-1). It SHALL drop each triple that is outside the variant and SHALL record a finding for the data provider. When a required property of the variant is missing, the runtime SHALL record a context gap.

**REQ-CTX-8.** When the request context is empty, or no context-specific variant matches, the runtime SHALL use the default variant. The data provider SHALL review the default variant as the response for a caller whose context is not known. The default variant SHOULD be the most restrictive variant (REQ-CTX-15).

**REQ-CTX-9.** The data provider SHALL store an output variant module in the `response-shapes/` folder of the provider binding that holds its tool. The data provider owns it. It SHALL reference sub-domain terms only (REQ-LOS-2). Its IRI follows the binding IRI space of Table 5-1 (REQ-NS-6).

**REQ-CTX-10.** Each output variant SHALL have tests (Test Design Specification).

**REQ-CTX-14.** The runtime and the checks SHALL validate a response only against the shapes of its selected variant. Response shapes SHALL NOT be part of the constraint-shape bundle, the provider profile, or a release-wide validation run. All variants of a tool have closed shapes that target the same classes. If they run together, they reject each other's data.

**REQ-CTX-15.** The default variant SHOULD NOT give a class or property that a context-specific variant of the same tool does not give. The default variant is the response for a caller whose context is not known, so it is the fail-safe response. An exception needs an Ontology Decision Record that the data classification owner approves. Check V-38 reports a violation as an advisory finding.

### 11.9 Entitlement boundary

Entitlement is the decision of who can see which data. It depends on the identity of the caller, the account, the consent, and the policy at the time of the request. The ontology is a versioned release. It cannot hold this state. For this reason, entitlement stays outside the ontology (D-17).

**Table 11-6. Who answers which question**

| Question | Answered by | Not answered by |
|---|---|---|
| May this caller see this data? | The provider system, or the platform policy service | The ontology and the response shapes |
| Which properties does a request context normally receive? | The output variant | The provider system |
| How sensitive is a property? | The `ent:dataClassification` annotation of the term | The output variant |
| Is the response well formed for the context? | The response shape check | The policy service |

The context concepts are the shared key between the ontology and the policy service. The policy service MAY use the same concept IRIs. A change to a context concept is a change that the registry reports to its consumers (Governance and Tooling Specification, Section 16).

**REQ-CTX-11.** The ontology SHALL NOT contain user-specific permissions, entitlement grants, or consent records. A `crv:PolicyRule` instance describes a policy and links to the policy decision point that enforces it. The agent runtime SHALL NOT evaluate a policy rule to grant or deny access. A context concept is not a permission. Membership of a concept does not give access.

**REQ-CTX-12.** The provider system or the platform policy service SHALL filter data by entitlement first. The provider SHALL then return the data. The runtime SHALL check the response against the response shape after it. A response shape SHALL NOT be the only control that hides sensitive data.

**REQ-CTX-13.** The registry SHALL list, for each output variant, the classification (`ent:dataClassification`) of each property that the variant gives. The data classification owner reviews the list (check V-23).

## 12. Annotation and governance vocabulary

### 12.1 Purpose

The `ent:` vocabulary holds the annotations that every term, rule type, hint type, rule instance, and tool descriptor carries.

### 12.2 Required annotations

**Table 12-1. Required annotations**

| Annotation | Applies to | Requirement |
|---|---|---|
| `skos:prefLabel` | All | Exactly one per language `{{PH-13}}`. Unique in the release for the same kind of term. |
| `skos:definition` | Terms, rule types, hint types, tool descriptors | Required. Genus-and-difference form (ISO 704). Not circular. |
| `skos:altLabel` | Terms | Business synonyms and abbreviations. They feed the lexicon. |
| `skos:scopeNote` | Terms | Required when the term is easily confused with another term. |
| `ent:owner`, `ent:steward` | All | Registered persons or groups. |
| `ent:maturity` | All | `ent:Provisional`, `ent:Release`, or `ent:Deprecated`. |
| `owl:deprecated` | Deprecated and retired terms | `true` when `ent:maturity` is `ent:Deprecated`, and on the tombstone of a retired term. Ontology tools read this standard annotation. |
| `dcterms:isReplacedBy` | Deprecated and retired terms | The replacement term, when one exists. When a term is retired, remove its logical axioms and keep its IRI, labels, definition, and these annotations. This follows OBO Foundry principle 19. |
| `ent:classifiedUnder` | Terms, rule types, hint types | At least one node of the partitioning taxonomy. Lens nodes are optional. |
| `ent:visibility` | Terms, rule types | `ent:Published` or `ent:Internal`. |
| `ent:dataClassification` | Properties that can carry client or confidential data | Required. Values come from the enterprise data classification scheme. |
| `ent:unit` | Monetary and quantity attributes | Required. A currency code (ISO 4217) or a unit. Rates are fractions (0.10 is 10 percent). |
| `dcterms:source` | Terms and rules with an external source | Required when the definition or rule comes from FIBO, a regulation, or a standard. |

### 12.3 Agent guidance annotations

| Annotation | Purpose | Example |
|---|---|---|
| `ent:agentGuidance` | How to use the term | "A household is a planning unit. It is not an account holder." |
| `ent:doNotConfuseWith` | A term that agents confuse with this term | `fpl:WealthPlan` and `{{plan domain}}:RetirementPlan` |
| `ent:exampleQuestion` | Typical wording of a user question | "Which account should we use to raise cash?" |

Agent guidance annotations describe one term. Reasoning hints (Section 10.4) describe retrieval and presentation across terms. Guidance SHALL NOT contradict the definition or the rules.

## 13. Modeling standards

### 13.1 Pattern library

| Pattern | Use for | Rule |
|---|---|---|
| Party-in-role | Client, account holder, household member, plan participant, beneficiary, advisor | Section 8.3 |
| Agreement | Accounts, plans, mandates, fee schedules | An account is a kind of agreement with parties in roles. |
| Quantity and money | Amounts, prices, rates, ratios | A monetary or quantity attribute has a declared currency or unit (`ent:unit`) and an as-of time from its subject or the neighborhood. Use a `core:MonetaryAmount` node when one subject has amounts in more than one currency. Formulas read the literal value. |
| Temporal validity | Facts that change over time | As-of pattern of the runtime design. |
| Event and state | Process steps, lifecycle states | States are SKOS concepts, not subclasses of the entity. Allowed transitions are state-transition rules. |
| Identifier | Account numbers, security identifiers | An identifier is a separate thing with a scheme. |
| Classification | Tax treatment, engagement model, sector, risk band | Link to a SKOS concept through a subproperty of `rt:classifiedAs`. Do not make a subclass unless the classification changes logical meaning. |

### 13.2 Logic profile

- Authoring MAY use expressive OWL in the core and canonical Entity Schemas where it adds real meaning. Keep the main part of a module in OWL 2 EL when possible (Section 9.3).
- Every module SHALL produce an OWL 2 RL runtime projection.
- Disjointness axioms are recommended in the core and canonical schemas. They let the reasoner find conflicts between domains when modules merge.
- Closed-world requirements are constraint rules (SHACL), not OWL axioms.

**Datatypes.** OWL 2 reasoners support the datatypes of the OWL 2 datatype map. `xsd:date` is not in that map. Some reasoners reject it, and the OWL 2 profile validators report it. Business dates still need it: dates of birth, rule effective dates, and goal target dates are calendar dates, not points in time.

**Table 13-1. Approved datatypes outside the OWL 2 datatype map**

| Datatype | Use for | Do not use for |
|---|---|---|
| `xsd:date` | Calendar dates without a time of day: dates of birth, effective dates, target dates, acquisition dates | A point in time. Use `xsd:dateTime` (in the OWL 2 datatype map). |

**REQ-DT-1.** The range of a data property SHALL be a datatype of the OWL 2 datatype map or a datatype of Table 13-1. The standards governance team approves a change to Table 13-1 (D-31). Check V-42 enforces it.

**REQ-DT-2.** A datatype of Table 13-1 SHALL NOT be used in a datatype restriction, a data range, or a class expression. A comparison of dates is a business rule (FEEL) or a SHACL constraint.

**REQ-DT-3.** The closure builder SHALL make the reasoner input from the source with one transformation. It replaces each data property range that is a datatype of Table 13-1 with `rdfs:Literal`. It changes each literal of such a datatype in the data to a literal of type `xsd:string` with the same lexical form. The reasoners, the profile tests of V-13, V-14, and V-41, and the OWL 2 RL projection use this input. In the inferred triples, the builder changes such literals back to their original datatype. The source files, the graph build, the SHACL shapes, the SPARQL queries, and the answers keep the original datatypes.

**REQ-DT-4.** The SHACL shapes (`sh:datatype`) and check V-40 check the literals of the datatypes of Table 13-1, because the reasoner does not check them.

### 13.3 The partition test: entity or rule?

Apply this test to each statement:

1. Is it true by the meaning of the terms, whatever any policy says? Put it in the Entity Schema.
2. Can a business owner, a regulator, a contract, or a product change it, date it, or own it? Make it a business rule (a Rule Schema type and a rule instance).
3. Does it tell an agent how to retrieve, expand, or present facts, or which facts are not recorded? Make it a reasoning hint.

| Statement | Partition | Reason |
|---|---|---|
| A holding is in exactly one investment account. | Entity Schema | Definitional |
| A household role is played by a person. | Entity Schema | Definitional |
| A lot held more than the threshold number of days is long-term. | Business rule: decision | Set by tax law; dated |
| Roth earnings are the balance minus the contribution basis. | Business rule: derivation | Set by tax law |
| An account funds a goal with its whole balance, not part of it. | Business rule: constraint | Planning policy. It could change. |
| Advisors may read accounts only in their book of business. | Business rule: policy | Access policy |
| When the question compares sources of cash, compare tax treatment, tax cost, and the goal that each account funds. | Reasoning hint: answer guideline | Presentation |
| The graph records no target allocation weights. | Reasoning hint: context gap | Known gap |
| To identify the person in a role, follow `rt:isPlayedBy`. | Reasoning hint: expansion hint | Retrieval |

When a regulation or policy requires a statement, model it as a business rule with its authority, even if it is also true by definition today.

---

# Part D – Taxonomy hub structure

## 14. Taxonomy hub

### 14.1 Purpose

The enterprise has many taxonomies. Different groups own them and keep them in different tools. The taxonomy hub registers each taxonomy, records its versions, maps between them, and makes one of them the partitioning taxonomy. It does not merge the taxonomies or change their source ownership. The source scheme stays with its accountable owner.

The hub is open to new LENS, REFERENCE, and EXTERNAL schemes. The first navigation priority is the customer intent/job taxonomy family (the customer journey taxonomy where it classifies jobs and tasks) and the data-concept taxonomy family. These are the two main taxonomy families that connect customer journeys to enterprise data models, including the models of the enterprise data platform. Journey sequence may also use a separate process model. These priorities do not limit the hub to these taxonomies. This section defines the structure. The Governance and Tooling Specification defines ingestion, checks, and change control.

### 14.2 Taxonomy roles

| Role | Count | Decides ownership | Used for | Examples |
|---|---|---|---|---|
| PARTITIONING | Exactly one | Yes | Domain boundaries, ownership, release scope | Enterprise subject-area taxonomy `{{PH-04}}` |
| LENS | Many | No | Classification, navigation, agent grounding, impact analysis | Business capabilities, customer intents and jobs, journey types, user tasks, data concepts, data providers, product catalog, regulatory obligations |
| REFERENCE | Many | No | Controlled values in data and rules | Account types, tax treatments, engagement models, transaction codes, lifecycle states, risk bands `{{PH-12}}`, request context (segment, channel, jurisdiction; D-24) |
| EXTERNAL | Many | No | Interoperability with industry classifications | ISO 10962 (CFI), ISO 3166, ISO 4217 |

A product catalog is a LENS taxonomy. It does not assign ontology ownership. A product-domain view uses published ontology terms for a product or service. It does not replace a business domain or a sub-domain ontology.

### 14.3 Structure

```mermaid
flowchart TB
  subgraph HUB["Taxonomy hub"]
    PT["Partitioning taxonomy<br/>level 1: domains<br/>level 2: canonical ontology coverage"]
    OV["Partition overlay<br/>council-approved adjustments"]
    LT["Lens taxonomies"]
    RS["Reference schemes"]
    ET["External schemes"]
    XW["Crosswalks - SSSOM"]
    IP["Intent navigation profiles"]
  end
  PT --- OV
  LT -->|mapped by| XW
  XW -->|to| PT
  ET -->|mapped by| XW
  XW -->|to| RS
  IP -->|routes| LT
  IP -->|requires terms from| CAN
  IP -->|resolves scope| SUB
  PT -->|level-1 node: 1 to 1| DOM["Domain"]
  PT -->|level-2 node: covered by exactly 1| CAN["Canonical ontology"]
  SUB["Sub-domain scopes"]
  TERM["Terms, rule types, hint types"] -->|ent:classifiedUnder| PT
  TERM -.->|ent:classifiedUnder, optional| LT
  RULE["Rule outputs and classifications"] -->|values from| RS
```

**REQ-TAX-1.** Each level-1 node of the partitioning taxonomy SHALL map to exactly one domain. Each domain maps to one or more level-1 nodes and has one accountable owner.

**REQ-TAX-2.** Each level-2 node SHALL be covered by exactly one canonical ontology. A canonical ontology MAY cover several level-2 nodes of its domain.

**REQ-TAX-3.** Every term, rule type, and hint type SHALL be classified under at least one partitioning node that its own domain covers.

**REQ-TAX-4.** A change that moves a partitioning node between domains needs council approval.

**REQ-TAX-5.** The hub MAY hold a partition overlay: a council-approved adjustment of the source taxonomy for ontology purposes. The source taxonomy does not change.

**REQ-TAX-6.** Taxonomies are SKOS concept schemes. TBox modules do not import them as class hierarchies (DEP-10).

**REQ-TAX-7.** Reference schemes hold the values for classification properties (Section 13.1). For example, tax treatment values (taxable, tax-deferred, tax-free) are concepts in a tax treatment reference scheme.

### 14.4 Crosswalks and ontology mappings

Crosswalks connect lens taxonomies to the partitioning taxonomy, and to each other where useful. They use SKOS mapping relations when both endpoints are SKOS concepts. Store them as SSSOM mapping sets with confidence, method, author, and review status.

Use an SSSOM mapping record to map a taxonomy concept to a canonical class or property. Because the target is not a SKOS concept, use an approved non-SKOS mapping predicate (parameter P-18). Do not use a SKOS mapping predicate for this mapping. Choose P-18 from the predicates that the SSSOM specification recommends when the meaning fits, for example `rdfs:seeAlso` for a navigation link. Otherwise define an enterprise annotation property with a definition. Do not use `oboInOwl:hasDbXref`, because its meaning is not clear. Record the source, target, relation, justification, confidence, author, and review status. Do not treat a mapping as identity or equivalence unless the owners approve that meaning and the ontology contains the required axiom.

Use PROV-O [9] when the hub needs portable RDF provenance for a source import, mapping activity, or review. Keep provenance separate from the mapping relation. Provenance records who or what produced a mapping; it does not make the mapping correct.

| From | To | Purpose |
|---|---|---|
| Business capabilities | Partitioning taxonomy | Which domains support which capabilities |
| Customer intent and job concepts | Business capability concepts | Identify capabilities that address an intent |
| Data concepts | Canonical classes or properties | Find the ontology meaning for an information subject |
| Data concepts | Registered data assets and data model elements | Find logical and physical model elements for an information subject |
| Data providers | Partitioning taxonomy and sub-domains | Which providers supply data for which domains and sub-domains |
| Regulatory obligations | Rule types | Which rules implement which obligations |
| External classifications | Reference schemes | Interoperability |

### 14.5 Intent and journey schemes

An intent scheme describes the jobs and outcomes that a customer wants to achieve. A user may express an intent with a verb, a noun, or a full question. The concept means the job or outcome. A label records wording that an agent can use to find that concept.

Represent customer intents and jobs as `skos:Concept` resources in an intent LENS scheme. Give each concept a stable IRI, a language-tagged `skos:prefLabel`, and a clear `skos:definition`. Add language-tagged `skos:altLabel` values for known synonyms and customer wording. Use `skos:scopeNote` to state limits or to distinguish similar intents. Do not use a verb label by itself when the intended outcome is unclear. Follow the SKOS integrity conditions for concept labels [7].

Use `skos:broader` and `skos:narrower` only when one job is genuinely broader or narrower than another job. These properties do not state journey order, prerequisites, causality, or business capability.

A journey taxonomy may classify journey types, stages, or tasks. It does not define the order of steps. When a journey needs sequence, branching, conditions, or process ownership, model it as a process. BPMN 2.0.2 [17] is the recommended standard when teams need a portable process model. Link each relevant BPMN task to the intent concept that it implements. Do not use SKOS hierarchy to represent process flow.

The intent scheme does not assert that a person has an intent. The runtime may classify a question against an intent concept for one session. That classification is runtime data. It is not a fact in the enterprise ontology or the working ABox.

**REQ-TAX-8.** Each released intent concept SHALL have a stable IRI, at least one language-tagged preferred label, and a definition. A concept SHALL have no more than one preferred label in each language.

**REQ-TAX-9.** A journey sequence SHALL use a process model or an approved workflow structure. It SHALL NOT use `skos:broader` or `skos:narrower` to mean sequence or transition.

### 14.6 Data concept schemes and data assets

A data concept scheme classifies information subjects that users, products, or agents need to find. It is a LENS taxonomy. It does not set domain ownership and it does not define the authoritative meaning of a business entity or attribute.

Use the canonical Entity Schema for the meaning of a business entity, relationship, or property. For example, a data concept such as “transaction activity” may classify the canonical `Transaction` class and its relevant properties. Do not define a second business class in the taxonomy to represent the same meaning. The data concept can have a broader or narrower taxonomy position when that helps users navigate.

Use a reviewed SSSOM mapping set to link data concepts to canonical classes or properties. The mapping record SHALL identify the source concept, target term, relation, justification, confidence, author, and review status. Use an approved non-SKOS relation because the target is an OWL class or property, not a SKOS concept. A mapping is navigation metadata. It does not make the source and target equivalent and it does not add an OWL axiom.

Represent physical datasets and data services in the approved data catalog. DCAT 3 [16] provides a standard catalog model for these assets. A dataset MAY use `dcat:theme` to point to a data concept. DCAT does not by itself define the full structure of a data model. The model may expose logical elements, such as semantic models, dimensions, measures, and metrics, and physical elements, such as databases, schemas, tables, views, and columns. Use the approved catalog vocabulary or a governed extension to represent the elements that the enterprise data model metadata source exposes. Keep their stable source identifiers and object types. Do not copy the full data model catalog into the taxonomy hub.

Map data concepts to registered data model elements when a mapping is available. The mapping SHALL identify the source element, its object type, the target data concept or canonical term, the relation, the source model version or extraction time, the owner, and review status. Use SSSOM when its mapping model and predicate are suitable. Otherwise use the approved catalog mapping format. Do not treat a data platform object name as the authoritative business definition unless its owner has approved that role.

This design links the ontology graph to the enterprise data model. It does not decide that the data platform or the ontology is the authority for every definition. The owner of each term and model element SHALL record the approved source of meaning and any difference between them.

The provider binding maps source fields to terms in the approved sub-domain scope. It identifies the tool, provider, access constraints, and system-of-record claims. The mapping from a source field to a canonical term remains provider data and follows the provider-binding rules in Section 16.6. Do not infer that a dataset, API, or field exists from a taxonomy concept.

**REQ-TAX-10.** Each released data concept SHALL be a SKOS concept with a stable IRI, at least one language-tagged preferred label, and a definition. If it denotes a business entity, relationship, or property, its authoritative meaning SHALL be in the owning canonical or approved sub-domain Entity Schema.

**REQ-TAX-11.** Data-concept mappings SHALL identify their relation and review metadata. A mapping to a data model element SHALL also preserve its source identifier, object type, model version or extraction time, and owner. Mappings SHALL NOT assert class, property, or individual identity by default.

**REQ-TAX-12.** Dataset, data-service, and data model element descriptions SHALL remain distinct from ontology terms and provider field mappings. A catalog link SHALL NOT replace a provider binding for runtime access.

**REQ-TAX-21.** The runtime SHALL NOT make, or run, a query against a data model element that it finds through a mapping. Data model element references are discovery and governance metadata only. Runtime data access is only through tool descriptors (Section 11).

### 14.7 Intent navigation profiles

An intent concept describes what a customer wants to do. It does not identify which product, ontology terms, or data sources can answer a question. An **intent navigation profile** connects one intent to the governed resources that an agent needs to navigate.

An intent profile is governed release content that the taxonomy hub registers. Store a product-specific profile with the product-domain view that it supports. It uses the `nav:` taxonomy navigation vocabulary. The vocabulary defines descriptive discovery links. These links SHALL NOT act as logical assertions about customer facts or change business meaning. Product and service owners maintain profiles with the relevant taxonomy and domain owners.

The `nav:` vocabulary defines `nav:IntentProfile` and the properties in Table 14-1. `nav:IntentProfile` is a class for metadata records. Declare the navigation link properties as OWL annotation properties, or keep the profile graph outside the logical OWL TBox. Do not add OWL domain or range axioms for these links. Use SHACL shapes to validate the target types and cardinalities. Use `nav:implementsIntent` on a process task when the task implements an intent.

The primary navigation path links a customer intent or journey task to a profile, then to a capability or product view, required ontology terms, and data concepts. The data-concept mappings lead to canonical terms and registered data model elements. Other LENS, REFERENCE, and EXTERNAL schemes may add useful context. They do not replace this path.

**Table 14-1. Intent navigation profile terms**

| Term | Target or use | Meaning |
|---|---|---|
| `nav:IntentProfile` | Class of profile resources | A governed set of navigation links for one intent in one product or service context |
| `nav:forIntent` | Exactly one intent `skos:Concept` | The intent that this profile supports |
| `nav:supportedByCapability` | Zero or more capability concepts | Capabilities that can satisfy the intent |
| `nav:usesProductView` | Zero or more published product-domain views | Product or service models that can satisfy the intent |
| `nav:requiresOntologyTerm` | One or more published classes or properties | Terms needed to understand or answer the intent |
| `nav:usesDataConcept` | Zero or more data concepts | Data-taxonomy concepts that help find required information |
| `nav:requiresSubdomain` | Zero or more approved sub-domain scopes | Scopes used to resolve eligible provider bindings |
| `nav:implementsIntent` | One intent `skos:Concept` on a process task | The intent implemented by a task, such as a BPMN task |
| `nav:ProductView` | Class of product-domain view resources | A selection of published terms and sub-domain scopes for one product or service (Section 16.7) |
| `nav:includesTerm` | One or more published classes or properties, on a product view | A term that the product view uses |
| `nav:includesScope` | Zero or more approved sub-domain scopes, on a product view | A sub-domain scope that the product view uses |

Every profile SHALL have exactly one `nav:forIntent` value. It SHALL identify at least one capability or product-domain view. Its ontology-term links SHALL resolve to published terms. Its product view and sub-domain links SHALL resolve to approved resources. A profile MAY identify more than one product view or sub-domain when the user’s context requires a choice.

Profiles do not link directly to provider tools. The runtime resolves the approved sub-domain scope, then follows the TLV descriptors for the required terms. This keeps provider scope, authorization, tool ordering, and data-provider ownership under the existing rules.

The following example shows navigation metadata. It does not assert that a customer owns an account or has made a transaction.

```turtle
@prefix nav:  <https://onto.example/tax/nav/> .

<https://onto.example/tax/profile/payments/transfer-funds>
  a nav:IntentProfile ;
  nav:forIntent <https://onto.example/tax/intent/TransferFunds> ;
  nav:supportedByCapability <https://onto.example/tax/capability/MoveMoney> ;
  nav:usesProductView <https://onto.example/product/payments/view/> ;  # Table 5-1 pattern, Section 16.7
  nav:requiresOntologyTerm <https://onto.example/dom/account/acct/Account> ,
                           <https://onto.example/dom/payments/pay/Transfer> ;
  nav:usesDataConcept <https://onto.example/tax/data/TransferActivity> ;
  nav:requiresSubdomain <https://onto.example/sub/retail-payments/pay/> .
```

For each question, the runtime SHALL use the intent profile as a route, not as evidence. It SHALL:

1. identify one or more candidate intent concepts from the question and its context, and select one by the rules of REQ-TAX-20;
2. ask for clarification when the intent or product context is ambiguous;
3. retrieve matching profiles and select a published product view or capability;
4. resolve the required ontology terms and approved sub-domain scopes;
5. select tools through the TLV descriptors and check authorization;
6. retrieve and validate facts, then retrieve applicable rules and hints; and
7. answer from evidence and state any context gaps.

The profile MAY guide discovery. It SHALL NOT create facts, override rule retrieval, bypass provider authorization, or cause the runtime to treat taxonomy membership as evidence.

**REQ-TAX-13.** Each released intent profile SHALL have exactly one intent, at least one capability or product view, and resolvable links to every referenced term and scope.

**REQ-TAX-14.** Intent profiles SHALL NOT assert customer facts or replace tool descriptors, provider bindings, rules, or authorization checks.

**REQ-TAX-15.** Each released profile SHALL have at least one competency question. The test SHALL check the expected intent, product view or capability, required terms, sub-domain scopes, eligible tools, applicable rules, and evidence expected in the answer.

**REQ-TAX-20.** Text and vector indexes SHALL only produce candidate intent concepts. The runtime SHALL select an intent by deterministic rules: an exact or alternative label match, or one candidate whose score is above the threshold that parameter P-23 sets. Otherwise it SHALL use the CLARIFY route of the runtime design. The audit record SHALL contain the selected intent, the candidates, and their scores. Research on ontology checks of agent queries found that most missed errors were wrong paths, filters, or scope. A deterministic choice of intent and scope is therefore a primary guard.

### 14.8 Validation and release

Use SHACL shapes to check SKOS scheme structure, stable concept IRIs, language-tagged labels, definitions, profile cardinality, link targets, maturity, and owner metadata. A profile shape SHALL require exactly one `nav:forIntent` value, at least one capability or product view, and published targets for every ontology-term link. It SHALL validate data concepts against a registered data-concept scheme and sub-domain links against approved scope records. Use the taxonomy hub checks to detect duplicate or ambiguous labels, broken crosswalks, stale target terms, and mappings that need review. Use SSSOM validation for mapping records.

The release SHALL include the versioned SKOS schemes (including the context schemes of Section 14.9), approved crosswalks and data-concept mappings, intent profiles, profile competency tests, and the registry metadata needed to resolve owners and versions. It MAY include DCAT dataset or data-service identifiers and reviewed references to data model elements. It SHALL NOT copy provider secrets, client data, or runtime facts into the taxonomy hub.

The runtime SHALL use labels and profile links to find candidate routes. It SHALL use only published ontology terms, approved scopes, authorized tools, validated payloads, and applicable rule versions to produce an answer.

### 14.9 Request context schemes

A request context describes the circumstances of one request: who is asking, through which channel, and under which jurisdiction. The runtime uses the request context to select the response shape of a tool (Section 11.8). The hub holds the concepts that describe request context as SKOS concept schemes.

Request context is a different axis from customer intent. An intent scheme (Section 14.5) answers the question "what does the person want to do?". A context scheme answers the question "who is asking, and in what setting?". Any intent can occur in any context. For this reason, context is not part of the intent and journey taxonomy (D-15, amended by D-24). If both axes are in one tree, the tree needs a concept for each combination.

**Table 14-2. Context schemes**

| Dimension | Scheme ID | Question | Examples (illustration only) | Owner |
|---|---|---|---|---|
| Segment | `ctx-segment` | Which kind of client or investor is the caller? | retail client, self-directed investor | `{{PH-19}}` |
| Channel | `ctx-channel` | Through which channel does the request arrive? | mobile app, web, advisor workstation, contact center, agent interface | `{{PH-19}}` |
| Jurisdiction | `ctx-jurisdiction` | Under which legal or regulatory jurisdiction is the response given? | a country, a state, a regulatory region | `{{PH-19}}` |

Each dimension is one REFERENCE concept scheme (Section 14.2, D-24). Context concepts drive runtime selection and are the shared key with the policy service. These are the properties of controlled values, not of a navigation lens. The hub stays open to more dimensions. A new dimension needs a council decision and an Ontology Decision Record.

**Table 14-3. Context scheme terms (taxonomy navigation vocabulary additions)**

| Term | Target or use | Meaning |
|---|---|---|
| `nav:ContextScheme` | Class of `skos:ConceptScheme` resources | A concept scheme that describes one dimension of request context |
| `nav:ContextDimension` | Class | A dimension of request context |
| `nav:SegmentDimension`, `nav:ChannelDimension`, `nav:JurisdictionDimension` | Individuals of `nav:ContextDimension` | The three dimensions of this version |
| `nav:contextDimension` | From a `nav:ContextScheme` to exactly one `nav:ContextDimension` | The dimension that the scheme describes |

**Hierarchy.** In a context scheme, `skos:broader` means "is a more general context". Every request that matches a narrower concept also matches its broader concept. The variant selection (Section 11.8) uses this to fall back from a specific concept to a general concept. Do not use `skos:broader` in a context scheme for another meaning.

**Mapping.** A jurisdiction concept MAY have a SKOS mapping to a concept of an EXTERNAL scheme, for example ISO 3166, when both are SKOS concepts. A segment or channel concept MAY be mapped to the codes of a source system with an SSSOM mapping set. A context concept SHALL NOT be used as an OWL class. A reviewed non-SKOS mapping MAY link a context concept to an ontology term. That mapping is navigation metadata (Section 14.4). It does not make the concept and the term equivalent.

**Request context is runtime data.** A context scheme does not say that a person belongs to a segment. The platform assigns the request context to a session. That assignment is not a fact in the enterprise ontology or in the working ABox.

The following example shows a scheme and two concepts. The definitions are placeholders. The scheme owner writes the real definitions.

```turtle
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix nav:  <https://onto.example/tax/nav/> .
@prefix ent:  <https://onto.example/std/ent/> .
@prefix ctx-segment: <https://onto.example/tax/ctx-segment/> .

ctx-segment: a skos:ConceptScheme , nav:ContextScheme ;
  nav:contextDimension nav:SegmentDimension ;
  skos:prefLabel "Client segment"@en ;
  ent:owner <https://onto.example/test/party/segment-scheme-owner> ;  # the owner named by PH-19
  ent:maturity ent:Provisional .

ctx-segment:RetailClient a skos:Concept ;
  skos:inScheme ctx-segment: ;
  skos:topConceptOf ctx-segment: ;
  skos:prefLabel "retail client"@en ;
  skos:definition "{{definition from the segment owner}}"@en .

ctx-segment:SelfDirectedInvestor a skos:Concept ;
  skos:inScheme ctx-segment: ;
  skos:broader ctx-segment:RetailClient ;
  skos:prefLabel "self-directed investor"@en ;
  skos:definition "{{definition from the segment owner}}"@en .
```

This version of the specification does not link a context concept to an intent concept. A real case can need a link. An example is an intent that exists only in some contexts. Then the council can add a link property in a later version.

**REQ-TAX-16.** Each context scheme SHALL be a registered SKOS concept scheme of type `nav:ContextScheme`. It SHALL have exactly one `nav:contextDimension` value and one accountable owner. A concept SHALL belong to exactly one context scheme.

**REQ-TAX-17.** Each released context concept SHALL have a stable IRI, at least one language-tagged preferred label, and a definition. A context concept SHALL have at most one `skos:broader` value. The `skos:broader` relation in a context scheme SHALL NOT form a cycle.

**REQ-TAX-18.** A context concept SHALL NOT assert a customer fact or an entitlement. It SHALL NOT be an OWL class. It SHALL NOT have an identity or equivalence link to an ontology term.

**REQ-TAX-19.** Context concepts SHALL follow the same maturity, change-control, and release rules as the other taxonomy schemes. A change to a released context concept needs an impact analysis of the output variants that use it.
---

# Part E – Domain templates

## 15. Canonical domain ontology template

### 15.1 Definition

A canonical domain ontology holds the enterprise-wide meaning for part of one domain. Every line of business and every sub-domain uses the same canonical meaning. A domain has one or more canonical ontologies. It has more than one when parts of its subject area change independently or have different experts.

### 15.2 Candidate domain register

The domains and canonical ontologies below are **candidates**. Q9 accepted this candidate structure. The council confirms each row and names its owner (`{{PH-05}}`, `{{PH-06}}`). Teams SHALL NOT create a canonical ontology before its row is confirmed.

| Domain (partitioning level 1) | Candidate canonical ontologies (prefix) | Owner |
|---|---|---|
| Party and Relationship | `pty` Party and Role, `hh` Household and Relationship | `{{PH-05}}` |
| Advisor and Distribution | `dist` Advisor and Coverage | `{{PH-05}}` |
| Account and Agreement | `acct` Account, `agr` Agreement and Terms | `{{PH-05}}` |
| Product and Instrument | `prd` Product Offering, `ins` Instrument | `{{PH-05}}` |
| Market and Reference Data | `mkt` Prices and Benchmarks, `cax` Corporate Actions | `{{PH-05}}` |
| Holdings and Portfolio | `hld` Holdings, `perf` Performance | `{{PH-05}}` |
| Advice and Planning | `adv` Mandate and Model, `fpl` Financial Planning | `{{PH-05}}` |
| Suitability and Investor Profile | `suit` Investor Profile and Suitability | `{{PH-05}}` |
| Orders and Trading | `ord` Orders and Executions | `{{PH-05}}` |
| Transactions and Money Movement | `txn` Transactions and Transfers | `{{PH-05}}` |
| Plan and Benefit | `pln` Plan | `{{PH-05}}` |
| Fees and Billing | `fee` Fees | `{{PH-05}}` |
| Tax | `tax` Tax Treatment | `{{PH-05}}` |
| Interaction and Servicing | `int` Interaction | `{{PH-05}}` |
| Compliance and Surveillance | `cmp` Surveillance and Controls | `{{PH-05}}` |

`fpl` Financial Planning is new in this version. It comes from the worked example.

### 15.3 Two partitions

```mermaid
flowchart TB
  subgraph CANON["Canonical ontology {prefix}"]
    ES["{prefix} Entity Schema<br/>classes, attributes, relationships,<br/>definitions, published interface"]
    RS["{prefix}r Rule Schema<br/>rule types, hint types,<br/>rule templates, question slots"]
  end
  CORE["Enterprise core"] --> ES
  RTV["RTV"] --> ES
  CRV["CRV"] --> RS
  ES --> RS
  OTHER["Published terms of other<br/>canonical Entity Schemas"] --> RS
  RS -.->|types| CAT["Rule catalog - not TBox"]
```

| Partition | Contains | Does not contain |
|---|---|---|
| Entity Schema `{prefix}` | Classes, attributes, relationships, definitional axioms, annotations, published interface | Thresholds, policies, calculations, lifecycle permissions, effective-dated logic, tool references |
| Rule Schema `{prefix}r` | Rule types and hint types (subclasses of CRV kinds), rule templates (SHACL shapes for instances), question slots | Rule instances, parameter values, executables, tool references |

**REQ-PART-1.** The Entity Schema SHALL NOT import its Rule Schema, the CRV, or the TLV.

**REQ-PART-2.** The Rule Schema SHALL import its Entity Schema and the CRV. It MAY reference published terms of other canonical Entity Schemas.

**REQ-PART-3.** The two partitions are versioned and released separately.

**REQ-ES-1.** Every class SHALL be a subclass of a core class (REQ-CORE-1).

**REQ-ES-2.** Every object property SHALL be a subproperty of an RTV type (REQ-RTV-1).

**REQ-ES-3.** Terms that other domains or sub-domains use SHALL be marked `ent:Published`. A breaking change to a published term is MAJOR.

**REQ-RS-1.** Every rule type and hint type SHALL be a subclass of exactly one CRV kind.

**REQ-RS-2.** Every business rule type SHALL have a rule template: a SHACL node shape that targets the rule type and states the required inputs, outputs, parameters, executable type, authority, and minimum number of test cases (P-10).

**REQ-RS-3.** Every hint type SHALL have a template that states its required properties and at least one retrieval route.

### 15.4 Entity Schema template

Copy this template. Replace every `{{...}}` token. The pipeline rejects a module that still has a `{{` token (check V-30).

```text
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix core: <https://onto.example/std/core/> .
@prefix rt:   <https://onto.example/std/rtv/> .
@prefix ent:  <https://onto.example/std/ent/> .
@prefix {{prefix}}: <https://onto.example/dom/{{domain}}/{{prefix}}/> .

<https://onto.example/dom/{{domain}}/{{prefix}}/> a owl:Ontology ;
  owl:versionIRI <https://onto.example/dom/{{domain}}/{{prefix}}/{{version}}/> ;
  owl:imports <https://onto.example/std/core/{{coreVersion}}/> ,
              <https://onto.example/std/rtv/{{rtvVersion}}/> ;
  skos:prefLabel "{{Canonical ontology name}}"@en ;
  ent:owner <{{domain owner IRI}}> ;
  ent:classifiedUnder <{{partitioning level-2 node IRI}}> .

# One block per class. Instruction: write a genus-and-difference definition.
{{prefix}}:{{ClassName}} a owl:Class ;
  rdfs:subClassOf core:{{CoreClass}} ;
  skos:prefLabel "{{class label}}"@en ;
  skos:definition "{{A <genus> that <difference>.}}"@en ;
  ent:owner <{{domain owner IRI}}> ;
  ent:maturity ent:Provisional ;
  ent:visibility ent:{{Published|Internal}} ;
  ent:classifiedUnder <{{partitioning node IRI}}> .

# One block per relationship. Instruction: choose exactly one RTV parent.
{{prefix}}:{{relationshipName}} a owl:ObjectProperty ;
  rdfs:subPropertyOf rt:{{rtvType}} ;
  rdfs:domain {{prefix}}:{{DomainClass}} ;
  rdfs:range {{prefix}}:{{RangeClass}} ;
  skos:prefLabel "{{label}}"@en ;
  skos:definition "{{definition}}"@en ;
  ent:owner <{{domain owner IRI}}> ;
  ent:maturity ent:Provisional .

# One block per attribute. Instruction: add ent:dataClassification for client data.
{{prefix}}:{{attributeName}} a owl:DatatypeProperty ;
  rdfs:domain {{prefix}}:{{Class}} ;
  rdfs:range xsd:{{datatype}} ;
  skos:prefLabel "{{label}}"@en ;
  skos:definition "{{definition}}"@en ;
  ent:dataClassification ent:{{classification}} ;
  ent:owner <{{domain owner IRI}}> ;
  ent:maturity ent:Provisional .
```

**Characteristics part template.** Put inverse, symmetric, and functional object property axioms here, not in the main part (Section 9.3).

```text
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix ent:  <https://onto.example/std/ent/> .
@prefix {{prefix}}: <https://onto.example/dom/{{domain}}/{{prefix}}/> .

<https://onto.example/dom/{{domain}}/{{prefix}}/characteristics/> a owl:Ontology ;
  owl:versionIRI <https://onto.example/dom/{{domain}}/{{prefix}}/characteristics/{{version}}/> ;
  ent:owner <{{domain owner IRI}}> ;
  ent:maturity ent:Provisional .

# Only the axioms of REQ-PROF-2, about properties of this module.
{{prefix}}:{{relationshipName}} owl:inverseOf {{prefix}}:{{inverseName}} .
{{prefix}}:{{functionalRelationship}} a owl:FunctionalProperty .
```

### 15.5 Rule Schema template

```text
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix sh:   <http://www.w3.org/ns/shacl#> .
@prefix crv:  <https://onto.example/std/crv/> .
@prefix ent:  <https://onto.example/std/ent/> .
@prefix {{prefix}}:  <https://onto.example/dom/{{domain}}/{{prefix}}/> .
@prefix {{prefix}}r: <https://onto.example/dom/{{domain}}/{{prefix}}r/> .

<https://onto.example/dom/{{domain}}/{{prefix}}r/> a owl:Ontology ;
  owl:versionIRI <https://onto.example/dom/{{domain}}/{{prefix}}r/{{version}}/> ;
  owl:imports <https://onto.example/dom/{{domain}}/{{prefix}}/{{entityVersion}}/> ,
              <https://onto.example/std/crv/{{crvVersion}}/> .

# Business rule type. Instruction: choose exactly one CRV business rule kind.
{{prefix}}r:{{RuleTypeName}} a owl:Class ;
  rdfs:subClassOf crv:{{ConstraintRule|DerivationRule|DecisionRule|StateTransitionRule|PolicyRule}} ;
  skos:prefLabel "{{rule type label}}"@en ;
  skos:definition "{{definition}}"@en ;
  crv:appliesTo {{prefix}}:{{SubjectClass}} ;
  ent:owner <{{domain owner IRI}}> ;
  ent:maturity ent:Provisional .

# Rule template. Instruction: set sh:minCount on crv:hasTestCase to parameter P-10.
{{prefix}}r:{{RuleTypeName}}Template a sh:NodeShape ;
  sh:targetClass {{prefix}}r:{{RuleTypeName}} ;
  sh:property [ sh:path crv:ruleText ; sh:minCount 1 ] ;
  sh:property [ sh:path crv:authority ; sh:minCount 1 ] ;
  sh:property [ sh:path crv:effectiveFrom ; sh:datatype xsd:date ; sh:minCount 1 ] ;
  sh:property [ sh:path crv:hasInputBinding ; sh:minCount {{n}} ] ;
  sh:property [ sh:path crv:implementedBy ; sh:class crv:{{ArtifactClass}} ; sh:minCount 1 ] ;
  sh:property [ sh:path crv:hasTestCase ; sh:minCount {{P-10}} ] .

# Hint type. Instruction: choose exactly one CRV hint kind.
{{prefix}}r:{{HintTypeName}} a owl:Class ;
  rdfs:subClassOf crv:{{AnswerGuideline|ContextGap|ExpansionHint|FactSummary|ContextSeedHint|InferenceHint}} ;
  skos:prefLabel "{{hint type label}}"@en ;
  skos:definition "{{definition}}"@en ;
  ent:owner <{{domain owner IRI}}> ;
  ent:maturity ent:Provisional .

# Question slot. Instruction: add cue words in each supported language.
{{prefix}}r:{{slotName}} a crv:QuestionSlot ;
  skos:prefLabel "{{slot label}}"@en ;
  crv:slotValueKind crv:{{MoneyValue|YearValue|DateValue|PercentValue|NumberValue}} ;
  crv:slotCue "{{cue 1}}"@en , "{{cue 2}}"@en .
```

### 15.6 Published interface

A canonical ontology's published interface is the set of its published Entity Schema terms, published rule types and hint types, and question slots. Other domains and sub-domains use only these. The registry records each consumer of each published term.

## 16. Sub-domain ontology template

### 16.1 Kinds

A sub-domain ontology specializes canonical meaning for a narrower scope. Each sub-domain declares its kind.

| Kind | Examples |
|---|---|
| LINE_OF_BUSINESS | Managed Accounts, Self-Directed Brokerage, Workplace Services |
| PRODUCT_FAMILY | Separately Managed Accounts, Annuities, Health Savings Accounts |
| FINER_SUBJECT_AREA | Tax Lots, Household Wealth Planning |
| REGIONAL_OR_REGULATORY_VARIANT | Terms and rules for one jurisdiction or regime |
| PROVIDER_ALIGNED | A thin sub-domain that exists to bind a source that serves the whole canonical scope, for example a security master (Q13) |

The sub-domain list of each domain is placeholder `{{PH-07}}`.

A sub-domain has an Entity Schema partition, a Rule Schema partition, a rule catalog, and a provider binding module in the ontology model. Any of them MAY be empty, but a sub-domain with data providers has a provider binding module. Under proposed decision D-14, the repository may store the provider binding module in the product-domain folder that uses it.

### 16.2 Extension contract

**Table 16-1. What a sub-domain may and may not do**

| A sub-domain MAY | A sub-domain SHALL NOT |
|---|---|
| Add subclasses of canonical classes | Add a superclass to a canonical class |
| Add subproperties of canonical properties | Change the domain or range of a canonical property, except with a narrower subproperty |
| Add attributes and relationships for its own classes | Redeclare or change the definition of a canonical term |
| Add rule types and hint types that specialize canonical types or CRV kinds | Remove or weaken a canonical constraint, decision, or policy rule |
| Add stricter rule instances | Relax a canonical rule without an approved override |
| Add question slots and retrieval cues for its scope | Publish terms for other domains (use promotion to canonical) |
| Bind tools through its provider binding module | Bind tools to terms outside its scope |

### 16.3 Parents and depth

```mermaid
flowchart TB
  subgraph D0["Depth 0 - canonical"]
    ACCT["acct Account"]
    PLN["pln Plan"]
    FPL["fpl Financial Planning"]
    HLD["hld Holdings"]
  end
  subgraph D1["Depth 1 - sub-domains"]
    MGD["mgd Managed Accounts<br/>primary: Account"]
    SDB["sdb Self-Directed Brokerage<br/>primary: Account"]
    WKP["wkp Workplace Plan Accounts<br/>primary: Plan"]
    HWP["hwp Household Wealth Planning<br/>primary: Financial Planning"]
  end
  subgraph D2["Depth 2 - sub-sub-domains"]
    SMA["sma Separately Managed Accounts"]
  end
  ACCT --> MGD
  ACCT --> SDB
  PLN --> WKP
  ACCT -.->|secondary| WKP
  FPL --> HWP
  ACCT -.->|secondary| HWP
  HLD -.->|secondary| HWP
  MGD --> SMA
```

- Depth 0 is a canonical ontology. Depth 1 is a sub-domain that extends one or more canonical ontologies. Depth 2 is a sub-sub-domain that extends exactly one depth-1 sub-domain.
- A depth-1 sub-domain declares one primary domain. The primary domain owns it and decides its changes. The other parents are secondary.
- A sub-domain uses only published terms of its parents.
- When two parents conflict for a sub-domain, the conflict is raised against the canonical ontologies. The sub-domain does not solve it locally.

**REQ-SUB-1.** The pipeline SHALL reject an extension deeper than 2, or a depth-2 ontology with more than one depth-1 parent.

### 16.4 Promotion to canonical

Two cases need promotion to the canonical ontology: two or more sub-domains need the same concept, rule type, or hint type; or another domain needs a sub-domain term. In these cases, the term SHALL be promoted. The sub-domain terms become subclasses of the promoted term or are deprecated.

### 16.5 Sub-domain Entity Schema template

Use the template of Section 15.4 with these changes:

- The IRI pattern is `https://onto.example/sub/{{subdomain}}/{{prefix}}/`.
- `owl:imports` lists the version IRIs of the primary and secondary parents.
- The manifest declares `kind: subdomain`, `subdomain_kind`, `depth`, `primary_domain`, and `parents` (Appendix E).
- Every new class is a subclass of a parent class. Every new property is a subproperty of a parent property or of an RTV type.

### 16.6 Provider binding module: the line of sight to data providers

Canonical ontologies define enterprise meaning and stay independent of any source system. A sub-domain ontology defines the scope that connects canonical meaning to data providers. A provider binding module describes tools and mappings for one or more approved sub-domain scopes.

The proposed repository layout stores product- or service-specific provider binding modules under the product-domain folder that uses the service. This is a storage grouping only. It does not make a product-domain view an ontology or change the binding scope. The registry records the product-domain location and each tool descriptor's sub-domain scope or scopes. The data provider owns the binding content. Product and service owners manage their views and integration context.

The provider binding module holds:

- the tool descriptors (Section 11);
- the payload mappings;
- the provider profiles (constraint rules owned by the provider);
- the system-of-record claims for the sub-domain scope;
- the output variants of the tools, stored in the `response-shapes/` folder of the binding (Section 11.8).

```mermaid
flowchart LR
  CAN["Canonical ontology<br/>acct Account<br/>provider-neutral"] --> MGD["Sub-domain<br/>mgd Managed Accounts"]
  CAN --> SDB["Sub-domain<br/>sdb Self-Directed Brokerage"]
  MGD --> PD["Product-domain view<br/>product or service"]
  SDB --> PD
  PD --> PB1["Provider binding module mgdt<br/>stored in product domain;<br/>bound to MGD"]
  PD --> PB2["Provider binding module sdbt<br/>stored in product domain;<br/>bound to SDB"]
  PB1 --> T1["Managed account platform<br/>MCP server or API"]
  PB2 --> T2["Brokerage accounts<br/>MCP server or API"]
```

**REQ-LOS-1.** Every tool descriptor SHALL bind its inputs and outputs to terms of one or more sub-domain ontologies. Inherited canonical terms are used through the sub-domain.

**REQ-LOS-2.** Every payload mapping and provider profile SHALL target sub-domain terms.

**REQ-LOS-3.** Every system-of-record claim SHALL state the sub-domain scope it applies to.

**REQ-LOS-4.** Canonical Entity Schemas and Rule Schemas SHALL NOT reference tools, APIs, source systems, or source field names.

**REQ-LOS-5.** A canonical term reaches Release maturity only if at least one sub-domain that uses it has a tool that provides it, and the recorded samples of that tool pass the ontology and data conformance check V-40. Otherwise the owner records why no tool is needed.

**REQ-LOS-6.** Each tool SHALL have recorded sample payloads with synthetic values. Check V-40 runs them through the payload mapping. It confirms that every predicate and class is declared and published, that each literal has the datatype of its range, that each functional property has one value, and that domain and range hold under RDFS inference. Research on ontology checks found that most false alarms come from disagreement between the ontology and the data.

**Runtime effect.** The runtime resolves the sub-domain scope of a question and selects only the tools bound to that scope (Section 11.6). A product-domain view may help select the relevant published terms and sub-domain scopes. It does not replace scope resolution. A question at canonical scope fans out to the tools of every sub-domain that covers the scope. The runtime combines the results by the system-of-record precedence of each sub-domain.

For decision D-14, the registry records the product-domain location of each provider binding and the approved sub-domain scopes of each tool descriptor. The binding has its own IRI space (D-25, REQ-NS-6). The storage location does not change the module IRI, the `tlv:boundToSubdomain` values, or data-provider ownership.

**Provider binding module template**

```text
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix tlv:  <https://onto.example/std/tlv/> .
@prefix ent:  <https://onto.example/std/ent/> .
@prefix {{prefix}}:  <https://onto.example/sub/{{subdomain}}/{{prefix}}/> .
@prefix {{prefix}}t: <https://onto.example/bind/{{provider}}/{{binding}}/> .

<https://onto.example/bind/{{provider}}/{{binding}}/> a owl:Ontology ;
  owl:versionIRI <https://onto.example/bind/{{provider}}/{{binding}}/{{version}}/> ;
  owl:imports <https://onto.example/sub/{{subdomain}}/{{prefix}}/{{subVersion}}/> ,
              <https://onto.example/std/tlv/{{tlvVersion}}/> .

# One block per tool. Instruction: one descriptor per MCP tool or API operation.
{{prefix}}t:{{ToolName}} a tlv:DataSourceTool ;
  skos:prefLabel "{{tool label}}"@en ;
  skos:definition "{{what the tool returns, for which scope}}"@en ;
  tlv:toolName "{{ToolName}}" ;
  tlv:toolVersion "{{contract version}}" ;
  tlv:boundToSubdomain <https://onto.example/sub/{{subdomain}}/{{prefix}}/> ;
  tlv:providesInstancesOf {{prefix}}:{{Class1}} , {{prefix}}:{{Class2}} ;
  tlv:providesProperty {{prefix}}:{{property1}} , {{prefix}}:{{property2}} ;
  tlv:hasInput [ a tlv:ToolInput ;
                 tlv:inputName "{{parameter}}" ;
                 tlv:inputBoundTo {{prefix}}:{{identifierProperty}} ;
                 tlv:inputSource tlv:{{SessionContext|PriorToolOutput|QuestionSlotSource|AsOfTime}} ;
                 tlv:isRequired true ] ;
  tlv:hasInvocation [ a tlv:{{McpInvocation|HttpInvocation}} ;
                      {{invocation properties, Table 11-1}} ] ;
  tlv:hasPayloadMapping [ a tlv:PayloadMapping ;
                          tlv:mappingLanguage "{{PH-15}}" ;
                          tlv:mappingLocation "{{path in this module}}"^^xsd:anyURI ] ;
  tlv:supportsAsOf {{true|false}} ;
  tlv:authorizationScope "{{PH-11 scope}}" ;
  tlv:schemaDigest "{{sha256 digest of the approved tool definition}}" ;
  ent:owner <{{data provider IRI}}> ;
  ent:maturity ent:Provisional .
```

### 16.7 Product-domain view module

A product-domain view selects the published canonical and sub-domain terms that one product or service uses (D-14). It is not an ontology. It adds no axiom and owns no meaning. Intent navigation profiles refer to it (Section 14.7).

A product-domain view module has two files:

- `manifest.yaml`: the product owner, the canonical and sub-domain modules that the view uses, and their versions;
- `view.ttl` (optional): the terms and scopes that the view selects. It uses only the `nav:` annotation properties `nav:includesTerm` and `nav:includesScope`.

```text
@prefix nav: <https://onto.example/tax/nav/> .
@prefix ent: <https://onto.example/std/ent/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

<https://onto.example/product/{{product-domain}}/view/> a nav:ProductView ;
  skos:prefLabel "{{product or service name}}"@en ;
  nav:includesScope <https://onto.example/sub/{{subdomain}}/{{prefix}}/> ;
  nav:includesTerm <{{published class or property IRI}}> ;
  ent:owner <{{product owner IRI}}> ;
  ent:maturity ent:Provisional .
```

**REQ-PV-1.** A product-domain view SHALL use the IRI pattern of Table 5-1. It SHALL refer only to published terms and approved sub-domain scopes.

**REQ-PV-2.** A product-domain view SHALL NOT contain an OWL axiom, a class or property declaration, a rule, or a tool descriptor. A SHACL shape of the `nav:` vocabulary checks this (check V-02 runs the shape).

**REQ-PV-3.** The graph loader loads a product-domain view into the `view` graph kind, not into a `tbox` graph (Governance and Tooling Specification, Appendix F.2).

## 17. Rule catalog template

### 17.1 Content

The rule catalog of a domain or sub-domain holds:

- business rule instances: RDF individuals of the domain's rule types;
- reasoning hint instances: RDF individuals of the domain's hint types;
- parameters, authorities, decision tables, formulas, and test cases;
- executables: generated (not committed) and linked (committed, with hashes).

**REQ-RI-1.** Every rule instance SHALL conform to its rule template.

**REQ-RI-2.** Every business rule instance SHALL have an owner, an authority, an effective period, test cases, and at least one executable.

**REQ-RI-3.** Every reasoning hint instance SHALL have an owner, at least one retrieval route, and at least one retrieval test (a question and the expectation that the hint is retrieved or not retrieved).

**REQ-RI-4.** Rule instances MAY be at canonical level (enterprise-wide) or at sub-domain level. A sub-domain rule instance applies only in its sub-domain scope.

### 17.2 Maturity and effectiveness

| Dimension | Values | Controls |
|---|---|---|
| Maturity | Proposed, Draft, In review, Provisional, Release, Deprecated, Retired | Whether consumers may use the rule |
| Effectiveness | `crv:effectiveFrom`, `crv:effectiveTo` | Which rule version applies to a question with a given as-of time |

### 17.3 Executables

| Rule kind | Executable | GENERATED when | LINKED when |
|---|---|---|---|
| Constraint | SHACL shape | Always for core constraints | SPARQL-based constraints that need hand-written queries |
| Derivation | Formula contract | The formula is an expression over inputs and parameters | The algorithm is complex. The linked code passes the rule's test cases. |
| Decision | DMN decision table | One decision table | A decision model with several tables |
| State transition | Transition table | Always | none |
| Policy | Policy decision point code, ODRL | none | Always |
| Reasoning hints | none | Hints are data. The runtime interprets them. | none |

**REQ-EX-1.** A GENERATED artifact SHALL NOT be edited by hand. It records the generator version and the rule instance version.

**REQ-EX-2.** A LINKED artifact SHALL carry the IRI and version of its rule instance. The rule instance records the artifact's content hash.

### 17.4 Rule catalog template

```text
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix crv:  <https://onto.example/std/crv/> .
@prefix ent:  <https://onto.example/std/ent/> .
@prefix {{prefix}}:   <{{Entity Schema IRI}}> .
@prefix {{prefix}}r:  <{{Rule Schema IRI}}> .
@prefix {{prefix}}ri: <https://onto.example/rules/{{domain-or-subdomain}}/> .

# Derivation rule instance.
{{prefix}}ri:{{RuleName}}-v{{n}} a {{prefix}}r:{{RuleType}} ;
  skos:prefLabel "{{label}}"@en ;
  crv:ruleText "{{the rule in plain language}}"@en ;
  crv:authority {{prefix}}ri:{{AuthorityName}} ;
  crv:effectiveFrom "{{yyyy-mm-dd}}"^^xsd:date ;
  crv:governsProperty {{prefix}}:{{property}} ;
  crv:hasInputBinding [ crv:inputName "{{name}}" ; crv:boundTo {{prefix}}:{{property}} ;
                        crv:bindingScope crv:{{SubjectScope|LinkedScope|NeighborhoodScope}} ] ,
                      [ crv:inputName "{{name}}" ; crv:bindingScope crv:QuestionSlotScope ;
                        crv:fromSlot {{prefix}}r:{{slot}} ] ,
                      [ crv:inputName "{{name}}" ; crv:bindingScope crv:ParameterScope ;
                        crv:fromParameter {{prefix}}ri:{{ParameterName}} ] ;
  crv:hasFormula [ a crv:Formula ;
                   crv:applicabilityCondition "{{condition or omit}}" ;
                   crv:hasOutputs ( [ crv:outputName "{{out1}}" ; crv:expression "{{expression}}" ] ) ] ;
  crv:answerTemplate "{{sentence with {names}}}"@en ;
  crv:implementedBy {{prefix}}ri:{{RuleName}}-v{{n}}-contract ;
  crv:hasTestCase {{prefix}}ri:{{RuleName}}-v{{n}}-tc1 ;
  ent:owner <{{business rule owner IRI}}> ;
  ent:maturity ent:Provisional .

# Parameter.
{{prefix}}ri:{{ParameterName}} a crv:Parameter ;
  crv:parameterName "{{name}}" ;
  crv:value "{{value}}"^^xsd:{{datatype}} ;
  crv:unit "{{unit}}" ;
  crv:authority {{prefix}}ri:{{AuthorityName}} .

# Reasoning hint instance.
{{prefix}}ri:{{HintName}} a {{prefix}}r:{{HintType}} ;
  skos:prefLabel "{{label}}"@en ;
  crv:ruleText "{{guidance in plain language}}"@en ;
  crv:retrievalCue "{{cue}}"@en ;
  ent:owner <{{domain steward IRI}}> ;
  ent:maturity ent:Provisional .
```

---

# Part F – Worked example

## 18. Worked example: household wealth planning

### 18.1 Source and purpose

The household wealth-planning demonstration has three files:

| Demonstration file | Content |
|---|---|
| Domain schema | Household, roles, accounts, holdings, plan, goals, tax facts, and three data source tools (`CustomerProfile`, `WealthPlanning`, `AccountData`) |
| Rules schema | The rule vocabulary: knowledge rule kinds, formula operands, operand scopes, question slots, value kinds, retrieval routes |
| Rules instances | Policy rules, pipeline rules, answer guidelines, context gaps, an expansion rule, fact summaries, a question slot, and seven formulas |

This section expresses the demonstration in the enterprise structure. It shows each pattern of Parts B to E with real content. The content is not approved enterprise content. The domain teams own the real content. Tax values come from the demonstration. They are examples, not enterprise rules.

**Test namespace.** The worked example is the test fixture of work package WP-O8. Its IRIs are in the reserved test namespace `https://onto.example/test/` (D-23, REQ-NS-5). Its module manifests have module prefixes that start with `t-` and have `test_only: true` (Appendix E). The prefix labels inside the Turtle examples (`hh`, `acct`, and others) are local to each file and are not registered prefixes. The checks V-39 and GL-17 stop fixture content from entering a release.

### 18.2 Target structure

```mermaid
flowchart TB
  subgraph STD["Standards layer"]
    CORE["core: Household, Person, PartyInRole,<br/>Account, AccountHolder, Position, Objective"]
    RTV["rtv"]
    CRV["crv"]
    TLV["tlv"]
  end
  subgraph CANON["Canonical ontologies"]
    HH["hh Household and Relationship<br/>HouseholdRole, HouseholdMember"]
    ACCT["acct Account<br/>InvestmentAccount, CustomerAccountHolder"]
    HLD["hld Holdings<br/>Holding"]
    TAX["tax / taxr Tax<br/>tax facts, tax rule types"]
    FPL["fpl / fplr Financial Planning<br/>WealthPlan, FinancialGoal, planning roles,<br/>planning rule types"]
  end
  subgraph HUB["Taxonomy hub - reference schemes"]
    TT["Tax treatment"]
    EM["Engagement model"]
    HT["Holding term"]
  end
  subgraph SUBD["Sub-domain hwp - Household Wealth Planning<br/>FINER_SUBJECT_AREA, primary: Advice and Planning"]
    HWP["hwp Entity Schema: imports parents"]
    HWPR["hwpr Rule Schema: hint types, question slot"]
    HWPT["hwpt Provider binding: 3 tool descriptors"]
  end
  subgraph CATS["Rule catalogs"]
    TAXRI["taxri: tax rule instances"]
    FPLRI["fplri: planning rule instances"]
    HWPRI["hwpri: reasoning hints"]
  end
  CORE --> HH
  CORE --> ACCT
  CORE --> HLD
  CORE --> FPL
  ACCT --> TAX
  FPL --> HWP
  HH --> HWP
  ACCT --> HWP
  HLD --> HWP
  TAX --> HWP
  HWP --> HWPR
  HWP --> HWPT
  TLV --> HWPT
  CRV --> TAX
  CRV --> FPL
  TAX -->|types| TAXRI
  FPL -->|types| FPLRI
  HWPR -->|types| HWPRI
  ACCT -.->|rt:classifiedAs| TT
  ACCT -.->|rt:classifiedAs| EM
  TAXRI -.->|outcomes| HT
```

### 18.3 Term mapping

**Table 18-1. Where each demonstration term goes**

| Demonstration term | Enterprise term | Module | Change and reason |
|---|---|---|---|
| `Household` | `core:Household` | core | Core concept, used by many domains |
| `HouseholdRole`, `HouseholdMember` | `hh:HouseholdRole`, `hh:HouseholdMember` | hh | Party-in-role pattern |
| `WealthPlanningParticipant`, `WealthPlanningLead` | `fpl:WealthPlanningParticipant`, `fpl:WealthPlanningLead` | fpl | Planning roles belong to the planning domain. They specialize the published `hh:HouseholdRole`. |
| `hasHouseholdRole`, `roleAppliesWithinHousehold` | same names in `hh` | hh | Subproperties of `rt:isContextFor` and `rt:appliesWithin` |
| `hasPlanningParticipant`, `hasPlanningLead` | same names in `fpl` | fpl | Subproperties of `hh:hasHouseholdRole` |
| `spouseOf` | `hh:spouseOf` | hh | Subproperty of `rt:hasRelationshipWith` |
| `cmns-rlcmp:isPlayedBy` | `rt:isPlayedBy` | rtv | REQ-FIBO-3. The alignment module states the equivalence. |
| `fibo-fnd-aap-ppl:Person`, `hasPersonName` | `core:Person`, `core:hasPersonName` | core | ADOPT |
| `fibo-fbc-pas-caa:InvestmentAccount` | `acct:InvestmentAccount` | acct | ALIGN |
| `fibo-fbc-pas-caa:CustomerAccountHolder` | `acct:CustomerAccountHolder` | acct | ALIGN |
| `appliesToAccount` | `acct:appliesToAccount` | acct | Subproperty of `rt:appliesWithin` |
| `InvestmentEngagementModel` and its three subclasses | concepts in the engagement model reference scheme; property `acct:hasEngagementModel` | hub, acct | The demonstration says it is a classification, not a type. Pattern: classification (Section 13.1). |
| `TaxBucket` and its three individuals | concepts in the tax treatment reference scheme; property `acct:hasTaxTreatment` | hub, acct | Classification pattern |
| `accountCategory` (account registration) | `acct:hasRegistrationType` to a reference scheme | acct, hub | Classification pattern |
| `institutionName`, `balance` | `acct:institutionName`, `acct:balance` | acct | `ent:unit "USD"` on `acct:balance` |
| `rothContributionBasis`, `iraNondeductibleBasis` | `tax:rothContributionBasis`, `tax:iraNondeductibleBasis` | tax | Tax facts of an account |
| `filingStatus`, `taxYear`, rates | `tax:filingStatus` (to a reference scheme), `tax:taxYear`, `tax:marginalOrdinaryRate`, `tax:longTermCapitalGainsRate`, `tax:netInvestmentIncomeTaxRate` | tax | Tax facts of a household. Rates are fractions. |
| `Holding`, `hasHolding`, `heldIn`, `holdingName`, `marketValue`, `costBasis`, `acquiredOn` | same names in `hld` | hld | `hld:Holding` is a subclass of `core:Position` |
| `WealthPlan`, `FinancialGoal`, `hasWealthPlan`, `includesAccount`, `fundsGoal`, plan and goal attributes | same names in `fpl` | fpl | `fundsGoal` is a subproperty of `rt:supports` |
| `goalHealth` (string) | `fpl:hasGoalHealth` to a reference scheme `{{PH-12}}` | fpl, hub | Classification pattern |
| `totalNetWorth` | `fplri:HouseholdNetWorth-v1` derivation rule | fpl rule catalog | A calculated value is a derivation rule, not a stored fact |
| `asOfDate` | `core:asOfDate` | core | Used by many formulas in neighborhood scope |
| `dateOfBirth` | `core:dateOfBirth` | core | Literal date; difference with FIBO recorded (Section 8.4) |
| `DataSourceTool` and its properties | `tlv:DataSourceTool` and TLV properties | tlv | Generalized (Section 11) |
| The three tool individuals | `hwpt:CustomerProfile`, `hwpt:WealthPlanning`, `hwpt:AccountData` | hwpt | Bound to the sub-domain `hwp` |
| `KnowledgeRule` vocabulary | `crv:KnowledgeRule` and its branches | crv | Section 10 |

### 18.4 Entity Schema excerpts

```turtle
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix core: <https://onto.example/std/core/> .
@prefix rt:   <https://onto.example/std/rtv/> .
@prefix ent:  <https://onto.example/std/ent/> .
@prefix hh:   <https://onto.example/test/dom/party/hh/> .
@prefix acct: <https://onto.example/test/dom/account/acct/> .
@prefix hld:  <https://onto.example/test/dom/holdings/hld/> .
@prefix tax:  <https://onto.example/test/dom/tax/tax/> .
@prefix fpl:  <https://onto.example/test/dom/planning/fpl/> .

# hh - Household and Relationship (canonical)
hh:HouseholdRole a owl:Class ;
  rdfs:subClassOf core:PartyInRole ,
    [ a owl:Restriction ; owl:onProperty rt:isPlayedBy ; owl:someValuesFrom core:Person ] ,
    [ a owl:Restriction ; owl:onProperty hh:roleAppliesWithinHousehold ; owl:someValuesFrom core:Household ] ;
  skos:prefLabel "household role"@en ;
  skos:definition "A party in role that a person plays within one specific household."@en ;
  ent:visibility ent:Published .

hh:HouseholdMember a owl:Class ;
  rdfs:subClassOf hh:HouseholdRole ;
  skos:prefLabel "household member"@en .

hh:roleAppliesWithinHousehold a owl:ObjectProperty ;
  rdfs:subPropertyOf rt:appliesWithin ;
  rdfs:domain hh:HouseholdRole ;
  rdfs:range core:Household .

hh:hasHouseholdRole a owl:ObjectProperty ;
  rdfs:subPropertyOf rt:isContextFor ;
  rdfs:domain core:Household ;
  rdfs:range hh:HouseholdRole .

hh:spouseOf a owl:ObjectProperty ;
  rdfs:subPropertyOf rt:hasRelationshipWith ;
  rdfs:domain core:Person ;
  rdfs:range core:Person .

hh:householdId a owl:DatatypeProperty ;
  rdfs:domain core:Household ;
  rdfs:range xsd:string ;
  skos:scopeNote "Simplified identifier value for the worked example. The canonical schema applies the identifier pattern."@en .

# acct - Account (canonical)
acct:InvestmentAccount a owl:Class ;
  rdfs:subClassOf core:Account ;
  skos:prefLabel "investment account"@en ;
  ent:visibility ent:Published .

acct:CustomerAccountHolder a owl:Class ;
  rdfs:subClassOf core:AccountHolder ;
  skos:prefLabel "customer account holder"@en .

acct:appliesToAccount a owl:ObjectProperty ;
  rdfs:subPropertyOf rt:appliesWithin ;
  rdfs:domain acct:CustomerAccountHolder ;
  rdfs:range acct:InvestmentAccount .

acct:hasTaxTreatment a owl:ObjectProperty ;
  rdfs:subPropertyOf rt:classifiedAs ;
  rdfs:domain acct:InvestmentAccount ;
  skos:scopeNote "The tax wrapper of the account. Values come from the tax treatment reference scheme. Not the account registration."@en .

acct:hasEngagementModel a owl:ObjectProperty ;
  rdfs:subPropertyOf rt:classifiedAs ;
  rdfs:domain acct:InvestmentAccount ;
  skos:scopeNote "A classification of the investment-service arrangement of an account, not a type of person."@en .

acct:balance a owl:DatatypeProperty ;
  rdfs:domain acct:InvestmentAccount ;
  rdfs:range xsd:decimal ;
  ent:unit "USD" ;
  ent:dataClassification ent:ClientConfidential .

# hld - Holdings (canonical)
hld:Holding a owl:Class ;
  rdfs:subClassOf core:Position ;
  skos:definition "A position inside exactly one investment account."@en .

hld:heldIn a owl:ObjectProperty ;
  rdfs:subPropertyOf rt:isPartOf ;
  rdfs:domain hld:Holding ;
  rdfs:range acct:InvestmentAccount .

hld:costBasis a owl:DatatypeProperty ;
  rdfs:domain hld:Holding ;
  rdfs:range xsd:decimal ;
  ent:unit "USD" ;
  skos:scopeNote "Lot cost basis for a taxable holding. Not the tax basis of a Roth or traditional IRA."@en .

# tax - Tax (canonical)
tax:rothContributionBasis a owl:DatatypeProperty ;
  rdfs:domain acct:InvestmentAccount ;
  rdfs:range xsd:decimal ;
  ent:unit "USD" .

tax:longTermCapitalGainsRate a owl:DatatypeProperty ;
  rdfs:domain core:Household ;
  rdfs:range xsd:decimal ;
  ent:unit "fraction" .

# fpl - Financial Planning (canonical)
fpl:WealthPlan a owl:Class ;
  rdfs:subClassOf core:Agreement ;
  skos:definition "An agreed policy for the accounts of one household. The plan does not hold or manage the accounts."@en ;
  skos:scopeNote "The core parent class is to be confirmed by the domain owner. Do not confuse with a retirement plan of the Plan and Benefit domain."@en ;
  ent:maturity ent:Provisional .

fpl:FinancialGoal a owl:Class ;
  rdfs:subClassOf core:Objective .

fpl:WealthPlanningParticipant a owl:Class ;
  rdfs:subClassOf hh:HouseholdRole .

fpl:WealthPlanningLead a owl:Class ;
  rdfs:subClassOf fpl:WealthPlanningParticipant ;
  skos:scopeNote "This role does not give account ownership, trading authority, fiduciary authority, or investment discretion."@en .

fpl:hasPlanningParticipant a owl:ObjectProperty ;
  rdfs:subPropertyOf hh:hasHouseholdRole ;
  rdfs:range fpl:WealthPlanningParticipant .

fpl:hasPlanningLead a owl:ObjectProperty ;
  rdfs:subPropertyOf fpl:hasPlanningParticipant ;
  rdfs:range fpl:WealthPlanningLead .

fpl:includesAccount a owl:ObjectProperty ;
  rdfs:subPropertyOf rt:refersTo ;
  rdfs:domain fpl:WealthPlan ;
  rdfs:range acct:InvestmentAccount .

fpl:fundsGoal a owl:ObjectProperty ;
  rdfs:subPropertyOf rt:supports ;
  rdfs:range fpl:FinancialGoal ;
  skos:scopeNote "The subject is an investment account or a holding. A constraint rule checks the subject (Section 9.3, REQ-PROF-4)."@en .

fpl:targetAmount a owl:DatatypeProperty ;
  rdfs:domain fpl:FinancialGoal ;
  rdfs:range xsd:decimal ;
  ent:unit "USD" .
```

The excerpt leaves out the annotations `ent:owner`, `ent:maturity`, and `ent:classifiedUnder` to save space. Real modules have them on every term (V-02).

The main parts above are in OWL 2 EL. The inverse, symmetric, and functional characteristics are in the characteristics parts of `hh` and `hld` (Section 9.3):

```turtle
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix hh:  <https://onto.example/test/dom/party/hh/> .
@prefix hld: <https://onto.example/test/dom/holdings/hld/> .

# hh-characteristics.ttl
<https://onto.example/test/dom/party/hh/characteristics/> a owl:Ontology .
hh:hasHouseholdRole owl:inverseOf hh:roleAppliesWithinHousehold .
hh:spouseOf a owl:SymmetricProperty .

# hld-characteristics.ttl
<https://onto.example/test/dom/holdings/hld/characteristics/> a owl:Ontology .
hld:heldIn a owl:FunctionalProperty ; owl:inverseOf hld:hasHolding .
```

The example shows the two files in one block. In the repository they are two files, each next to its main part.

The sub-domain `hwp` imports `fpl`, `hh`, `acct`, `hld`, and `tax`. Its Entity Schema adds no class in this example. It exists to give the planning use case one scope for its tools, slots, and hints.

### 18.5 Provider binding module: tool descriptors

The demonstration ordered its tools with `selectionOrder` 1, 2, 3. The enterprise version states the input of each tool. The order then follows from the dependencies: the planning tool needs the household identifier, and the account tool needs the account identifiers that the plan lists. `tlv:selectionOrder` stays as a tie-breaker.

```turtle
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix core: <https://onto.example/std/core/> .
@prefix rt:   <https://onto.example/std/rtv/> .
@prefix tlv:  <https://onto.example/std/tlv/> .
@prefix ent:  <https://onto.example/std/ent/> .
@prefix hh:   <https://onto.example/test/dom/party/hh/> .
@prefix acct: <https://onto.example/test/dom/account/acct/> .
@prefix hld:  <https://onto.example/test/dom/holdings/hld/> .
@prefix tax:  <https://onto.example/test/dom/tax/tax/> .
@prefix fpl:  <https://onto.example/test/dom/planning/fpl/> .
@prefix hwpt: <https://onto.example/test/bind/example-provider/household-planning/> .

hwpt:CustomerProfile a tlv:DataSourceTool ;
  skos:prefLabel "customer profile tool"@en ;
  skos:definition "A tool that returns the household, its persons, their household roles, and the household tax facts."@en ;
  tlv:toolName "CustomerProfile" ;
  tlv:toolVersion "1.0" ;
  tlv:boundToSubdomain <https://onto.example/test/sub/household-wealth-planning/hwp/> ;
  tlv:providesInstancesOf core:Household , core:Person , hh:HouseholdRole ;
  tlv:providesProperty hh:householdId , core:hasPersonName , core:dateOfBirth , core:asOfDate ,
    hh:hasHouseholdRole , hh:roleAppliesWithinHousehold , rt:isPlayedBy , hh:spouseOf ,
    fpl:hasPlanningParticipant , fpl:hasPlanningLead ,
    tax:filingStatus , tax:marginalOrdinaryRate , tax:longTermCapitalGainsRate , tax:netInvestmentIncomeTaxRate ;
  tlv:hasInput [ a tlv:ToolInput ;
                 tlv:inputName "householdId" ;
                 tlv:inputBoundTo hh:householdId ;
                 tlv:inputSource tlv:SessionContext ;
                 tlv:isRequired true ] ,
               [ a tlv:ToolInput ;
                 tlv:inputName "asOf" ;
                 tlv:inputSource tlv:AsOfTime ;
                 tlv:isRequired false ] ;
  tlv:hasInvocation [ a tlv:HttpInvocation ;
                      tlv:httpMethod "GET" ;
                      tlv:endpointPath "https://api.example/tools/customer-profile"^^xsd:anyURI ] ;
  tlv:hasPayloadMapping [ a tlv:PayloadMapping ;
                          tlv:mappingLanguage "RML" ;
                          tlv:mappingLocation "mappings/customer-profile.rml.ttl"^^xsd:anyURI ] ;
  tlv:selectionOrder 1 ;
  tlv:supportsAsOf true ;
  tlv:authorizationScope "example.household.read" ;
  tlv:schemaDigest "sha256:0000000000000000000000000000000000000000000000000000000000000000" ;  # example only
  ent:maturity ent:Provisional .

hwpt:WealthPlanning a tlv:DataSourceTool ;
  skos:prefLabel "wealth planning tool"@en ;
  skos:definition "A tool that returns the wealth plan of a household, its goals, and which accounts fund which goals."@en ;
  tlv:toolName "WealthPlanning" ;
  tlv:toolVersion "1.0" ;
  tlv:boundToSubdomain <https://onto.example/test/sub/household-wealth-planning/hwp/> ;
  tlv:providesInstancesOf fpl:WealthPlan , fpl:FinancialGoal ;
  tlv:providesProperty fpl:hasWealthPlan , fpl:includesAccount , acct:accountId , fpl:fundsGoal , fpl:planName ,
    fpl:rebalancingFrequency , fpl:goalName , fpl:targetAmount , fpl:targetDate , fpl:spendingEndDate ;
  tlv:hasInput [ a tlv:ToolInput ;
                 tlv:inputName "householdId" ;
                 tlv:inputBoundTo hh:householdId ;
                 tlv:inputSource tlv:PriorToolOutput ;
                 tlv:isRequired true ] ;
  tlv:hasInvocation [ a tlv:HttpInvocation ;
                      tlv:httpMethod "GET" ;
                      tlv:endpointPath "https://api.example/tools/wealth-planning"^^xsd:anyURI ] ;
  tlv:hasPayloadMapping [ a tlv:PayloadMapping ;
                          tlv:mappingLanguage "RML" ;
                          tlv:mappingLocation "mappings/wealth-planning.rml.ttl"^^xsd:anyURI ] ;
  tlv:selectionOrder 2 ;
  tlv:supportsAsOf true ;
  tlv:authorizationScope "example.plan.read" ;
  tlv:schemaDigest "sha256:0000000000000000000000000000000000000000000000000000000000000000" ;  # example only
  ent:maturity ent:Provisional .

hwpt:AccountData a tlv:DataSourceTool ;
  skos:prefLabel "account data tool"@en ;
  skos:definition "A tool that returns investment accounts, their holders, holdings, tax treatment, and tax facts."@en ;
  tlv:toolName "AccountData" ;
  tlv:toolVersion "1.0" ;
  tlv:boundToSubdomain <https://onto.example/test/sub/household-wealth-planning/hwp/> ;
  tlv:providesInstancesOf acct:InvestmentAccount , acct:CustomerAccountHolder , hld:Holding ;
  tlv:providesProperty acct:accountId , acct:institutionName , acct:balance , acct:hasTaxTreatment ,
    acct:hasEngagementModel , acct:hasRegistrationType , acct:appliesToAccount ,
    acct:hasPrimaryAccountHolder , acct:hasSecondaryAccountHolder ,
    tax:rothContributionBasis , tax:iraNondeductibleBasis ,
    hld:hasHolding , hld:heldIn , hld:holdingName , hld:marketValue , hld:costBasis , hld:acquiredOn ;
  tlv:hasInput [ a tlv:ToolInput ;
                 tlv:inputName "accountIds" ;
                 tlv:inputBoundTo acct:accountId ;
                 tlv:inputSource tlv:PriorToolOutput ;
                 tlv:isRequired true ] ;
  tlv:hasInvocation [ a tlv:McpInvocation ;
                      tlv:mcpServer "https://mcp.example/accounts"^^xsd:anyURI ;
                      tlv:mcpToolName "get_account_data" ] ;
  tlv:hasPayloadMapping [ a tlv:PayloadMapping ;
                          tlv:mappingLanguage "RML" ;
                          tlv:mappingLocation "mappings/account-data.rml.ttl"^^xsd:anyURI ] ;
  tlv:selectionOrder 3 ;
  tlv:supportsAsOf true ;
  tlv:authorizationScope "example.account.read" ;
  tlv:schemaDigest "sha256:0000000000000000000000000000000000000000000000000000000000000000" ;  # example only
  ent:maturity ent:Provisional .
```

The endpoint, server, scope, and digest values are examples. The data provider supplies the real values. The fixture computes the digest of each recorded tool definition and stores it in the descriptor. The account identifiers come from the plan. The planning tool provides `acct:accountId` for each account that the plan includes. Its payload mapping mints the account IRIs by the instance IRI policy (REQ-TLV-5). The account tool takes these values as its input. Two tools in the same scope now provide `acct:accountId`, so the binding has a system-of-record claim (REQ-TLV-7). The account tool has precedence:

```turtle
@prefix tlv:  <https://onto.example/std/tlv/> .
@prefix ent:  <https://onto.example/std/ent/> .
@prefix acct: <https://onto.example/test/dom/account/acct/> .
@prefix hwpt: <https://onto.example/test/bind/example-provider/household-planning/> .

hwpt:AccountIdClaim a tlv:SystemOfRecordClaim ;
  tlv:claimsProperty acct:accountId ;
  tlv:claimScope <https://onto.example/test/sub/household-wealth-planning/hwp/> ;
  tlv:primarySource hwpt:AccountData ;
  tlv:secondarySource hwpt:WealthPlanning ;
  ent:owner <https://onto.example/test/party/account-domain-owner> ;
  ent:maturity ent:Provisional .
```

**Tool dependency graph**

```mermaid
flowchart LR
  S["Session context:<br/>household identifier"] --> CP["CustomerProfile"]
  CP -->|hh:householdId| WP["WealthPlanning"]
  WP -->|acct:accountId through fpl:includesAccount| AD["AccountData"]
  ASOF["As-of time"] --> CP
  ASOF --> WP
  ASOF --> AD
```

### 18.6 Business rules

The demonstration has five "policy rules" and seven formulas. In the enterprise structure, each policy rule and its formulas become business rules of the matching CRV kind (Section 10.3).

**Table 18-2. Business rule mapping**

| Demonstration individual | Enterprise rule type | CRV kind | Rule instance | Notes |
|---|---|---|---|---|
| `rule_taxable_sale` with formula `taxable-lot` | `taxr:TaxableSaleTaxRule` | Derivation | `taxri:TaxableLotSale-v1` | Policy text becomes `crv:ruleText`. |
| `rule_holding_period` with formula `holding-period` | `taxr:HoldingDaysRule` and `taxr:HoldingTermRule` | Derivation and Decision | `taxri:HoldingDays-v1`, `taxri:HoldingTerm-v1` | The threshold of 365 days becomes a parameter. The term (long or short) becomes a decision with outcomes from a reference scheme. |
| `rule_roth_basis` with formulas `roth-earnings` and `roth-basis-withdrawal` | `taxr:RothEarningsRule`, `taxr:RothBasisWithdrawalRule` | Derivation | `taxri:RothEarnings-v1`, `taxri:RothBasisWithdrawal-v1` | One policy, two derivations with the same authority |
| `rule_traditional_ira` with formula `traditional-pretax` | `taxr:TraditionalPretaxDistributionRule` | Derivation | `taxri:TraditionalPretax-v1` | Applicability condition: nondeductible basis is zero |
| `rule_early_distribution` with formula `age` | `taxr:EarlyDistributionAgeRule` and `taxr:EarlyDistributionApplicabilityRule` | Derivation and Decision | `taxri:EarlyDistributionAge-v1`, `taxri:EarlyDistributionApplies-v1` | The age-59.5 offset (714 months) becomes a parameter. The amount stays a context gap. |
| formula `shortfall` | `fplr:GoalShortfallRule` | Derivation | `fplri:GoalShortfall-v1` | Linked scope through `fpl:fundsGoal` |
| attribute `totalNetWorth` | `fplr:HouseholdNetWorthRule` | Derivation | `fplri:HouseholdNetWorth-v1` | Was a stored attribute. It is calculated. |
| comment on `fundsGoal` ("do not assert both for the same dollars") | `fplr:FundsGoalExclusivityConstraint` | Constraint | `fplri:FundsGoalExclusivity-v1` | Generated SHACL: an account and a holding in that account do not both fund a goal. |

**Rule instances: taxable lot sale, Roth basis withdrawal, holding period, goal shortfall**

```turtle
@prefix xsd:   <http://www.w3.org/2001/XMLSchema#> .
@prefix skos:  <http://www.w3.org/2004/02/skos/core#> .
@prefix crv:   <https://onto.example/std/crv/> .
@prefix ent:   <https://onto.example/std/ent/> .
@prefix core:  <https://onto.example/std/core/> .
@prefix acct:  <https://onto.example/test/dom/account/acct/> .
@prefix hld:   <https://onto.example/test/dom/holdings/hld/> .
@prefix tax:   <https://onto.example/test/dom/tax/tax/> .
@prefix taxr:  <https://onto.example/test/dom/tax/taxr/> .
@prefix taxri: <https://onto.example/test/rules/tax/> .
@prefix fpl:   <https://onto.example/test/dom/planning/fpl/> .
@prefix fplr:  <https://onto.example/test/dom/planning/fplr/> .
@prefix fplri: <https://onto.example/test/rules/planning/> .
@prefix hwpr:  <https://onto.example/test/sub/household-wealth-planning/hwpr/> .
@prefix htrm:  <https://onto.example/test/tax/holding-term/> .

taxri:IncomeTaxAuthority a crv:Authority ;
  crv:authorityKind "regulation" ;
  crv:citation "Example only. The tax rule owner supplies the citation." .

taxri:TaxableLotSale-v1 a taxr:TaxableSaleTaxRule ;
  skos:prefLabel "tax on a sale from a taxable holding"@en ;
  crv:ruleText "Tax on a sale from a taxable holding is the gain part of the proceeds times the sum of the long-term capital-gains rate and the net-investment-income rate."@en ;
  crv:authority taxri:IncomeTaxAuthority ;
  crv:effectiveFrom "2026-01-01"^^xsd:date ;
  crv:governsProperty hld:costBasis ;
  crv:hasInputBinding
    [ crv:inputName "marketValue" ; crv:boundTo hld:marketValue ; crv:bindingScope crv:SubjectScope ] ,
    [ crv:inputName "costBasis" ; crv:boundTo hld:costBasis ; crv:bindingScope crv:SubjectScope ] ,
    [ crv:inputName "amount" ; crv:bindingScope crv:QuestionSlotScope ; crv:fromSlot hwpr:cashAmountSlot ] ,
    [ crv:inputName "ltcgRate" ; crv:boundTo tax:longTermCapitalGainsRate ; crv:bindingScope crv:NeighborhoodScope ] ,
    [ crv:inputName "niitRate" ; crv:boundTo tax:netInvestmentIncomeTaxRate ; crv:bindingScope crv:NeighborhoodScope ] ;
  crv:hasFormula [ a crv:Formula ;
    crv:expressionLanguage crv:EnterpriseFeel ;
    crv:hasOutputs (
      [ crv:outputName "gainRatio" ; crv:expression "(marketValue - costBasis) / marketValue" ]
      [ crv:outputName "gain" ; crv:expression "amount * gainRatio" ]
      [ crv:outputName "tax" ; crv:expression "gain * (ltcgRate + niitRate)" ]
      [ crv:outputName "net" ; crv:expression "amount - tax" ]
      [ crv:outputName "proceedsToNetAmount" ; crv:expression "amount / (1 - gainRatio * (ltcgRate + niitRate))" ]
    ) ] ;
  crv:answerTemplate "On {amount} of proceeds the gain ratio is {gainRatio}. The gain is {gain}. Tax is {tax}. Net cash is {net}."@en ;
  crv:presentationOrder 10 ;
  crv:implementedBy taxri:TaxableLotSale-v1-contract ;
  crv:hasTestCase taxri:TaxableLotSale-v1-tc1 ;
  ent:maturity ent:Provisional .

taxri:RothBasisWithdrawal-v1 a taxr:RothBasisWithdrawalRule ;
  skos:prefLabel "Roth withdrawal inside the contribution basis"@en ;
  crv:ruleText "A Roth withdrawal that fits inside the contribution basis takes no earnings. It owes no income tax and no early-distribution additional tax at any age."@en ;
  crv:authority taxri:IncomeTaxAuthority ;
  crv:effectiveFrom "2026-01-01"^^xsd:date ;
  crv:governsProperty tax:rothContributionBasis ;
  crv:hasInputBinding
    [ crv:inputName "basis" ; crv:boundTo tax:rothContributionBasis ; crv:bindingScope crv:SubjectScope ] ,
    [ crv:inputName "amount" ; crv:bindingScope crv:QuestionSlotScope ; crv:fromSlot hwpr:cashAmountSlot ] ;
  crv:hasFormula [ a crv:Formula ;
    crv:expressionLanguage crv:EnterpriseFeel ;
    crv:applicabilityCondition "amount <= basis" ;
    crv:hasOutputs (
      [ crv:outputName "tax" ; crv:expression "0" ]
      [ crv:outputName "earningsWithdrawn" ; crv:expression "0" ]
      [ crv:outputName "earlyDistributionTax" ; crv:expression "0" ]
      [ crv:outputName "net" ; crv:expression "amount - tax - earlyDistributionTax" ]
      [ crv:outputName "remainingBasis" ; crv:expression "basis - amount" ]
    ) ] ;
  crv:presentationOrder 15 ;
  crv:implementedBy taxri:RothBasisWithdrawal-v1-contract ;
  crv:hasTestCase taxri:RothBasisWithdrawal-v1-tc1 ;
  ent:maturity ent:Provisional .

taxri:LongTermThresholdDays a crv:Parameter ;
  crv:parameterName "longTermThresholdDays" ;
  crv:value "365"^^xsd:integer ;
  crv:unit "day" ;
  crv:authority taxri:IncomeTaxAuthority .

taxri:HoldingDays-v1 a taxr:HoldingDaysRule ;
  skos:prefLabel "days a lot is held"@en ;
  crv:ruleText "The holding period of a lot is the number of days from the acquisition date to the as-of date."@en ;
  crv:authority taxri:IncomeTaxAuthority ;
  crv:effectiveFrom "2026-01-01"^^xsd:date ;
  crv:governsProperty hld:acquiredOn ;
  crv:hasInputBinding
    [ crv:inputName "acquiredOn" ; crv:boundTo hld:acquiredOn ; crv:bindingScope crv:SubjectScope ] ,
    [ crv:inputName "asOfDate" ; crv:boundTo core:asOfDate ; crv:bindingScope crv:NeighborhoodScope ] ;
  crv:hasFormula [ a crv:Formula ;
    crv:expressionLanguage crv:EnterpriseFeel ;
    crv:hasOutputs ( [ crv:outputName "daysHeld" ; crv:expression "days_between(acquiredOn, asOfDate)" ] ) ] ;
  crv:implementedBy taxri:HoldingDays-v1-contract ;
  crv:hasTestCase taxri:HoldingDays-v1-tc1 ;
  ent:maturity ent:Provisional .

taxri:HoldingTerm-v1 a taxr:HoldingTermRule ;
  skos:prefLabel "long-term or short-term lot"@en ;
  crv:ruleText "A lot held more than the long-term threshold is long-term. Long-term gains use the long-term capital-gains rate."@en ;
  crv:authority taxri:IncomeTaxAuthority ;
  crv:effectiveFrom "2026-01-01"^^xsd:date ;
  crv:governsProperty hld:acquiredOn ;
  crv:hasInputBinding
    [ crv:inputName "daysHeld" ; crv:boundTo taxri:HoldingDays-v1 ; crv:bindingScope crv:RuleOutputScope ] ,
    [ crv:inputName "threshold" ; crv:bindingScope crv:ParameterScope ; crv:fromParameter taxri:LongTermThresholdDays ] ;
  crv:hasDecisionTable [ a crv:DecisionTable ;
    crv:hitPolicy crv:Unique ;
    crv:hasRow [ crv:rowNumber 1 ; crv:condition "daysHeld > threshold" ; crv:outcome htrm:LongTerm ] ,
               [ crv:rowNumber 2 ; crv:condition "daysHeld <= threshold" ; crv:outcome htrm:ShortTerm ] ] ;
  crv:implementedBy taxri:HoldingTerm-v1-dmn ;
  crv:hasTestCase taxri:HoldingTerm-v1-tc1 ;
  ent:maturity ent:Provisional .

fplri:GoalShortfall-v1 a fplr:GoalShortfallRule ;
  skos:prefLabel "goal shortfall"@en ;
  crv:ruleText "The shortfall of a goal is its target amount minus the total balance of the accounts that fund it."@en ;
  crv:authority fplri:PlanningPolicy ;
  crv:effectiveFrom "2026-01-01"^^xsd:date ;
  crv:governsProperty fpl:targetAmount ;
  crv:hasInputBinding
    [ crv:inputName "targetAmount" ; crv:boundTo fpl:targetAmount ; crv:bindingScope crv:SubjectScope ] ,
    [ crv:inputName "goalName" ; crv:boundTo fpl:goalName ; crv:bindingScope crv:SubjectScope ;
      crv:isOptional true ; crv:defaultValue "The linked goal" ] ,
    [ crv:inputName "balance" ; crv:boundTo acct:balance ; crv:bindingScope crv:LinkedScope ;
      crv:linkedVia fpl:fundsGoal ; crv:aggregation crv:Sum ] ;
  crv:hasFormula [ a crv:Formula ;
    crv:expressionLanguage crv:EnterpriseFeel ;
    crv:hasOutputs ( [ crv:outputName "shortfall" ; crv:expression "targetAmount - balance" ] ) ] ;
  crv:answerTemplate "{goalName} is short by {shortfall}."@en ;
  crv:presentationOrder 20 ;
  crv:implementedBy fplri:GoalShortfall-v1-contract ;
  crv:hasTestCase fplri:GoalShortfall-v1-tc1 ;
  ent:maturity ent:Provisional .

fplri:PlanningPolicy a crv:Authority ;
  crv:authorityKind "internal policy" ;
  crv:citation "Example only. The planning rule owner supplies the citation." .
```

The holding-term decision reads the output of the holding-days derivation. This needs one more operand scope, `crv:RuleOutputScope`, which this version adds to the CRV (Appendix A). The effective dates are examples. The test case and contract individuals are not shown.

### 18.7 Reasoning hints and the question slot

**Table 18-3. Reasoning hint mapping**

| Demonstration individual | Enterprise hint type | CRV kind | Retrieval route |
|---|---|---|---|
| `guideline_scope` | `hwpr:PlanningAnswerGuideline` | AnswerGuideline | `crv:appliesAlways true` |
| `guideline_source_comparison` | `hwpr:PlanningAnswerGuideline` | AnswerGuideline | `crv:governsProperty acct:hasTaxTreatment` |
| `gap_penalty_amount` | `hwpr:PlanningContextGap` | ContextGap | cues "penalty", "10 percent" |
| `gap_target_weights` | `hwpr:PlanningContextGap` | ContextGap | cues "target weights", "target allocation", and others |
| `expansion_role_player` | `hwpr:RolePlayerExpansionHint` | ExpansionHint | governs the role properties; cues; `crv:cueFromProperty core:hasPersonName` |
| `summary_custodians`, `summary_people` | `hwpr:PlanningFactSummary` | FactSummary | `crv:governsProperty`, cues |
| `context_household` | `hwpr:HouseholdSeedHint` | ContextSeedHint | `crv:appliesAlways true` |
| `inference_planning_participants` | `hwpr:PlanningInference` | InferenceHint | `crv:appliesAlways true` |
| `slot_cash_amount` | `hwpr:cashAmountSlot` | QuestionSlot | not a rule |

The source-comparison guideline of the demonstration stated parts of the calculations in its text. In the enterprise version, the guideline refers to the derivation rules with `crv:relatedRule` and does not restate them (REQ-CRV-5).

```turtle
@prefix skos:  <http://www.w3.org/2004/02/skos/core#> .
@prefix crv:   <https://onto.example/std/crv/> .
@prefix ent:   <https://onto.example/std/ent/> .
@prefix core:  <https://onto.example/std/core/> .
@prefix rt:    <https://onto.example/std/rtv/> .
@prefix hh:    <https://onto.example/test/dom/party/hh/> .
@prefix acct:  <https://onto.example/test/dom/account/acct/> .
@prefix fpl:   <https://onto.example/test/dom/planning/fpl/> .
@prefix taxri: <https://onto.example/test/rules/tax/> .
@prefix fplri: <https://onto.example/test/rules/planning/> .
@prefix hwpr:  <https://onto.example/test/sub/household-wealth-planning/hwpr/> .
@prefix hwpri: <https://onto.example/test/rules/household-wealth-planning/> .

hwpr:cashAmountSlot a crv:QuestionSlot ;
  skos:prefLabel "amount of cash to raise, withdraw, or sell"@en ;
  crv:slotValueKind crv:MoneyValue ;
  crv:slotCue "need"@en , "raise"@en , "withdraw"@en , "sell"@en , "cash"@en , "proceeds"@en ,
    "distribution"@en , "expense"@en , "cover"@en , "spend"@en .

hwpri:SourceComparisonGuideline a hwpr:PlanningAnswerGuideline ;
  skos:prefLabel "comparing sources of cash"@en ;
  crv:ruleText "When the question compares sources of money, compare each source on its tax treatment, its tax cost and net cash from the related rules, and the goal that it funds. Recommend the source with the lowest calculated tax cost. Then state that each withdrawal widens the shortfall of the goal that the account funds. Do not prefer an account because its balance is larger."@en ;
  crv:governsProperty acct:hasTaxTreatment ;
  crv:relatedRule taxri:TaxableLotSale-v1 , taxri:RothBasisWithdrawal-v1 , taxri:TraditionalPretax-v1 ,
    taxri:EarlyDistributionAge-v1 , fplri:GoalShortfall-v1 ;
  ent:maturity ent:Provisional .

hwpri:PenaltyAmountGap a hwpr:PlanningContextGap ;
  skos:prefLabel "early-distribution additional tax amount"@en ;
  crv:ruleText "The knowledge graph records no early-distribution additional tax amount. Do not state an amount."@en ;
  crv:retrievalCue "penalty"@en , "10 percent"@en ;
  crv:answerTemplate "The early-distribution additional tax is not a calculated amount."@en ;
  crv:presentationOrder 90 ;
  ent:maturity ent:Provisional .

hwpri:RolePlayerExpansion a hwpr:RolePlayerExpansionHint ;
  skos:prefLabel "identify the person who plays a role"@en ;
  crv:ruleText "Account holders and household roles are roles. To identify the person, follow the role-player relationship from the role."@en ;
  crv:expandsProperty rt:isPlayedBy ;
  crv:governsProperty hh:hasHouseholdRole , fpl:hasPlanningParticipant , fpl:hasPlanningLead ,
    acct:hasPrimaryAccountHolder , acct:hasSecondaryAccountHolder ;
  crv:retrievalCue "owner"@en , "whose"@en , "member"@en , "lead"@en , "participant"@en ;
  crv:cueFromProperty core:hasPersonName ;
  ent:maturity ent:Provisional .

hwpri:HouseholdSeed a hwpr:HouseholdSeedHint ;
  skos:prefLabel "household in context"@en ;
  crv:ruleText "Every question in this scope is about one household. The household is a seed on every run."@en ;
  crv:seedsClass core:Household ;
  crv:appliesAlways true ;
  ent:maturity ent:Provisional .

hwpri:PlanningParticipantInference a hwpr:PlanningInference ;
  skos:prefLabel "planning leads are participants"@en ;
  crv:ruleText "A planning lead is also a planning participant, because the lead property is a subproperty of the participant property."@en ;
  crv:inferredProperty fpl:hasPlanningParticipant ;
  crv:inferenceSubjectClass core:Household ;
  crv:appliesAlways true ;
  ent:maturity ent:Provisional .
```

### 18.8 Walkthrough: one question

Question: "We need 40,000 dollars for the bridge expense. Should we sell from the taxable account or take it from the Roth?"

| Step (Section 11.6) | Result in the worked example |
|---|---|
| 1 Ground | "taxable" and "Roth" link to concepts of the tax treatment reference scheme. "account" links to `acct:InvestmentAccount`. |
| 2 Resolve scope | Sub-domain `hwp`, from the planning words and the session. |
| 3 Needed classes | `core:Household` (context seed) and `acct:InvestmentAccount` (grounded). The question grounds to values of `acct:hasTaxTreatment`, so the source-comparison guideline is retrieved before any tool call. Its related rules add `hld:Holding` (inputs of the taxable sale rule) and `fpl:FinancialGoal` (inputs of the shortfall rule). |
| Slot | The parser reads "40,000 dollars" as money in a clause with the cue "need". `hwpr:cashAmountSlot` = 40000. |
| 4 Select tools | `CustomerProfile` (household), `WealthPlanning` (goal), `AccountData` (account, holding) |
| 5 Order | CustomerProfile, then WealthPlanning, then AccountData, from the input dependencies |
| 6 to 8 Call and align | Three named graphs in the working ABox, with provenance |
| 9 Validate | The constraint rules and provider profiles run. Failed facts are marked. |
| 10 Retrieve | `TaxableLotSale-v1` (governs `hld:costBasis`), `RothBasisWithdrawal-v1` and `RothEarnings-v1` (govern `tax:rothContributionBasis`), `SourceComparisonGuideline` (governs `acct:hasTaxTreatment`), `GoalShortfall-v1`, `EarlyDistributionAge-v1`, the scope guideline, the household seed |
| 11 Expand | `RolePlayerExpansion` is retrieved by `acct:hasPrimaryAccountHolder`. The agent follows `rt:isPlayedBy`. The persons are already in the working ABox, so no new tool call is needed. |
| 12 Execute | Each formula runs for each subject that has all its inputs. `RothBasisWithdrawal-v1` runs only when 40000 is at most the basis. |
| 13 Answer | The answer compares the sources by the guideline, with an evidence reference for every value. |

### 18.9 Changes from the demonstration

| # | Demonstration | Enterprise structure | Why |
|---|---|---|---|
| 1 | FIBO and Commons IRIs used directly in the domain schema | Core and RTV IRIs; FIBO through ADOPT and ALIGN | Insulation from FIBO changes (REQ-FIBO-3) |
| 2 | All terms in one namespace | Terms in the module of the owning domain | One meaning, one owner (O1) |
| 3 | Tools in the domain schema | Tools in the provider binding module of a sub-domain | Canonical is provider-neutral (D-09) |
| 4 | Tool order by `selectionOrder` only | Order by input dependencies; `selectionOrder` breaks ties | The order follows from the data |
| 5 | Tool has only an endpoint path | Tool has an invocation (MCP or HTTP), inputs, payload mapping, scope, and as-of support | An agent can call it with no code knowledge |
| 6 | Classifications as subclasses and individuals | Reference schemes in the taxonomy hub | Classification pattern |
| 7 | "Policy rule" as a natural-language rule | Business rule of the matching CRV kind, with authority and effective dates | Name collision with access policy; traceability |
| 8 | Constants in expressions (365, 714) | Parameters with an authority | REQ-FRM-2 |
| 9 | Python-style expressions | Enterprise expression language (FEEL subset plus function library) | One language for all generators |
| 10 | Stored total net worth | Derivation rule | A calculated value is a rule |
| 11 | Guideline restates the calculations | Guideline refers to the rules | REQ-CRV-5 |
| 12 | No language tags on cues | Language-tagged cues | REQ-RTE-3 |

---

# Part G – Consumption by agents

## 19. What the enterprise release gives agents

```mermaid
flowchart LR
  ER["Enterprise release"] --> MF["Maturity filter:<br/>Release only"]
  MF --> CV["Consumer view:<br/>domains, sub-domains, product domains, purposes"]
  CV --> RP["OWL 2 RL projection<br/>of Entity Schemas"]
  CV --> RC["Rule catalog view:<br/>rules in effect, executables"]
  CV --> HC["Hint catalog view:<br/>reasoning hints, slots"]
  CV --> TD["Tool descriptor view:<br/>tools by sub-domain"]
  CV --> PV["Product-domain views:<br/>product and service model selections"]
  CV --> IP["Intent navigation profiles"]
  CV --> CX["Context schemes and<br/>output variants"]
  CV --> LX["Lexicon: labels, synonyms,<br/>retrieval cues, lens labels"]
  CV --> CQ["Competency questions"]
  RP --> BUN["Runtime release bundle"]
  RC --> BUN
  HC --> BUN
  TD --> BUN
  PV --> BUN
  IP --> BUN
  CX --> BUN
  LX --> BUN
  CQ --> BUN
  BUN --> RUN["Semantic query platform"]
```

**Table 19-1. Release content and its runtime use**

| Release content | Runtime use |
|---|---|
| OWL 2 RL projection of Entity Schemas | Inference on the working ABox; the ontology-based query check |
| Business rule catalog view (instances in effect, executables) | Rule and formula execution; the router's governed-criterion lookup |
| Reasoning hint catalog view and question slots | Rule retrieval, expansion, answer composition, and slot filling (Section 11.6) |
| Tool descriptors | Tool selection, ordering, invocation, and payload alignment (Section 11.6) |
| Product-domain views | Select published models and sub-domain scopes for a product or service. They do not change ontology ownership or tool scope. |
| Intent and data-concept schemes, crosswalks, and mappings | Classify and navigate customer jobs and information subjects. They do not create business facts or replace canonical terms. |
| Intent navigation profiles | Route an intent to capabilities, product views, required ontology terms, data concepts, and approved scopes. The runtime still selects tools through TLV. |
| Context schemes | Describe the request context (segment, channel, jurisdiction). The runtime uses them to select the output variant of a tool. They do not create business facts or grant access. |
| Output variants and response shapes | Select and check the shape of a tool response for the request context. They narrow the tool contract. They are not an access control (Section 11.9). |
| Data catalog identifiers, when included | Discover datasets and data services. Provider bindings remain the runtime access and field-mapping contract. |
| Constraint rule executables and provider profiles | Validation of the working ABox |
| Lexicon | Entity linking, grounding, domain and sub-domain resolution |
| Agent guidance annotations | Context for language model stages |
| Competency questions | Test seeds and example queries |

**REQ-AGT-1.** Production agents SHALL use only enterprise releases and only Release-maturity content.

**REQ-AGT-2.** Each agent configuration SHALL pin one enterprise release.

**REQ-AGT-3.** Rules SHALL be selected by effective date at the as-of time of the question and by the jurisdiction of the request context (D-27). A rule with no jurisdiction applies to all jurisdictions.

**REQ-AGT-4.** Runtime signals (clarification rates, ambiguous words, missing tools, missing inputs, "misinterpreted" feedback) SHALL create work items for the owning domain or data provider.

---

# Part H – Placeholders and open questions

## 20. Placeholders

A placeholder `{{PH-nn}}` marks a value that is not decided. The [decision register](./decisions.md) lists each placeholder (PH-01 to PH-19) with its owner, the instruction for the decision, the phase that needs it, and its status.

An implementing agent SHALL NOT replace a placeholder with an invented value. When a value is needed and not decided, open a work item for the owner.

## 21. Open questions

The [decision register](./decisions.md) holds all questions of the specification set, decided and open, with their answers and the sections that specify the answers. Questions Q-O1 to Q-O16 came from this document. Some of them are merged into the design decisions that they decided; the register lists the merged identifiers.

---

# Part I – Implementation guide

## 22. Repository layout

The Governance and Tooling Specification decided the physical repository model (Q10): one monorepository, `federated-semantic-layer-framework`, with folder-level code owners. This layout shows logical content areas. The names `onto-*` are logical area names, not repository names. In the `federated-semantic-layer-framework` repository, they map to `semantic-model/shared/`, `semantic-model/federated/domains/`, and `semantic-model/federated/product-domains/`. A repository split does not change module ownership or dependency rules. The [Test Design Specification](./test-design-spec.md) defines the content of every `tests/` folder. Product-domain folders group product views and their provider binding modules. Each binding remains linked to its approved sub-domain scope or scopes.

```text
onto-standards/
  core/          core.ttl  manifest.yaml
  rtv/           rtv.ttl  rtv-characteristics.ttl  manifest.yaml
  crv/           crv.ttl  crv-shapes.ttl  manifest.yaml
  tlv/           tlv.ttl  tlv-shapes.ttl  manifest.yaml
  ent/           ent.ttl  manifest.yaml
  ext/           fibo-people/  fibo-clients-accounts/  cmns-roles/  ...   (extraction modules)
  alignments/    aln-fibo-core/  aln-fibo-acct/  ...   (SSSOM sets and OWL axioms)
  functions/     function-library.yaml  tests/
  templates/     entity-schema.ttl.tmpl  rule-schema.ttl.tmpl  rule-catalog.ttl.tmpl
                 provider-binding.ttl.tmpl  manifest-*.yaml.tmpl

onto-process-models/
  {process}/{version}/process.bpmn  manifest.yaml  tests/

onto-domain-{domain}/
  process-models/{process}/{version}/process.bpmn  manifest.yaml  tests/
  taxonomies/
    schemes/{scheme}/{version}/scheme.ttl  manifest.yaml  tests/
    mappings/to-ontology/*.sssom.tsv
    mappings/to-data-assets/  reviewed mapping records
  canonical/
    {prefix}/
      entity-schema/    {prefix}.ttl  {prefix}-characteristics.ttl  manifest.yaml
      rule-schema/      {prefix}r.ttl  templates.ttl  manifest.yaml
      rule-catalog/     rules/*.ttl  hints/*.ttl  linked/*  generated/ (pipeline output)
      tests/            cq/*.rq  data/*.ttl  rule-tests/*.ttl  hint-tests/*.yaml
  subdomains/
    {subdomain}/
      entity-schema/    rule-schema/    rule-catalog/    tests/
  CODEOWNERS

onto-product-{product}/
  manifest.yaml
  process-models/{process}/{version}/process.bpmn  manifest.yaml  tests/
  views/
    {view}/             view.ttl (optional)  manifest.yaml  tests/      (Section 16.7)
    intent-profiles/{profile}/profile.ttl  manifest.yaml  tests/
  taxonomies/
    schemes/{scheme}/{version}/scheme.ttl  manifest.yaml  tests/
  provider-bindings/
    {binding}/          {prefix}t.ttl  mappings/*  sor-claims.ttl  profiles/*.ttl  manifest.yaml
                        samples/*.json  definitions/*.json      (recorded samples and tool definitions)
      response-shapes/{variant}/   shape.ttl  manifest.yaml  tests/      (output variants, one folder for each variant)
  tests/

onto-shared-taxonomies/
  schemes/{scheme}/{version}/scheme.ttl  manifest.yaml  tests/      (includes ctx-segment, ctx-channel, ctx-jurisdiction)
  mappings/to-ontology/*.sssom.tsv
  mappings/to-data-assets/  reviewed mapping records

onto-taxonomy-hub/
  navigation/ nav.ttl  nav-shapes.ttl
  overlay/partition-overlay.ttl
  crosswalks/*.sssom.tsv
  registries/ scheme-index.ttl  mapping-index.ttl
```

The taxonomy hub registry points to schemes in the shared, domain, and product-domain areas. It does not create duplicate source copies. The release builder collects the approved versions and their mappings.

## 23. Work packages

Do the work packages in order. A work package starts only when the work packages that it depends on are complete. Each acceptance check refers to the check catalog of the Governance and Tooling Specification.

### WP-O1 Set up namespaces and repositories

| Item | Content |
|---|---|
| Depends on | Governance and Tooling Specification WP-G1 (repositories and registry) |
| Inputs | PH-01, Table 5-1 |
| Steps | 1. Get the decision for PH-01. 2. Create the folders of Section 22 in the `federated-semantic-layer-framework` repository (Repository Design Specification). 3. Register the standards prefixes (`core`, `rt`, `crv`, `tlv`, `ent`) and the taxonomy navigation prefixes (`nav`, `navp-{profile}`) in the registry. Reserve the namespace `{base}test/` and the module prefixes that start with `t-` (REQ-NS-5). 4. Add the templates of Sections 15.4, 15.5, 16.6, 16.7, and 17.4 to `semantic-model/shared/templates/`. |
| Outputs | Repositories, registered prefixes, templates |
| Acceptance | V-03 passes on an empty module from each template after its placeholders are replaced. |

### WP-O2 Build the standards vocabularies

| Item | Content |
|---|---|
| Depends on | WP-O1 |
| Inputs | Appendices A to D; Tables 7-1, 9-1, 10-1 to 10-4, 11-1, 11-2, 12-1 |
| Steps | 1. Create `rtv.ttl` and `rtv-characteristics.ttl` from Appendix B (Section 9.3). 2. Create `crv.ttl` from Appendix A. 3. Create `tlv.ttl` and `tlv-shapes.ttl` from Appendix C. 4. Create `ent.ttl` from Appendix D. 5. Create `core.ttl` with the classes of Table 7-1. Use definitions from PH-08 when they are decided. Otherwise keep the class with maturity Provisional and open a work item. 6. The appendices leave out labels and some definitions to save space. Add a `skos:prefLabel` and a `skos:definition` to each class and property, from Tables 9-1, 10-1 to 10-4, 11-1, and 12-1. Add `ent:owner` and `ent:maturity` to each module header. 7. Write a manifest for each module (Appendix E). |
| Outputs | Five standards modules: core, RTV, and `ent` as version 1.0.0 candidates; CRV 1.2.0 and TLV 1.1.0 candidates (the versions of Appendices A and C) |
| Acceptance | V-01, V-02 (standards shape set), V-07, V-13, V-14, V-41 pass. The main parts of the core and the RTV are in OWL 2 EL. The TLV shape passes its valid samples and rejects its invalid samples. WP-O8 checks the three tool descriptors of Section 18.5. Each manifest has the requirements record of Section 5.3. |

### WP-O3 Build the FIBO and Commons modules

| Item | Content |
|---|---|
| Depends on | WP-O2; PH-02 and PH-03 decided |
| Inputs | Table 8-2 |
| Steps | 1. Extract the verified terms into extraction modules (one per FIBO or Commons module used). 2. Add the ADOPT axioms to the core. 3. Create the alignment modules: an SSSOM set and an OWL module for each aligned domain. 4. Record the date-of-birth difference (Section 8.4). |
| Outputs | Extraction modules, updated core, alignment modules |
| Acceptance | V-13 passes on the core with its extraction modules. V-20 passes on the SSSOM sets. No domain module uses a FIBO or Commons IRI (REQ-FIBO-3). |

### WP-O4 Set up the taxonomy hub structure

| Item | Content |
|---|---|
| Depends on | WP-O1; Governance and Tooling Specification WP-G10 (hub adapters) |
| Inputs | PH-04, PH-12, PH-17, PH-18, PH-19 |
| Steps | 1. Register the partitioning taxonomy and ingest its current version. 2. Register the intent, capability, journey, and data-concept schemes that their owners approve. 3. Create one empty reference scheme for each scheme named in PH-12, and fill it when the owner supplies the content. 4. Create the partition overlay file (empty until the council decides). 5. Define the taxonomy navigation vocabulary and SHACL shapes. 6. Add reviewed crosswalks and data-concept mappings to canonical terms and data model elements. 7. Register the approved data catalog, enterprise data model metadata source, and their stable dataset, service, and model-element identifiers. 8. Register the context schemes `ctx-segment`, `ctx-channel`, and `ctx-jurisdiction` that their owners approve (PH-19). Add the context terms of Table 14-3 to the navigation vocabulary and shapes. |
| Outputs | Hub with the partitioning taxonomy, approved lens and reference schemes, mapping sets, navigation vocabulary, and shapes |
| Acceptance | V-19, V-20, and V-36 pass. SHACL checks pass for each scheme and mapping profile. |

### WP-O5 Create canonical domain skeletons

| Item | Content |
|---|---|
| Depends on | WP-O2, WP-O4; PH-05 and PH-06 decided for the domain |
| Inputs | Templates of Sections 15.4 and 15.5 |
| Steps | 1. For each confirmed canonical ontology, create the Entity Schema and Rule Schema from the templates. 2. Add the classes and properties that the domain team has defined. 3. For each class, choose the core parent. 4. For each object property, choose one RTV parent. 5. Classify every term under a partitioning node of the domain. 6. Write at least one competency question per module. |
| Outputs | Canonical modules with maturity Provisional |
| Acceptance | V-01 to V-08, V-13, V-14, V-17, V-30 pass. |

### WP-O6 Create sub-domains, product views, and provider binding modules

| Item | Content |
|---|---|
| Depends on | WP-O5 for each parent; WP-O4 for the context schemes; PH-07, PH-10, PH-11, PH-14, PH-15, PH-16 decided |
| Inputs | Templates of Sections 16.5 and 16.6 |
| Steps | 1. Create the sub-domain modules and manifests (kind, depth, parents). 2. Create each approved product-domain view and record the canonical and sub-domain modules that it uses. 3. Create an intent navigation profile for each supported intent and product context. Link its capabilities, product view, required ontology terms, data concepts, and approved scopes. 4. Store product- or service-specific provider binding modules under the product-domain folder. 5. For each tool, create one descriptor and link it to its approved sub-domain scope or scopes. 6. State every input and its source. 7. Write the payload mapping. 8. Add system-of-record claims for each property that two tools provide. 9. Add competency questions that check intent routing through to evidence. 10. For each tool that must give different responses by context, create a default variant and the context-specific variants in `response-shapes/` (Section 11.8). Add tests for each variant. |
| Outputs | Sub-domain modules, product-domain views, intent profiles, provider binding modules, output variants, and routing tests |
| Acceptance | V-12, V-25, V-26, V-27, V-40 pass. V-37 and V-38 pass when the binding has output variants. Each tool descriptor has `tlv:schemaDigest`. Intent-profile shapes and route tests pass. |

### WP-O7 Create rule catalogs and hint catalogs

| Item | Content |
|---|---|
| Depends on | WP-O5, WP-O6 |
| Inputs | Template of Section 17.4; PH-09 |
| Steps | 1. For each business rule that the rule owner supplies, create a rule instance with authority, effective dates, inputs, and test cases. 2. Move every constant into a parameter. 3. For each reasoning hint that the domain steward supplies, create a hint instance with a retrieval route and a retrieval test. 4. Run the generators. |
| Outputs | Rule catalogs with generated executables |
| Acceptance | V-08 to V-11, V-28, V-29 pass. |

### WP-O8 Load the worked example as a test fixture

| Item | Content |
|---|---|
| Depends on | WP-O2 |
| Inputs | Section 18 |
| Steps | 1. Create the fixture modules of Section 18 in their full form, in the test namespace, with `t-` module prefixes and `test_only: true` (D-23). 2. Add test data for one household, with synthetic values. 3. Add recorded sample payloads and recorded tool definitions for the three tools. Compute their digests. Add the system-of-record claim of Section 18.5. 4. Add a `tool` test with the expected call order of Section 18.5. 5. When the rule executors and generators exist (WP-G5, WP-G14 step 6), add the question of Section 18.8 as an end-to-end test with expected retrieved rules and formula outputs. 6. Run the full check suite on the fixture in every pipeline change. |
| Outputs | A fixture that proves the checks and the runtime contract |
| Acceptance | All blocking checks in scope pass on the fixture, including V-26 on the three tool descriptors and the system-of-record claim, V-27, V-39, and V-40. The `tool` test gives the order CustomerProfile, then WealthPlanning, then AccountData. A release build that includes a fixture module fails. |

## 24. Definition of done

A module is complete for release when all of these are true:

1. It has a manifest with an owner, a version, and its imports.
2. It has no `{{` token (V-30).
3. Every term has the required annotations (V-02).
4. Every class has a core parent, and every object property has one RTV parent.
5. Every rule type and hint type has one CRV kind and a template.
6. Every business rule instance has an authority, effective dates, parameters for constants, test cases, and an executable.
7. Every reasoning hint has a retrieval route and a retrieval test.
8. Every tool descriptor conforms to the TLV shape, binds to a sub-domain, has resolvable inputs, and has `tlv:schemaDigest`. Its recorded samples pass V-40.
9. The competency questions pass.
10. The release criteria of the Governance and Tooling Specification are met.
11. A product-domain view references only published terms. Each provider binding stored with it has one or more approved sub-domain scopes.
12. Each released intent profile resolves to published ontology terms, approved product views or capabilities, and approved sub-domain scopes. Its competency questions pass through tool selection and evidence validation.
13. Data-concept schemes and mappings pass SKOS, SSSOM, and ownership checks. They do not duplicate or redefine canonical business meaning.
14. Each output variant narrows its tool contract, is unambiguous with the other variants of the tool, and has a default variant. Each context scheme has a dimension, an owner, and labels and definitions for its concepts. No module holds an entitlement rule.
15. The manifest has the requirements record of Section 5.3. A production module uses no IRI in `{base}test/` and has no `test_only` flag.
16. A deprecated term has `owl:deprecated true` and, when one exists, `dcterms:isReplacedBy`.

## 25. References

1. EDM Council, *FIBO Development Process* (maturity and publication levels). https://spec.edmcouncil.org/fibo/page/development-process
2. EDM Council, *FIBO OWL publications*. https://spec.edmcouncil.org/fibo/fibo_owl.html
3. OMG, *Commons Ontology Library*. https://www.omg.org/spec/Commons
4. OMG, *Decision Model and Notation (DMN)*, including FEEL. https://www.omg.org/dmn/
5. W3C, *OWL 2 Web Ontology Language New Features and Rationale* (punning). https://www.w3.org/TR/owl2-new-features/
6. W3C, *OWL 2 Profiles*. https://www.w3.org/TR/owl2-profiles/
7. W3C, *SKOS Reference*. https://www.w3.org/TR/skos-reference/
8. W3C, *SHACL*. https://www.w3.org/TR/shacl/
9. W3C, *PROV-O*. https://www.w3.org/TR/prov-o/
10. W3C Community Group, *RDF Mapping Language (RML)*. https://rml.io/specs/rml/
11. Model Context Protocol specification. https://modelcontextprotocol.io/specification
12. OpenAPI Initiative, *OpenAPI Specification*. https://spec.openapis.org/oas/latest.html
13. Matentzoglu, N., et al., *SSSOM* (2022). https://academic.oup.com/database/article/6591806
14. ISO 704, *Terminology work – Principles and methods*.
15. ASD-STE100, *Simplified Technical English*. https://www.asd-ste100.org/
16. W3C, *Data Catalog Vocabulary (DCAT) – Version 3*. https://www.w3.org/TR/vocab-dcat-3/
17. Object Management Group, *Business Process Model and Notation (BPMN), Version 2.0.2*. https://www.omg.org/spec/BPMN/2.0.2/

---

# Appendices

## Appendix A. Common Rule Vocabulary 1.2 (Turtle)

```turtle
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix crv:  <https://onto.example/std/crv/> .

crv: a owl:Ontology ;
  owl:versionIRI <https://onto.example/std/crv/1.2.0/> ;
  rdfs:label "Common Rule Vocabulary"@en .

# ---------- Top and branches ----------
crv:KnowledgeRule a owl:Class ;
  skos:definition "A governed statement that is stored as data in the knowledge graph and is retrieved with the facts that it governs."@en .
crv:BusinessRule a owl:Class ; rdfs:subClassOf crv:KnowledgeRule ;
  skos:definition "A knowledge rule that the business, a regulator, a contract, or a product owns, with an authority and effective dates."@en .
crv:ReasoningHint a owl:Class ; rdfs:subClassOf crv:KnowledgeRule ;
  skos:definition "A knowledge rule that tells an agent how to retrieve, expand, or present facts, or which facts the graph does not record."@en .
[] a owl:AllDisjointClasses ; owl:members ( crv:BusinessRule crv:ReasoningHint ) .

# ---------- Business rule kinds ----------
crv:ConstraintRule a owl:Class ; rdfs:subClassOf crv:BusinessRule ;
  skos:definition "A business rule that states a condition that data must satisfy."@en .
crv:DerivationRule a owl:Class ; rdfs:subClassOf crv:BusinessRule ;
  skos:definition "A business rule that calculates a value from other values."@en .
crv:DecisionRule a owl:Class ; rdfs:subClassOf crv:BusinessRule ;
  skos:definition "A business rule that classifies inputs or decides an outcome, including thresholds and eligibility."@en .
crv:StateTransitionRule a owl:Class ; rdfs:subClassOf crv:BusinessRule ;
  skos:definition "A business rule that states which lifecycle state transitions are allowed, with trigger and guard."@en .
crv:PolicyRule a owl:Class ; rdfs:subClassOf crv:BusinessRule ;
  skos:definition "A business rule that permits or prohibits an action on a resource by a role for a purpose."@en .
[] a owl:AllDisjointClasses ;
  owl:members ( crv:ConstraintRule crv:DerivationRule crv:DecisionRule crv:StateTransitionRule crv:PolicyRule ) .

# ---------- Reasoning hint kinds ----------
crv:AnswerGuideline a owl:Class ; rdfs:subClassOf crv:ReasoningHint ;
  skos:definition "A reasoning hint that states how to compare or present retrieved facts."@en .
crv:ContextGap a owl:Class ; rdfs:subClassOf crv:ReasoningHint ;
  skos:definition "A reasoning hint that names a fact that the knowledge graph deliberately does not record."@en .
crv:ExpansionHint a owl:Class ; rdfs:subClassOf crv:ReasoningHint ;
  skos:definition "A reasoning hint that names a frontier property to follow for a kind of question."@en .
crv:FactSummary a owl:Class ; rdfs:subClassOf crv:ReasoningHint ;
  skos:definition "A reasoning hint that states how to summarize retrieved facts in a deterministic answer."@en .
crv:ContextSeedHint a owl:Class ; rdfs:subClassOf crv:ReasoningHint ;
  skos:definition "A reasoning hint that makes the individuals of a class grounding seeds for every question in its scope."@en .
crv:InferenceHint a owl:Class ; rdfs:subClassOf crv:ReasoningHint ;
  skos:definition "A reasoning hint that shows an inference as an explanation step."@en .
[] a owl:AllDisjointClasses ;
  owl:members ( crv:AnswerGuideline crv:ContextGap crv:ExpansionHint crv:FactSummary crv:ContextSeedHint crv:InferenceHint ) .

# ---------- Supporting classes ----------
crv:InputBinding a owl:Class .
crv:OutputBinding a owl:Class .
crv:FormulaOutput a owl:Class .
crv:Parameter a owl:Class .
crv:Formula a owl:Class .
crv:DecisionTable a owl:Class .
crv:DecisionRow a owl:Class .
crv:Transition a owl:Class .
crv:PolicyStatement a owl:Class .
crv:Authority a owl:Class .
crv:TestCase a owl:Class .
crv:HitPolicy a owl:Class .
crv:BindingMode a owl:Class .
crv:OperandScope a owl:Class .
crv:QuestionSlot a owl:Class .
crv:QuestionValueKind a owl:Class .
crv:ExpressionLanguage a owl:Class .
crv:ExecutableArtifact a owl:Class .
crv:ShaclArtifact a owl:Class ; rdfs:subClassOf crv:ExecutableArtifact .
crv:DmnArtifact a owl:Class ; rdfs:subClassOf crv:ExecutableArtifact .
crv:FormulaContractArtifact a owl:Class ; rdfs:subClassOf crv:ExecutableArtifact .
crv:TransitionTableArtifact a owl:Class ; rdfs:subClassOf crv:ExecutableArtifact .
crv:PolicyCodeArtifact a owl:Class ; rdfs:subClassOf crv:ExecutableArtifact .

# ---------- Reference individuals ----------
crv:Unique a crv:HitPolicy .
crv:First a crv:HitPolicy .
crv:Priority a crv:HitPolicy .
crv:Collect a crv:HitPolicy .
crv:Generated a crv:BindingMode .
crv:Linked a crv:BindingMode .
crv:EnterpriseFeel a crv:ExpressionLanguage ;
  skos:definition "The enterprise subset of FEEL plus the enterprise function library."@en .

crv:SubjectScope a crv:OperandScope ;
  skos:definition "The value is a literal on the formula subject."@en .
crv:LinkedScope a crv:OperandScope ;
  skos:definition "The value is a literal on a retrieved node that is the subject of the linkedVia property, whose object is the formula subject."@en .
crv:NeighborhoodScope a crv:OperandScope ;
  skos:definition "The value is the single literal of the property anywhere in the working ABox."@en .
crv:QuestionSlotScope a crv:OperandScope ;
  skos:definition "The value is the number in the question that fills the named question slot."@en .
crv:ParameterScope a crv:OperandScope ;
  skos:definition "The value is a governed parameter."@en .
crv:RuleOutputScope a crv:OperandScope ;
  skos:definition "The value is an output of another rule instance for the same subject."@en .

crv:AggregationFunction a owl:Class ;
  skos:definition "A function that turns the values of a linked or neighborhood input into one value."@en .
crv:Sum a crv:AggregationFunction ; skos:definition "The sum of the values. The result for no value is 0."@en .
crv:Count a crv:AggregationFunction ; skos:definition "The number of values. The result for no value is 0."@en .
crv:Min a crv:AggregationFunction ; skos:definition "The smallest value. No value gives no result."@en .
crv:Max a crv:AggregationFunction ; skos:definition "The largest value. No value gives no result."@en .

crv:MoneyValue a crv:QuestionValueKind ; skos:prefLabel "money"@en .
crv:YearValue a crv:QuestionValueKind ; skos:prefLabel "year"@en .
crv:DateValue a crv:QuestionValueKind ; skos:prefLabel "date"@en .
crv:PercentValue a crv:QuestionValueKind ; skos:prefLabel "percent"@en ;
  skos:scopeNote "The value is a fraction: 10 percent is 0.10."@en .
crv:NumberValue a crv:QuestionValueKind ; skos:prefLabel "number"@en .

# ---------- Annotation properties on rule TYPE classes (REQ-CRV-2) ----------
crv:appliesTo a owl:AnnotationProperty .
crv:outputScheme a owl:AnnotationProperty .

# ---------- Properties on all knowledge rules ----------
crv:ruleText a owl:DatatypeProperty ; rdfs:domain crv:KnowledgeRule ; rdfs:range rdf:langString .
crv:governsProperty a owl:ObjectProperty ; rdfs:domain crv:KnowledgeRule ;
  skos:definition "Retrieval route: the rule is retrieved when the working ABox has a triple with this predicate."@en .
crv:retrievalCue a owl:DatatypeProperty ; rdfs:domain crv:KnowledgeRule ; rdfs:range rdf:langString ;
  skos:definition "Retrieval route: the rule is retrieved when the question contains this phrase as whole words."@en .
crv:cueFromProperty a owl:ObjectProperty ; rdfs:domain crv:KnowledgeRule ;
  skos:definition "Retrieval route: the rule is retrieved when the question names a value of this property."@en .
crv:appliesAlways a owl:DatatypeProperty ; rdfs:domain crv:KnowledgeRule ; rdfs:range xsd:boolean .
crv:answerTemplate a owl:DatatypeProperty ; rdfs:domain crv:KnowledgeRule ; rdfs:range rdf:langString .
crv:presentationOrder a owl:DatatypeProperty ; rdfs:domain crv:KnowledgeRule ; rdfs:range xsd:integer .
crv:relatedRule a owl:ObjectProperty ; rdfs:domain crv:ReasoningHint ; rdfs:range crv:BusinessRule .

# ---------- Properties on business rules ----------
crv:authority a owl:ObjectProperty ; rdfs:domain crv:BusinessRule ; rdfs:range crv:Authority .
crv:effectiveFrom a owl:DatatypeProperty ; rdfs:domain crv:BusinessRule ; rdfs:range xsd:date .
crv:effectiveTo a owl:DatatypeProperty ; rdfs:domain crv:BusinessRule ; rdfs:range xsd:date .
crv:jurisdiction a owl:ObjectProperty ; rdfs:domain crv:BusinessRule ; rdfs:range skos:Concept ;
  skos:definition "A concept of the jurisdiction context scheme where the rule applies. No value means all jurisdictions."@en .
crv:precedence a owl:DatatypeProperty ; rdfs:domain crv:BusinessRule ; rdfs:range xsd:integer .
crv:overrides a owl:ObjectProperty ; rdfs:domain crv:BusinessRule ; rdfs:range crv:BusinessRule .
crv:hasInputBinding a owl:ObjectProperty ; rdfs:domain crv:BusinessRule ; rdfs:range crv:InputBinding .
crv:hasOutputBinding a owl:ObjectProperty ; rdfs:domain crv:BusinessRule ; rdfs:range crv:OutputBinding .
crv:hasParameter a owl:ObjectProperty ; rdfs:domain crv:BusinessRule ; rdfs:range crv:Parameter .
crv:implementedBy a owl:ObjectProperty ; rdfs:domain crv:BusinessRule ; rdfs:range crv:ExecutableArtifact .
crv:hasTestCase a owl:ObjectProperty ; rdfs:domain crv:KnowledgeRule ; rdfs:range crv:TestCase .
crv:hasFormula a owl:ObjectProperty ; rdfs:domain crv:DerivationRule ; rdfs:range crv:Formula .
crv:hasDecisionTable a owl:ObjectProperty ; rdfs:domain crv:DecisionRule ; rdfs:range crv:DecisionTable .
crv:hasTransition a owl:ObjectProperty ; rdfs:domain crv:StateTransitionRule ; rdfs:range crv:Transition .
crv:hasStatement a owl:ObjectProperty ; rdfs:domain crv:PolicyRule ; rdfs:range crv:PolicyStatement .

# ---------- Input bindings and formulas ----------
crv:inputName a owl:DatatypeProperty ; rdfs:domain crv:InputBinding ; rdfs:range xsd:string .
crv:boundTo a owl:ObjectProperty .
crv:bindingScope a owl:ObjectProperty ; rdfs:domain crv:InputBinding ; rdfs:range crv:OperandScope .
crv:linkedVia a owl:ObjectProperty ; rdfs:domain crv:InputBinding .
crv:fromSlot a owl:ObjectProperty ; rdfs:domain crv:InputBinding ; rdfs:range crv:QuestionSlot .
crv:fromParameter a owl:ObjectProperty ; rdfs:domain crv:InputBinding ; rdfs:range crv:Parameter .
crv:isOptional a owl:DatatypeProperty ; rdfs:domain crv:InputBinding ; rdfs:range xsd:boolean .
crv:aggregation a owl:ObjectProperty ; rdfs:domain crv:InputBinding ; rdfs:range crv:AggregationFunction .
crv:defaultValue a owl:DatatypeProperty ; rdfs:domain crv:InputBinding .
crv:path a owl:DatatypeProperty ; rdfs:domain crv:InputBinding ; rdfs:range xsd:string .
crv:outputName a owl:DatatypeProperty ; rdfs:range xsd:string .
crv:expressionLanguage a owl:ObjectProperty ; rdfs:domain crv:Formula ; rdfs:range crv:ExpressionLanguage .
crv:applicabilityCondition a owl:DatatypeProperty ; rdfs:domain crv:Formula ; rdfs:range xsd:string .
crv:hasOutputs a owl:ObjectProperty ; rdfs:domain crv:Formula ;
  skos:definition "Ordered RDF list of formula outputs. A later output may use an earlier output."@en .
crv:expression a owl:DatatypeProperty ; rdfs:domain crv:FormulaOutput ; rdfs:range xsd:string .
crv:precision a owl:DatatypeProperty ; rdfs:domain crv:FormulaOutput ; rdfs:range xsd:decimal .
crv:parameterName a owl:DatatypeProperty ; rdfs:domain crv:Parameter ; rdfs:range xsd:string .
crv:value a owl:DatatypeProperty ; rdfs:domain crv:Parameter .
crv:unit a owl:DatatypeProperty ; rdfs:domain crv:Parameter ; rdfs:range xsd:string .

# ---------- Question slots ----------
crv:slotValueKind a owl:ObjectProperty ; rdfs:domain crv:QuestionSlot ; rdfs:range crv:QuestionValueKind .
crv:slotCue a owl:DatatypeProperty ; rdfs:domain crv:QuestionSlot ; rdfs:range rdf:langString .

# ---------- Decision tables, transitions, policies ----------
crv:hitPolicy a owl:ObjectProperty ; rdfs:domain crv:DecisionTable ; rdfs:range crv:HitPolicy .
crv:hasRow a owl:ObjectProperty ; rdfs:domain crv:DecisionTable ; rdfs:range crv:DecisionRow .
crv:rowNumber a owl:DatatypeProperty ; rdfs:domain crv:DecisionRow ; rdfs:range xsd:integer .
crv:condition a owl:DatatypeProperty ; rdfs:domain crv:DecisionRow ; rdfs:range xsd:string .
crv:outcome a owl:ObjectProperty ; rdfs:domain crv:DecisionRow .
crv:fromState a owl:ObjectProperty ; rdfs:domain crv:Transition .
crv:toState a owl:ObjectProperty ; rdfs:domain crv:Transition .
crv:trigger a owl:ObjectProperty ; rdfs:domain crv:Transition .
crv:guard a owl:DatatypeProperty ; rdfs:domain crv:Transition ; rdfs:range xsd:string .
crv:severity a owl:DatatypeProperty ; rdfs:domain crv:ConstraintRule ; rdfs:range xsd:string .
crv:effect a owl:DatatypeProperty ; rdfs:domain crv:PolicyStatement ; rdfs:range xsd:string .

# ---------- Authorities and artifacts ----------
crv:authorityKind a owl:DatatypeProperty ; rdfs:domain crv:Authority ; rdfs:range xsd:string .
crv:citation a owl:DatatypeProperty ; rdfs:domain crv:Authority ; rdfs:range xsd:string .
crv:bindingMode a owl:ObjectProperty ; rdfs:domain crv:ExecutableArtifact ; rdfs:range crv:BindingMode .
crv:engine a owl:DatatypeProperty ; rdfs:domain crv:ExecutableArtifact ; rdfs:range xsd:string .
crv:location a owl:DatatypeProperty ; rdfs:domain crv:ExecutableArtifact ; rdfs:range xsd:string .
crv:contentHash a owl:DatatypeProperty ; rdfs:domain crv:ExecutableArtifact ; rdfs:range xsd:string .

# ---------- Reasoning hint properties ----------
crv:expandsProperty a owl:ObjectProperty ; rdfs:domain crv:ExpansionHint .
crv:summarizesProperty a owl:ObjectProperty ; rdfs:domain crv:FactSummary .
crv:displayNameProperty a owl:ObjectProperty ; rdfs:domain crv:FactSummary .
crv:seedsClass a owl:ObjectProperty ; rdfs:domain crv:ContextSeedHint .
crv:inferredProperty a owl:ObjectProperty ; rdfs:domain crv:InferenceHint .
crv:inferenceSubjectClass a owl:ObjectProperty ; rdfs:domain crv:InferenceHint .
```

Properties whose values are classes or properties (`crv:governsProperty`, `crv:cueFromProperty`, `crv:boundTo`, `crv:linkedVia`, `crv:expandsProperty`, `crv:summarizesProperty`, `crv:displayNameProperty`, `crv:seedsClass`, `crv:inferredProperty`, `crv:inferenceSubjectClass`) use OWL 2 punning, as in the TLV.

## Appendix B. Relationship-Type Vocabulary 1.2 (Turtle)

**Main part** (`rtv.ttl`). It is in OWL 2 EL. Version 1.2 moves the inverse, symmetric, and functional characteristics to the characteristics part (Section 9.3, D-30).

```turtle
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix rt:   <https://onto.example/std/rtv/> .

rt: a owl:Ontology ; owl:versionIRI <https://onto.example/std/rtv/1.2.0/> .

rt:relatesTo a owl:ObjectProperty ;
  skos:definition "Top relationship type. Every enterprise relationship specializes one of its subtypes."@en .

rt:hasPart a owl:ObjectProperty , owl:TransitiveProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:isPartOf a owl:ObjectProperty , owl:TransitiveProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:playsRole a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:isPlayedBy a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:appliesWithin a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:isContextFor a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:hasRelationshipWith a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:isPartyTo a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:hasParty a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:holds a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:refersTo a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:governedBy a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:supports a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:derivedFrom a owl:ObjectProperty , owl:TransitiveProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:classifiedAs a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo ; rdfs:range skos:Concept .
rt:identifiedBy a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:hasState a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:triggers a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:triggeredBy a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:precedes a owl:ObjectProperty , owl:TransitiveProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:locatedIn a owl:ObjectProperty , owl:TransitiveProperty ; rdfs:subPropertyOf rt:relatesTo .
rt:hasMeasure a owl:ObjectProperty ; rdfs:subPropertyOf rt:relatesTo .
```

**Characteristics part** (`rtv-characteristics.ttl`, Section 9.3). The full closure adds it. The fast profile does not use it.

```turtle
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix rt:   <https://onto.example/std/rtv/> .

<https://onto.example/std/rtv/characteristics/> a owl:Ontology ;
  owl:versionIRI <https://onto.example/std/rtv/characteristics/1.2.0/> .

rt:hasPart owl:inverseOf rt:isPartOf .
rt:playsRole owl:inverseOf rt:isPlayedBy .
rt:isPlayedBy a owl:FunctionalProperty .
rt:appliesWithin owl:inverseOf rt:isContextFor .
rt:hasRelationshipWith a owl:SymmetricProperty .
rt:isPartyTo owl:inverseOf rt:hasParty .
rt:triggers owl:inverseOf rt:triggeredBy .
```

## Appendix C. Tool Vocabulary 1.1 (Turtle and SHACL)

This appendix includes the output variant terms of Section 11.8, the schema digest of Section 11.3, and the system-of-record claim terms of Section 11.3.

```turtle
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix sh:   <http://www.w3.org/ns/shacl#> .
@prefix crv:  <https://onto.example/std/crv/> .
@prefix tlv:  <https://onto.example/std/tlv/> .

tlv: a owl:Ontology ;
  owl:versionIRI <https://onto.example/std/tlv/1.1.0/> ;
  rdfs:label "Tool Vocabulary"@en .

# ---------- Classes ----------
tlv:DataSourceTool a owl:Class ;
  skos:definition "An MCP tool or API operation that returns instance data for ontology classes. An agent selects it from a grounded class, calls it, and aligns the payload to the schema."@en .
tlv:Invocation a owl:Class ;
  skos:definition "The information that an agent needs to call a data source tool."@en .
tlv:McpInvocation a owl:Class ; rdfs:subClassOf tlv:Invocation .
tlv:HttpInvocation a owl:Class ; rdfs:subClassOf tlv:Invocation .
[] a owl:AllDisjointClasses ; owl:members ( tlv:McpInvocation tlv:HttpInvocation ) .
tlv:ToolInput a owl:Class ;
  skos:definition "An input that a data source tool needs, with the source of its value."@en .
tlv:InputSource a owl:Class .
tlv:OutputVariant a owl:Class ;
  skos:definition "The response shape of one data source tool for a set of request context concepts. A variant without a context concept is the default variant."@en .
tlv:PayloadMapping a owl:Class ;
  skos:definition "The mapping that turns a tool payload into triples of the schema, with provenance."@en .
tlv:SystemOfRecordClaim a owl:Class ;
  skos:definition "A statement of which tool has precedence for one property in one sub-domain scope."@en .

tlv:SessionContext a tlv:InputSource .
tlv:PriorToolOutput a tlv:InputSource .
tlv:QuestionSlotSource a tlv:InputSource .
tlv:AsOfTime a tlv:InputSource .

# ---------- Tool properties ----------
tlv:toolName a owl:DatatypeProperty ; rdfs:domain tlv:DataSourceTool ; rdfs:range xsd:string .
tlv:toolVersion a owl:DatatypeProperty ; rdfs:domain tlv:DataSourceTool ; rdfs:range xsd:string .
tlv:selectionOrder a owl:DatatypeProperty ; rdfs:domain tlv:DataSourceTool ; rdfs:range xsd:integer ;
  skos:definition "Tie-breaker for the call order when input dependencies do not decide the order."@en .
tlv:supportsAsOf a owl:DatatypeProperty ; rdfs:domain tlv:DataSourceTool ; rdfs:range xsd:boolean .
tlv:authorizationScope a owl:DatatypeProperty ; rdfs:domain tlv:DataSourceTool ; rdfs:range xsd:string .
tlv:boundToSubdomain a owl:ObjectProperty ; rdfs:domain tlv:DataSourceTool ; rdfs:range owl:Ontology .
tlv:providesInstancesOf a owl:ObjectProperty ; rdfs:domain tlv:DataSourceTool ; rdfs:range rdfs:Class ;
  skos:definition "A schema class whose individuals the tool returns. The value is a class IRI used as an individual (punning)."@en .
tlv:providedByTool a owl:ObjectProperty ; owl:inverseOf tlv:providesInstancesOf ;
  skos:definition "From a grounded class, the tool that returns its instances."@en .
tlv:providesProperty a owl:ObjectProperty ; rdfs:domain tlv:DataSourceTool ; rdfs:range rdf:Property .
tlv:propertyProvidedByTool a owl:ObjectProperty ; owl:inverseOf tlv:providesProperty .
tlv:hasInvocation a owl:ObjectProperty ; rdfs:domain tlv:DataSourceTool ; rdfs:range tlv:Invocation .
tlv:hasInput a owl:ObjectProperty ; rdfs:domain tlv:DataSourceTool ; rdfs:range tlv:ToolInput .
tlv:hasPayloadMapping a owl:ObjectProperty ; rdfs:domain tlv:DataSourceTool ; rdfs:range tlv:PayloadMapping .

# ---------- Output variant properties (Section 11.8) ----------
tlv:schemaDigest a owl:DatatypeProperty ; rdfs:domain tlv:DataSourceTool ; rdfs:range xsd:string ;
  skos:definition "The SHA-256 digest of the approved tool definition, written as sha256: followed by 64 lowercase hexadecimal digits."@en .
tlv:variantOfTool a owl:ObjectProperty ; rdfs:domain tlv:OutputVariant ; rdfs:range tlv:DataSourceTool .
tlv:hasOutputVariant a owl:ObjectProperty ; owl:inverseOf tlv:variantOfTool .
tlv:forContext a owl:ObjectProperty ; rdfs:domain tlv:OutputVariant ; rdfs:range skos:Concept ;
  skos:definition "A context concept that the request context must match for the variant to apply."@en .
tlv:responseShape a owl:ObjectProperty ; rdfs:domain tlv:OutputVariant ; rdfs:range sh:NodeShape .

# ---------- System-of-record claims ----------
tlv:claimsProperty a owl:ObjectProperty ; rdfs:domain tlv:SystemOfRecordClaim ; rdfs:range rdf:Property .
tlv:claimScope a owl:ObjectProperty ; rdfs:domain tlv:SystemOfRecordClaim ; rdfs:range owl:Ontology .
tlv:primarySource a owl:ObjectProperty ; rdfs:domain tlv:SystemOfRecordClaim ; rdfs:range tlv:DataSourceTool .
tlv:secondarySource a owl:ObjectProperty ; rdfs:domain tlv:SystemOfRecordClaim ; rdfs:range tlv:DataSourceTool .

# ---------- Invocation properties ----------
tlv:mcpServer a owl:DatatypeProperty ; rdfs:domain tlv:McpInvocation ; rdfs:range xsd:anyURI .
tlv:mcpToolName a owl:DatatypeProperty ; rdfs:domain tlv:McpInvocation ; rdfs:range xsd:string .
tlv:httpMethod a owl:DatatypeProperty ; rdfs:domain tlv:HttpInvocation ; rdfs:range xsd:string .
tlv:endpointPath a owl:DatatypeProperty ; rdfs:domain tlv:HttpInvocation ; rdfs:range xsd:anyURI .
tlv:apiSpecification a owl:DatatypeProperty ; rdfs:domain tlv:HttpInvocation ; rdfs:range xsd:anyURI .
tlv:operationId a owl:DatatypeProperty ; rdfs:domain tlv:HttpInvocation ; rdfs:range xsd:string .

# ---------- Input properties ----------
tlv:inputName a owl:DatatypeProperty ; rdfs:domain tlv:ToolInput ; rdfs:range xsd:string .
tlv:inputBoundTo a owl:ObjectProperty ; rdfs:domain tlv:ToolInput ; rdfs:range rdf:Property .
tlv:inputSource a owl:ObjectProperty ; rdfs:domain tlv:ToolInput ; rdfs:range tlv:InputSource .
tlv:fromSlot a owl:ObjectProperty ; rdfs:domain tlv:ToolInput ; rdfs:range crv:QuestionSlot .
tlv:isRequired a owl:DatatypeProperty ; rdfs:domain tlv:ToolInput ; rdfs:range xsd:boolean .

# ---------- Payload mapping properties ----------
tlv:mappingLanguage a owl:DatatypeProperty ; rdfs:domain tlv:PayloadMapping ; rdfs:range xsd:string .
tlv:mappingLocation a owl:DatatypeProperty ; rdfs:domain tlv:PayloadMapping ; rdfs:range xsd:anyURI .
tlv:responseSchema a owl:DatatypeProperty ; rdfs:domain tlv:PayloadMapping ; rdfs:range xsd:anyURI .

# ---------- Shape for tool descriptors (check V-26) ----------
tlv:DataSourceToolShape a sh:NodeShape ;
  sh:targetClass tlv:DataSourceTool ;
  sh:property [ sh:path tlv:toolName ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ] ;
  sh:property [ sh:path tlv:toolVersion ; sh:minCount 1 ; sh:maxCount 1 ] ;
  sh:property [ sh:path tlv:boundToSubdomain ; sh:minCount 1 ;
                sh:message "V-26: a tool binds to at least one sub-domain ontology." ] ;
  sh:property [ sh:path tlv:providesInstancesOf ; sh:minCount 1 ] ;
  sh:property [ sh:path tlv:providesProperty ; sh:minCount 1 ] ;
  sh:property [ sh:path tlv:hasInvocation ; sh:minCount 1 ; sh:maxCount 1 ;
                sh:or ( [ sh:class tlv:McpInvocation ] [ sh:class tlv:HttpInvocation ] ) ] ;
  sh:property [ sh:path tlv:hasPayloadMapping ; sh:minCount 1 ; sh:maxCount 1 ; sh:class tlv:PayloadMapping ] ;
  sh:property [ sh:path tlv:supportsAsOf ; sh:minCount 1 ; sh:datatype xsd:boolean ] ;
  sh:property [ sh:path tlv:authorizationScope ; sh:minCount 1 ] ;
  sh:property [ sh:path tlv:schemaDigest ; sh:minCount 1 ; sh:maxCount 1 ; sh:pattern "^sha256:[0-9a-f]{64}$" ;
                sh:message "V-26: a tool needs exactly one schema digest." ] ;
  sh:property [ sh:path tlv:hasInput ; sh:node tlv:ToolInputShape ] .

tlv:ToolInputShape a sh:NodeShape ;
  sh:property [ sh:path tlv:inputName ; sh:minCount 1 ; sh:maxCount 1 ] ;
  sh:property [ sh:path tlv:inputSource ; sh:minCount 1 ; sh:maxCount 1 ;
                sh:in ( tlv:SessionContext tlv:PriorToolOutput tlv:QuestionSlotSource tlv:AsOfTime ) ] ;
  sh:property [ sh:path tlv:isRequired ; sh:minCount 1 ; sh:datatype xsd:boolean ] .

# ---------- Shape for system-of-record claims (check V-26) ----------
tlv:SystemOfRecordClaimShape a sh:NodeShape ;
  sh:targetClass tlv:SystemOfRecordClaim ;
  sh:property [ sh:path tlv:claimsProperty ; sh:minCount 1 ; sh:maxCount 1 ] ;
  sh:property [ sh:path tlv:claimScope ; sh:minCount 1 ; sh:maxCount 1 ] ;
  sh:property [ sh:path tlv:primarySource ; sh:minCount 1 ; sh:maxCount 1 ; sh:class tlv:DataSourceTool ] ;
  sh:property [ sh:path tlv:secondarySource ; sh:class tlv:DataSourceTool ] .

# ---------- Shape for output variants (checks V-37 and V-38) ----------
tlv:OutputVariantShape a sh:NodeShape ;
  sh:targetClass tlv:OutputVariant ;
  sh:property [ sh:path tlv:variantOfTool ; sh:minCount 1 ; sh:maxCount 1 ; sh:class tlv:DataSourceTool ] ;
  sh:property [ sh:path tlv:responseShape ; sh:minCount 1 ; sh:class sh:NodeShape ] ;
  sh:property [ sh:path tlv:forContext ; sh:nodeKind sh:IRI ] .

tlv:McpInvocationShape a sh:NodeShape ;
  sh:targetClass tlv:McpInvocation ;
  sh:property [ sh:path tlv:mcpServer ; sh:minCount 1 ] ;
  sh:property [ sh:path tlv:mcpToolName ; sh:minCount 1 ] .

tlv:HttpInvocationShape a sh:NodeShape ;
  sh:targetClass tlv:HttpInvocation ;
  sh:property [ sh:path tlv:httpMethod ; sh:minCount 1 ; sh:in ( "GET" "POST" ) ] ;
  sh:property [ sh:path tlv:endpointPath ; sh:minCount 1 ] .
```

Some rules need SPARQL because they compare modules: an input with `tlv:PriorToolOutput` needs a `tlv:inputBoundTo` value, a question-slot input needs `tlv:fromSlot`, and every provided term is in a bound sub-domain. These are checks V-25 and V-27. The rules that compare variants with each other and with the tool contract need SPARQL. They are: one default variant for each tool, at most one context concept for each scheme in a variant, no two variants with the same context set, no ambiguous variant for a request context, and every path and target class of a response shape in the tool contract. These are checks V-37 and V-38.

## Appendix D. Annotation and governance vocabulary (Turtle)

```turtle
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix ent:  <https://onto.example/std/ent/> .

ent: a owl:Ontology ; owl:versionIRI <https://onto.example/std/ent/1.1.0/> .

ent:owner a owl:AnnotationProperty .
ent:steward a owl:AnnotationProperty .
ent:maturity a owl:AnnotationProperty .
ent:visibility a owl:AnnotationProperty .
ent:classifiedUnder a owl:AnnotationProperty .
ent:dataClassification a owl:AnnotationProperty .
ent:unit a owl:AnnotationProperty .
ent:agentGuidance a owl:AnnotationProperty .
ent:doNotConfuseWith a owl:AnnotationProperty .
ent:exampleQuestion a owl:AnnotationProperty .

ent:MaturityLevel a owl:Class .
ent:Provisional a ent:MaturityLevel .
ent:Release a ent:MaturityLevel .
ent:Deprecated a ent:MaturityLevel .

ent:Visibility a owl:Class .
ent:Published a ent:Visibility .
ent:Internal a ent:Visibility .

ent:DataClassification a owl:Class ;
  skos:scopeNote "The individuals come from the enterprise data classification scheme."@en .
ent:ClientConfidential a ent:DataClassification .
```

## Appendix E. Module manifest templates

**Canonical Entity Schema**

```yaml
module: "{{prefix}}"
partition: entity-schema
kind: canonical
iri: "https://onto.example/dom/{{domain}}/{{prefix}}/"
version: "0.1.0"
domain: "{{domain id}}"
partitioning_nodes:
  - "{{level-2 node IRI}}"
owner: "{{domain owner}}"
steward: "{{domain steward}}"
maturity: Provisional
test_only: false
purpose: "{{why the module exists}}"
scope: "{{what is in and out of scope}}"
intended_users:
  - "{{user group or agent}}"
competency_questions:
  - "{{test ID}}"
imports:
  - "https://onto.example/std/core/{{version}}/"
  - "https://onto.example/std/rtv/{{version}}/"
characteristics_part: "{{prefix}}-characteristics.ttl"   # omit when the module has no characteristics (Section 9.3)
runtime_profile: OWL2_RL
```

**Canonical Rule Schema**

```yaml
module: "{{prefix}}r"
partition: rule-schema
kind: canonical
iri: "https://onto.example/dom/{{domain}}/{{prefix}}r/"
version: "0.1.0"
domain: "{{domain id}}"
owner: "{{domain owner}}"
imports:
  - "https://onto.example/dom/{{domain}}/{{prefix}}/{{version}}/"
  - "https://onto.example/std/crv/{{version}}/"
rule_types: []
hint_types: []
question_slots: []
```

**Sub-domain (worked example, test fixture)**

```yaml
module: t-hwp
test_only: true
partition: entity-schema
kind: subdomain
subdomain_kind: FINER_SUBJECT_AREA
depth: 1
iri: "https://onto.example/test/sub/household-wealth-planning/hwp/"
version: "0.1.0"
primary_domain: advice-and-planning
parents:
  primary: "https://onto.example/test/dom/planning/fpl/0.1.0/"
  secondary:
    - "https://onto.example/test/dom/party/hh/0.1.0/"
    - "https://onto.example/test/dom/account/acct/0.1.0/"
    - "https://onto.example/test/dom/holdings/hld/0.1.0/"
    - "https://onto.example/test/dom/tax/tax/0.1.0/"
steward: "{{sub-domain steward}}"
maturity: Provisional
```

**Output variant module**

```yaml
module: "{{prefix}}tv.{{ToolName}}.{{variant}}"
partition: output-variant
kind: output-variant
iri: "https://onto.example/bind/{{provider}}/{{binding}}/variant/{{ToolName}}/{{variant}}/"
version: "0.1.0"
binding: "https://onto.example/bind/{{provider}}/{{binding}}/"
tool: "{{ToolName}}"
default: false            # true for the default variant. It then has no contexts.
contexts:                 # at most one concept for each context scheme
  segment: "{{context concept IRI}}"
  channel: "{{context concept IRI}}"
  jurisdiction: "{{context concept IRI}}"
owner: "{{data provider}}"
imports:
  - "https://onto.example/bind/{{provider}}/{{binding}}/{{version}}/"
  - "https://onto.example/std/tlv/{{version}}/"
maturity: Provisional
```

**Context scheme**

```yaml
module: "ctx-{{dimension}}"
partition: taxonomy-scheme
kind: context-scheme
role: REFERENCE
dimension: "{{segment|channel|jurisdiction}}"
iri: "https://onto.example/tax/ctx-{{dimension}}/"
version: "0.1.0"
owner: "{{scheme owner, PH-19}}"
source: "{{source system and format}}"
maturity: Provisional
```

**Provider binding module (worked example, test fixture)**

```yaml
module: t-hwpt
test_only: true
partition: provider-binding
kind: subdomain-binding
iri: "https://onto.example/test/bind/example-provider/household-planning/"
version: "0.1.0"
subdomains:
  - "https://onto.example/test/sub/household-wealth-planning/hwp/"
owner: "{{data provider}}"
imports:
  - "https://onto.example/test/sub/household-wealth-planning/hwp/0.1.0/"
  - "https://onto.example/std/tlv/1.1.0/"
tools:
  - CustomerProfile
  - WealthPlanning
  - AccountData
mappings:
  - mappings/customer-profile.rml.ttl
  - mappings/wealth-planning.rml.ttl
  - mappings/account-data.rml.ttl
mapping_language: "{{PH-15}}"
instance_iri_policy: "{{PH-10}}"
recorded_samples:            # synthetic values only; used by check V-40
  - samples/customer-profile/*.json
  - samples/wealth-planning/*.json
  - samples/account-data/*.json
recorded_tool_definitions:   # used to compute tlv:schemaDigest
  - definitions/*.json
```

**Product-domain view**

```yaml
module: "{{prefix}}v"
partition: product-view
kind: product-domain-view
iri: "https://onto.example/product/{{product-domain}}/view/"
version: "0.1.0"
owner: "{{product owner}}"
uses:
  - "{{canonical or sub-domain module version IRI}}"
maturity: Provisional
test_only: false
```
