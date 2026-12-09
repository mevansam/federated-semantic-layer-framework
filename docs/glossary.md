# Glossary

## Terms, acronyms, and identifiers used in the semantic layer governance specifications

This glossary supports these documents:

- [Ontology Design Specification](./ontology-design-spec.md)
- [Governance and Tooling Design Specification](./governance-tooling-design-spec.md)
- [Repository Design Specification](./repository-design-spec.md)
- [Test Design Specification](./test-design-spec.md)
- [Agent skills and agents design specification](./agent-skills-design-spec.md)
- [Bootstrap build plan](./bootstrap-build-plan.md)
- [Adopter phase guide](./adopter-phase-guide.md)
- [Financial-services domain pack](./domains/financial-services/fs-domain-spec.md)
- [Decision register](./decisions.md)
- [Open items read-out](./open-items-readout.md)

The glossary follows ASD-STE100 Simplified Technical English. If a definition here differs from a specification, the specification is correct. Tell the document owner so that the glossary can be corrected.

## Table of contents

- [1. Acronyms and abbreviations](#1-acronyms-and-abbreviations)
- [2. Ontology and knowledge graph terms](#2-ontology-and-knowledge-graph-terms)
- [3. Standards layer terms](#3-standards-layer-terms)
- [4. Taxonomy terms](#4-taxonomy-terms)
- [5. Rule and reasoning terms](#5-rule-and-reasoning-terms)
- [6. Domain, product, and provider terms](#6-domain-product-and-provider-terms)
- [7. Governance and lifecycle terms](#7-governance-and-lifecycle-terms)
- [8. Build, release, and graph load terms](#8-build-release-and-graph-load-terms)
- [9. External standards and tools](#9-external-standards-and-tools)
- [10. Identifier conventions](#10-identifier-conventions)

---

## 1. Acronyms and abbreviations

| Acronym | Full form | Short meaning |
|---|---|---|
| ABox | Assertion box | The instance part of an ontology: individuals and facts. |
| API | Application programming interface | A defined way for software to ask another system for data or actions. |
| ASD-STE100 | Aerospace and Defence Simplified Technical English | The writing standard for these documents. |
| BPMN | Business Process Model and Notation | An OMG standard to model process steps and their order. |
| CI | Continuous integration | A build and test run on each change. In this framework, a run of the pipeline command (`scripts/ci-run`, or `tools/check` in the distribution repository), which a person, a Git hook, a scheduler, or a CI service starts (Governance REQ-CI-1). |
| CRV | Common Rule Vocabulary | The meta-model for knowledge rules. |
| DCAT | Data Catalog Vocabulary | A W3C vocabulary for datasets and data services. |
| DEP | Dependency rule | A rule on which module can import which module (for example, DEP-13). |
| DCO | Developer Certificate of Origin | A sign-off line on each commit. The contributor states the right to submit the change. The distribution requires it (Q32). |
| DL | Description logic (OWL 2 DL) | The full OWL reasoning level. |
| DMN | Decision Model and Notation | An OMG standard for decision tables and logic. |
| EDM Council | Enterprise Data Management Council | The owner of FIBO. |
| EKG/MM | Enterprise Knowledge Graph Maturity Model | An industry maturity model for enterprise knowledge graphs, from the EKGF. |
| EL | OWL 2 EL profile | A fast OWL subset. The fast reasoning profile uses it. |
| FEEL | Friendly Enough Expression Language | The expression language of DMN. |
| FIBO | Financial Industry Business Ontology | An industry ontology for financial concepts. |
| IRI | Internationalized Resource Identifier | The unique identifier of a term, module, or graph. |
| LENS | (taxonomy role, not an acronym) | A taxonomy that classifies items without deciding ownership. See Section 4. |
| LOT | Linked Open Terms | An ontology engineering methodology. Each iteration starts from requirements and competency questions. |
| MCP | Model Context Protocol | A protocol that lets an agent call tools. |
| OBQC | Ontology-based query check | A runtime check of an agent query against the ontology. A secondary control in this design (D-22). |
| ODK | Ontology Development Kit | A toolkit image design for ontology pipelines. |
| ODR | Ontology Decision Record | The record of a governance decision. |
| OMG | Object Management Group | The standards body of BPMN, DMN, and the Commons library. |
| OOPS! | OntOlogy Pitfall Scanner | A catalog of common modeling errors. |
| OSI | Open Semantic Interchange | An industry specification to exchange semantic-layer metric and dimension definitions between tools. |
| OWL | Web Ontology Language | A W3C language for ontology axioms. |
| OWL 2 RL | OWL 2 Rule Language profile | A subset of OWL that rule engines can run efficiently. |
| PD | Detailed Design Specification | The runtime platform design (version 2.2). |
| PROV-O | Provenance Ontology | A W3C vocabulary to record the origin of data. |
| RDF | Resource Description Framework | The W3C triple data model. |
| RDFS | RDF Schema | A basic W3C vocabulary for classes and properties. |
| REQ | Requirement | A numbered requirement in a specification (for example, REQ-TAX-8). |
| RTV | Relationship-Type Vocabulary | The small set of top-level relationship types. |
| SHACL | Shapes Constraint Language | A W3C language to validate RDF data. |
| SKOS | Simple Knowledge Organization System | A W3C vocabulary for taxonomies and thesauri. |
| SPARQL | SPARQL Protocol and RDF Query Language | The query language for RDF. |
| SSSOM | Simple Standard for Sharing Ontological Mappings | A format for mapping records. |
| TBox | Terminology box | The schema part of an ontology: classes, properties, and axioms. |
| TC | Test case identifier | The pattern `TC-{prefix}-{kind}-{nnn}`. |
| TLV | Tool Vocabulary | The meta-model that describes data source tools. |
| TSV | Tab-separated values | A plain-text table format. SSSOM files use it. |
| W3C | World Wide Web Consortium | The owner of RDF, OWL, SKOS, SHACL, SPARQL, DCAT, and PROV-O. |
| WP | Work package | A unit of build work. WP-G is for governance tools. WP-O is for ontology content. |

---

## 2. Ontology and knowledge graph terms

| Term | Meaning |
|---|---|
| Ontology | A formal model of the meaning of things in a subject area. It has classes, properties, and axioms. |
| Class | A group of things with shared meaning, for example Account. |
| Property | A named link between two things, or between a thing and a value. |
| Axiom | A logical statement in an ontology. A reasoner can use it. |
| Individual | One specific thing, for example one account. |
| Triple | One RDF statement: subject, predicate, object. |
| Quad | A triple with the name of its graph. N-Quads is a text format for quads. |
| Named graph | A set of triples that has its own IRI. The platform uses named graphs to keep ownership, version, and maturity. |
| Knowledge graph | A connected set of triples that agents can query. In this design it holds the governed semantic model. |
| Triple store | A database for triples. It supports SPARQL. |
| TBox | See Section 1. |
| ABox | See Section 1. |
| Characteristics part | The second file of a module. It holds only the inverse, symmetric, functional, and similar property axioms that are not in OWL 2 EL (D-30). |
| OWL 2 datatype map | The datatypes that OWL 2 reasoners support. `xsd:date` is not in it; Ontology Table 13-1 lists the approved exceptions (D-31). |
| EL closure | The main parts of a module and its imports, without characteristics parts. The fast reasoning profile uses it. |
| Full closure | The main parts and the characteristics parts of a module and its imports. The full and RL profiles, the graph build, and the runtime use it. |
| Working ABox | The temporary graph of facts that an agent builds for one question from tool outputs. It is not part of the enterprise ontology. |
| Effective contract | The classes and properties that a tool gives for one request: the response shapes of the selected output variant, or the tool contract when the tool has no variants. The runtime plans tool calls with it. |
| Schema digest | The SHA-256 digest of the approved tool definition, stored in `tlv:schemaDigest`. The runtime does not call a tool whose live definition has a different digest. |
| Test namespace | The reserved IRI space `{base}test/` for test fixtures. A module in it has `test_only: true` and cannot enter a release. |
| Recorded sample | A synthetic sample payload of a tool, stored in the provider binding. Check V-40 runs it through the payload mapping. |
| Use-case register | The registry list of business use cases, each with an owner and the competency questions that prove it. |
| Reasoner | A program that finds logical consequences of axioms and checks that the axioms are consistent. |
| Inferred graph | The named graph that holds triples a reasoner derived. It is separate from the source graphs. |
| Punning | The use of one IRI for two kinds of thing. OWL 2 permits it. The CRV and the TLV use it on purpose: a class IRI is also the value of a property such as `tlv:providesInstancesOf`. The design forbids one kind only: one IRI as both a SKOS concept and an OWL class or property (check GL-03). |
| Alignment | A governed link between an enterprise term and an external standard term. |
| Crosswalk | An approved link between concepts of two taxonomies. |
| Competency question | A question that the ontology must answer. A test checks it with SPARQL. |
| Test case | One executable check of one claim, with an expected result. It has one kind (`cq`, `entail`, `shape`, and others). |
| Test manifest | The `manifest.yaml` file that lists every test of a module with its kind, level, data, and expected result. |
| Violation query | A SPARQL SELECT that matches violations of a rule. An empty result passes. |
| Entailment test | A test that checks that a fact follows from the axioms. A non-entailment test checks that a wrong fact does not follow. |
| Closure graph | The module, its imports, the test data, and the triples that a reasoner infers. Entailment tests run on it. |
| Closed data set | A test data set that is complete, so that a missing fact is a false fact for that test. |
| Inheritable test | A parent test that a sub-domain SHALL re-run against its own closure. |
| Starter test | A test that a generator creates. The owner completes the expected result. |
| Reasoning profile | The reasoner level of a test: `none`, `fast` (OWL 2 EL), `full` (OWL 2 DL), or `rl` (OWL 2 RL projection). |
| Test coverage | The share of published terms that a passing test uses. |
| Quarantined test | A test that is paused with an owner, a reason, and an expiry date. |
| Semantic diff | A comparison of two versions of a module that shows changed meaning. |
| Entity Schema | The part of the TBox that defines business entities, attributes, and relationships. |
| Rule Schema | The part of the TBox that defines the rule types and hint types of a domain. It uses the CRV. |
| Enterprise core | The shared classes that every domain uses with one meaning, for example person, account, and monetary amount. |
| Base IRI | The first part of every enterprise IRI. Placeholder PH-01 holds it. It is not decided yet. |

---

## 3. Standards layer terms

The standards layer is the top set of modules that every domain builds on. The standards governance team owns it.

| Term | Meaning |
|---|---|
| Standards layer | The enterprise core, RTV, CRV, TLV, and the annotation vocabulary (`ent:`). |
| RTV (Relationship-Type Vocabulary) | The small set of top-level relationship types. Each relationship in a domain is a specialization of one of them. Prefix `rt:`. |
| CRV (Common Rule Vocabulary) | The meta-model for knowledge rules: business rules and reasoning hints. Every domain Rule Schema builds on it. Prefix `crv:`. |
| TLV (Tool Vocabulary) | The meta-model that describes data source tools (MCP tools and APIs): which classes and properties they return, which inputs they need, and how to call them. Prefix `tlv:`. |
| Annotation vocabulary (`ent:`) | Governance annotations: owner, steward, maturity, visibility, data classification, and agent guidance. |
| Taxonomy navigation vocabulary (`nav:`) | Terms for intent navigation profiles. It gives discovery links, not logical axioms. |
| External extraction module | A module that holds a controlled extract of an external ontology, for example of the foundation ontology or an industry reference ontology. Prefix `ext-{name}:`. |
| Alignment module | A module that holds the approved links between enterprise terms and external terms. Prefix `aln-{name}:`. |
| Tool descriptor | An individual of `tlv:DataSourceTool`. It describes one MCP tool or API operation. |
| Payload mapping | A mapping from the fields of a tool response to ontology terms. It stays in the provider binding module. |

---

## 4. Taxonomy terms

| Term | Meaning |
|---|---|
| Taxonomy | A classification of concepts in a hierarchy. In this design a taxonomy is a SKOS concept scheme. It is not an OWL class hierarchy. |
| Concept scheme | A `skos:ConceptScheme`: a set of SKOS concepts with labels and links. |
| Concept | A `skos:Concept`: one item in a taxonomy. |
| Taxonomy hub | The registry that records source taxonomy owners and versions, holds approved crosswalks, and assembles approved schemes for release. It does not change source ownership. The hub is open to new taxonomies. |
| PARTITIONING | The role of the one taxonomy that decides domain boundaries and ownership: the enterprise subject-area taxonomy. There is exactly one. |
| LENS | A taxonomy role. A lens taxonomy classifies items for navigation, agent grounding, and impact analysis. It does not decide ownership. There can be many. Examples: business capabilities, customer intents, data concepts, product catalog. |
| REFERENCE | A taxonomy role. A reference scheme holds controlled values used in data and rules, for example account types or risk bands. |
| EXTERNAL | A taxonomy role. An external scheme is an industry classification kept for interoperability, for example ISO 4217. |
| Partition overlay | A council-approved adjustment of the source partitioning taxonomy for ontology purposes. The hub keeps it as separate data. The source taxonomy does not change (REQ-TAX-5). |
| Intent concept | A SKOS concept that represents a customer job or intended outcome (a verb-based taxonomy). It is not a fact about a customer. |
| Intent (job to be done) | What a customer wants to do with a product or service. |
| Data concept | A SKOS concept that classifies an information subject for discovery (a noun-based taxonomy). The canonical Entity Schema keeps the business meaning. |
| Intent navigation profile | A governed set of links from one intent to capabilities, product views, ontology terms, data concepts, and approved scopes. It guides discovery. It is not evidence. |
| Process model | A BPMN model of ordered activities and branches. It holds journey sequence. SKOS hierarchy never holds sequence. |
| Data asset | A dataset or data service in an approved catalog. It is not a business term and not a provider field mapping. |
| Data model element | An item that the enterprise data model metadata source exposes. A logical element is a semantic model, dimension, measure, or metric. A physical element is a database, schema, table, view, or column. |
| Mapping record | One reviewed link from a source item (for example a data concept) to a target (for example a canonical class). It has a relation, a justification, and review data. |
| Mapping set | A versioned file of mapping records (SSSOM TSV). |
| Broader / narrower | The SKOS links `skos:broader` and `skos:narrower`. They show hierarchy of meaning. They do not mean subclass or sequence. |
| Context scheme | A REFERENCE concept scheme for one dimension of request context: segment, channel, or jurisdiction. A context concept is not a permission. |
| Product-domain view | A selection of published terms and sub-domain scopes that one product or service uses. It has no OWL axiom (Ontology Design Specification Section 16.7). |

---

## 5. Rule and reasoning terms

| Term | Meaning |
|---|---|
| Knowledge rule | A governed statement stored as data in the knowledge graph and retrieved with the facts that it governs. It is a business rule or a reasoning hint. |
| Business rule | A knowledge rule that the business, a regulator, a contract, or a product owns: a constraint, derivation, decision, state transition, or policy. |
| Reasoning hint | A knowledge rule that tells an agent how to retrieve or present facts. It has no business authority. Examples: answer guideline, context gap, expansion hint. |
| Rule type / hint type | A class in a Rule Schema that defines one kind of rule or hint. |
| Rule instance / hint instance | One individual rule or hint. It is ABox content. |
| Rule catalog | The governed set of rule instances and hint instances of a domain or sub-domain. |
| Hint catalog | The governed set of reasoning hint instances. |
| Template (rule or hint) | The SHACL shape that each instance of a rule type or hint type must conform to. It has valid and invalid samples (checks V-08 and V-09). |
| Module template | The starting Turtle file and manifest for a new module (Ontology Design Specification Part E and Appendix E). |
| Executable | A generated artifact that runs a rule: SHACL shapes, DMN, a formula contract, or a transition table. |
| Retrieval route | A property of a knowledge rule that says when the runtime retrieves the rule for a question: a governed property in the working ABox, a cue phrase in the question, a value of a named property in the question, or always. |
| Aggregation function | A function (`crv:Sum`, `crv:Count`, `crv:Min`, `crv:Max`) that turns the values of a multi-value formula input into one value (D-28). |
| Question slot | A value that a formula reads from the question, for example "the amount of cash to raise". It has a value kind and cue words. Its evidence is the question. |
| Expansion round | One step in which an agent adds facts to the working ABox. P-16 limits the number. |

---

## 6. Domain, product, and provider terms

| Term | Meaning |
|---|---|
| Domain | A subject area of the business with one accountable owner. |
| Canonical domain ontology | An ontology that holds the enterprise-wide meaning for part of a domain. It does not refer to any source system. |
| Sub-domain ontology | An ontology that specializes one or more canonical ontologies for a line of business, product family, finer subject area, or regional variant. It is the line of sight to data providers. |
| Product domain | A product or service area. A product domain composes canonical and sub-domain terms. It does not own meaning. |
| Product-domain view | A product or service view that composes published terms from canonical or sub-domain ontologies. It is a consumer view. It is not an ontology and not an ownership boundary. |
| Federated | Owned and changed by separate domain, sub-domain, and product teams, and published into one enterprise ontology. |
| Claim of canonical scope | A system-of-record claim whose scope is a canonical ontology. It states which source has precedence for a property across the sub-domains of that canonical ontology. Only the primary domain owner approves it (REQ-LOS-3, Q26). |
| Framework base IRI | `{framework-base}`. The one IRI space of the framework vocabularies (RTV, CRV, TLV, `ent`, and `nav`). It does not depend on the enterprise base IRI (D-50, REQ-NS-7). |
| Call graph | The named graph that holds the triples of one tool call. PROV-O triples about the graph, inside it, record the tool, tool version, call identifier, retrieval time, and as-of time (D-51, REQ-TLV-16). |
| JVM runner | The `onto-jvm` program of the toolkit image. Python CLIs call every JVM tool through it (REQ-TK-2, Governance Appendix I). |
| Output envelope | The JSON structure that every headless skill output follows (Agent skills and agents design specification, Section 7.5). |
| Base rendering | The step of `onto-gov init`, `upgrade`, and `rebase` that replaces the token `{base}` in template-owned and pack-owned files with the enterprise base, before digests are compared (REQ-UPG-8, REQ-UPG-9). |
| Stage gate | The check at the end of a Phase 0 stage: `onto-gov phase check 0 --stage n` (REQ-GATE-4). |
| Call envelope | The JSON object that holds a tool payload and the call values (tool, tool version, call identifier, retrieval time, as-of time). The payload mapping reads provenance from it (REQ-TLV-13). |
| Mapping function list | The functions that a released payload mapping may use. The template keeps the list, with tests for each function (REQ-TLV-14). |
| Shared | Owned by the enterprise (standards, hub, shared taxonomies). Used by all domains. |
| Provider binding module | A module that holds tool descriptors, payload mappings, provider profiles, and system-of-record claims for one or more sub-domain scopes. The data provider owns it. A product-domain folder may store it. |
| Provider profile | The constraint rules that a data provider owns. They validate the data that the provider tools return. |
| System-of-record claim | A statement that a tool is the primary source of one property in one sub-domain scope (`tlv:SystemOfRecordClaim`). Its value has precedence over the values of secondary sources. |
| Identity resolution tool | A tool that returns the enterprise identifier for a source key, so that the mappings of other tools mint the same instance IRI (REQ-TLV-5, PH-10). |
| Data provider | The team or system that supplies data through a tool or API. |
| Line of sight | The traceable link from a user-facing term through a sub-domain term to a data provider tool. Check V-25 enforces it. |
| Request context | The values that describe who asks and how, for one request: segment, channel, and jurisdiction. The runtime takes them from the session. They are not facts in the graph. |
| Context scheme | A SKOS concept scheme for one dimension of request context (`ctx-segment`, `ctx-channel`, `ctx-jurisdiction`). It is separate from the intent and journey schemes. |
| Context dimension | One kind of request context: segment, channel, or jurisdiction. |
| Output variant | A named response shape of a tool for a set of context concepts. It only narrows the tool contract. The data provider owns it. |
| Default variant | The output variant of a tool with no context. The runtime uses it when no other variant matches. |
| Response shape | A SHACL Core shape that states which properties a tool response can have in an output variant. |
| Tool contract | The properties and classes that a tool descriptor says the tool provides. |
| Entitlement boundary | The rule that access decisions stay outside the ontology. A response shape is not an access control. |
| Scope | An approved sub-domain scope: the set of sub-domain terms that a binding or profile may use. |

---

## 7. Governance and lifecycle terms

| Term | Meaning |
|---|---|
| Enterprise Ontology Council | The forum that decides cross-domain conflicts and approves changes to the standards layer, the partitioning taxonomy, and rule overrides. |
| Standards governance team | The team that owns the standards layer, modeling standards, and the check catalog. |
| Authoritative source | The one place where a governance field (owner, version, maturity, and others) is written. The registry and other copies take the value from it (REQ-GM-2, Governance Table 19-1). |
| Ontology platform team | The team that builds and runs the pipelines, the registry, the taxonomy hub, the detectors, the workflow integration, and the release publisher. |
| Domain owner | The accountable owner of a domain. Approves canonical terms and new rule types. |
| Domain steward | Authors the canonical modules and reasoning hints of a domain. Triages findings. Writes definitions and agent guidance. |
| Sub-domain steward | Authors one sub-domain: both partitions, its rule instances with the rule owners, and its hints. |
| Governed item | A term, rule type, hint type, rule instance, hint instance, tool descriptor, mapping, system-of-record claim, taxonomy version, or module. |
| Module | One versioned unit of ontology content with a Turtle file and a `manifest.yaml`. |
| Registry | The governance database of modules, owners, versions, and links. |
| Maturity | The lifecycle level of an item. See Table below. |
| Finding | The result of a check or detector that needs action: a violation, a conflict, or an ambiguity. |
| Work item | A tracked task with an owner and a due date, created from a finding or a request. |
| Module check | A check that runs on one module and its imports, on each pull request. |
| Enterprise check | A check that runs on the integration build of all candidate modules. |
| Ontology Decision Record (ODR) | The record of a governance decision. |
| Parameter | A governance value that the named owner decides, for example a review time. Identifier P-nn. |
| Placeholder | A value that the specification does not set, for example the base IRI. Identifier PH-nn. |
| Fail closed | A tool stops and reports the missing value. It does not use a default. |
| Runtime change class | The effect of a change on the runtime: C1 cosmetic, C2 behavioral, C3 semantic. |
| Semantic versioning | The version rule MAJOR.MINOR.PATCH. A MAJOR change breaks consumers. |
| Deprecation | The period when an item is still usable by existing consumers but not for new use. |
| Tombstone | The page that an IRI resolves to after the item is retired. |
| Conflict / ambiguity | A conflict is a clash of two governed items (for example duplicate definitions). An ambiguity is a risk of misreading (for example one word with two meanings). Section 13 of the governance specification lists the types. |

**Maturity and lifecycle states**

| State | Meaning |
|---|---|
| PROPOSED | A change request exists. |
| DRAFT | The owner accepted the request. The author is working. |
| IN_REVIEW | A pull request is open. Checks run. |
| PROVISIONAL (`ent:Provisional`) | Checks passed and the owner approved. For development and test consumers only. |
| RELEASE (`ent:Release`) | Release criteria met. All consumers can use it. |
| DEPRECATED | Replaced or withdrawn. Existing consumers only. |
| RETIRED | Nobody can use it. The IRI resolves to a tombstone. |
| REJECTED | The owner or council declined the request. |

---

## 8. Build, release, and graph load terms

| Term | Meaning |
|---|---|
| Toolkit image | The one versioned container image that runs in every pipeline. It has the version of the template (D-44). |
| File ownership class | Template-owned, pack-owned, or enterprise-owned. It states which files `onto-gov upgrade` may change (Governance Table 25-6). |
| Agent skill | A folder with a `SKILL.md` file in the Agent Skills format. It holds the steps, scripts, and templates of one task. Its source is in `source/skills/`; `onto-agent render` generates it for each coding agent target. The template skills are named `onto-*` (D-45). |
| Agent (role assistant) | A coding-agent configuration for one role, with a set of skills and a limited write scope, for example `onto-domain-modeler`. Repository controls enforce its scope (REQ-AGD-3). |
| Coding agent target | A coding agent that `onto-agent render` generates skill and agent files for: Claude Code, the Grok Build desktop app, the Grok Build terminal app, or GitHub Copilot (Q36). `source/agents/targets.yaml` lists the folders that each one reads. |
| `AGENTS.md` | The instruction file at the repository root that Claude Code, Grok Build, and GitHub Copilot read (REQ-PKG-6). |
| Grok Build | A coding agent with two apps: the desktop app (named Cursor until 2026-11-30) and the terminal app (`grok`). The two apps read different folders, so `onto-agent render` has one target for each (D-46). |
| Headless run | A run of a skill without a person (the `agents` pipeline), through `onto-agent run` and the AI runner adapter. It is advisory (REQ-HL-1). |
| Input bundle | The deterministic inputs of a headless run (reports, diffs, registry extracts) that the CLIs prepare before the model runs. |
| Source model | The intermediate format that the source extractors of `onto-from-code` write: entities, fields, relations, enums, and endpoints, with source locations. |
| Coverage report | The list of files that a run of `onto-from-code` read, recognized, and skipped, with the reasons (REQ-SRC-7). |
| Extractor plug-in | An enterprise extractor for another source type, in `extensions/extractors/`. It writes the source model and passes its contract tests (REQ-SRC-8). |
| Pipeline command | `scripts/ci-run <pipeline>` of the template (`pr`, `integration`, `release`, `agents`), or `tools/check` of the distribution repository. Every check, gate, and release step runs through it, with or without a CI service (Governance REQ-CI-1). |
| Run report | The file that each run of `scripts/ci-run` writes: pipeline, commit, date, image digest, clean-tree flag, and the result of each check (Governance REQ-CI-3). |
| Git hook | A script that Git runs on the machine of the person who commits, for example before a commit or a push. `onto-gov hooks install` sets the hooks of the template; they can be skipped, so they are a safety net, not a control (Governance REQ-CI-4). |
| CI wrapper | An optional file for one CI service, in `ci/github/` or `ci/jenkins/`, that only calls `scripts/ci-run`. `onto-gov ci install <service>` puts it in place (Governance REQ-CI-2). |
| Template self-test | `onto-gov selftest`: copies the repository to a temporary folder, runs `onto-gov init` with each pack and with no pack, and runs the full pipeline in each copy. `scripts/ci-run` runs it in a repository that is not initialized (REQ-DIST-5). |
| Interim council | The people whom the sponsor names to accept the Stage 0 decisions of Phase 0, before the semantic governance council is chartered in Stage 1. The charter confirms their decisions. |
| Template repository | The separate GitHub template repository, `{template-repository}`, to which each template release copies `bootstrap-build/`. Nobody changes it directly (REQ-DIST-1, REQ-DIST-2). |
| Template lock file | `governance/template.lock`. It records the template and pack versions and a digest of each template-owned and pack-owned file (REQ-UPG-1). |
| Module pipeline | The pipeline that runs module checks on each pull request. |
| Integration pipeline | The pipeline that merges all candidates and runs enterprise checks. |
| Candidate | A merged module version that waits for an enterprise release. |
| Enterprise release | A signed, versioned assembly of approved modules. Production agents use only enterprise releases. |
| Release train | The regular cycle that assembles enterprise releases. |
| Cut-off | The point when the release publisher stops taking new candidates. |
| Release publisher | The tool that assembles, filters, signs, and publishes a release. |
| Agent view | A derived view of a release for agents: OWL 2 RL projection, rule and hint catalog views, tool descriptor view, product-domain views, and lexicon. |
| OWL 2 RL projection | The part of the merged ontology that a rule engine can run. |
| Lexicon | The list of terms, labels, synonyms, and disambiguation entries for matching user words. |
| Graph builder | The program `onto-graph build`. It makes graph files and a manifest from the release input. |
| Graph loader | The program `onto-graph load`. It loads graph files into a triple store, checks them, and promotes them. |
| Graph manifest | The file that lists every named graph of a release, with kind, version, owner, maturity, and hash. |
| Graph kind | The type of a named graph: `tbox`, `rules`, `taxonomy`, `mapping`, `profile`, `view`, `binding`, `meta`, or `inferred`. |
| Staging dataset | A temporary dataset where the loader loads and checks graphs before it promotes them. |
| Promotion | The step that makes a checked release graph set live. |
| Integration graph | The graph that includes Provisional content. Enterprise checks use it. |
| Release graph | The graph that includes only Release-maturity content. Agents use it. |
| Query pack | A set of SPARQL queries with tests. Agents and checks use it. |
| End-to-end fixture | A small, complete sample model that tests the whole pipeline. |
| Worked example | The financial-services sample domain (household wealth planning). It is the fixture of the financial-services Phase 0 build. |
| Reference fixture | The small domain-neutral fixture of the template (service agreements). It proves every tool. |
| Domain pack | The industry decisions and content of an enterprise Phase 0, for example the financial-services pack. |
| Core extension | A module of a domain pack with industry classes that are subclasses of the neutral core (REQ-CORE-4). |
| Foundation ontology | An upper or mid-level ontology that the neutral core adopts or aligns to (Q27). |
| Industry reference ontology | An ontology of one industry that a core extension or a canonical ontology adopts or aligns to (Q28). |
| Bootstrap-build template | The base repository that the distribution ships. An enterprise creates its repository from it with `onto-gov init`. |
| Track A, Track B | Track A builds the template once. Track B is the work of one enterprise with the template, phase by phase (D-33). |
| Stage runbook | A file `docs/build/stage-a<N>.md` that gives a coding agent the interview questions, the sections to read, the checkpoints, and the acceptance commands of one Track A stage. The bootstrap build plan is its source and wins when they disagree (REQ-RUN-1). |
| License allowlist | The licenses that a component of the toolkit image may have. The framework owner sets it at Stage A1 (`docs/build/framework-inputs.yaml`). The license check of the template fails any other license; no component is exempt (Governance REQ-LIC-2). |
| Build settings file | The file `docs/build/build-settings.yaml`. It records how the Track A build proceeds: the release branch, the integration branch, the stage branch pattern, the review mode, the coding agent, the models, and the local tools. The setup runbook `docs/build/setup.md` fills it once, before Stage A0. |
| Integration branch | The branch of the distribution repository that collects the Track A stages. Each stage branch starts from it and merges into it. After Stage A11, the owner merges it into the release branch (REQ-RUN-4). |
| Build state file | The file `docs/build/build-state.yaml`. It records the status of each Track A stage and checkpoint, so that a coding agent can continue in a new session. |
| Framework inputs file | The file `docs/build/framework-inputs.yaml`. It records the values that the framework owner supplies to Track A, with the date and who gave them. It holds no credentials. |
| Checkpoint | A part of a Track A stage that a coding agent builds, tests with one command, and commits before it continues. |
| Common tooling layer | The standalone validation tools and CLIs, and the workflows with their adapters, that every enterprise uses (Governance Section 25). |
| Reference adapter | A file-based implementation of an adapter interface. The template ships one for each interface. |
| Decision file | `governance/decisions.yaml`: the outcomes of the enterprise decisions, each with an ODR (D-34). |
| Phase gate | `onto-gov phase check`: it confirms the decisions that a phase needs before it starts. |

---

## 9. External standards and tools

| Name | Meaning |
|---|---|
| RDF | The W3C data model of subject-predicate-object triples. |
| Turtle | A text format for RDF. |
| OWL | The W3C language for ontology axioms. |
| SKOS | The W3C vocabulary for taxonomies. It uses labels and broader/narrower links. |
| SHACL | The W3C language to validate RDF data against shapes. |
| SPARQL | The W3C query language for RDF. |
| SSSOM | A format for mapping records with justification, confidence, and provenance. |
| PROV-O | The W3C vocabulary for provenance. |
| DCAT 3 | The W3C vocabulary for catalogs, datasets, and data services. It does not describe full data model detail. |
| BPMN | The OMG notation for process models. |
| DMN | The OMG notation for decision logic. |
| FEEL | The expression language that DMN uses. |
| FIBO | The EDM Council ontology for financial industry concepts. The industry reference ontology of the financial-services pack. |
| OMG Commons | The OMG library of domain-independent concepts that FIBO uses. The foundation ontology of the financial-services pack. |
| ROBOT | A command-line tool to build, merge, extract, diff, and reason over ontologies. |
| ELK, HermiT | The reasoners of the template: ELK for the fast profile (OWL 2 EL), HermiT for the full profile (OWL 2 DL) (D-43). |
| owlrl | The OWL 2 RL rule engine of the RDFLib project. The template uses it for the RL profile (D-43). |
| RML, YARRRML | RML is the mapping language from source data to RDF (RML-Core, RML-IO, RML-FNML). YARRRML is a YAML form of RML that authors write (D-42). |
| Morph-KGC | The RML processor of the template (D-42). |
| FEEL-Scala, DMN-Scala | The FEEL engine and the DMN engine of the template (D-43). |
| OBO ODK | The Ontology Development Kit. A reference design for a pipeline toolkit image. |
| OOPS! | A catalog of ontology modeling pitfalls. |
| MCP | The Model Context Protocol. A protocol for agents to call tools. |
| N-Quads | A line-based text format for quads. The graph builder writes it. |

---

## 10. Identifier conventions

| Pattern | Meaning | Defined in |
|---|---|---|
| `REQ-CTX-n` | A requirement for request context and output variants. | Ontology Design Specification, Sections 11.8 and 11.9 |
| `ctx-{dimension}:` | The prefix of a context scheme. | Ontology Design Specification, Table 5-1 |
| `REQ-xxx-n` | A numbered requirement. `xxx` is the topic, for example TAX (taxonomy), PART (partition), CFG (configuration), REL (release), TK (toolkit), GL (graph load). | Each specification |
| `V-nn` | A validation check. | Governance spec, Section 12 |
| `TC-{prefix}-{kind}-{nnn}` | A test case in a module. | Test spec, Section 6 |
| `T-TF-n` | An acceptance test of the test framework. | Test spec, Section 18 |
| `GL-nn` | A check that the graph loader runs. | Governance spec, Appendix F |
| `T-GL-n` | An acceptance test of the graph build and load. | Governance spec, Appendix F |
| `C-xxx`, `A-xxx` | A conflict type or an ambiguity type. | Governance spec, Section 13 |
| `P-nn` | A governance parameter. The named owner decides the value. | Decision register (`decisions.md`) |
| `PH-nn` | A placeholder. A decision fills it. Example: PH-01 is the enterprise base IRI. | Decision register (`decisions.md`) |
| `DEP-n` | A dependency rule between modules. | Ontology spec, Section 6 |
| `D-nn`, `D-Tn` | A design decision. Status is Open, Needs review, or Decided. Numbers are unique across all documents. | Decision register (`decisions.md`) |
| `Qnn`, `Q-Onn`, `Q-Tn` | A question for an owner, open or decided. | Decision register (`decisions.md`) |
| `WP-Gn`, `WP-On` | A work package. G is for governance tooling. O is for ontology content. | Each specification |
| `ODR-n` | An Ontology Decision Record. | Governance spec, Section 15 |
| `C1` to `C3` | A runtime change class. | Governance spec, Section 8.2 |

**Namespace prefixes**

| Prefix | Vocabulary or module |
|---|---|
| `core:` | Enterprise core |
| `rt:` | Relationship-Type Vocabulary |
| `crv:` | Common Rule Vocabulary |
| `tlv:` | Tool Vocabulary |
| `ent:` | Annotation and governance vocabulary |
| `nav:` | Taxonomy navigation vocabulary |
| `navp-{profile}:` | One intent navigation profile |
| `ext-{name}:` | An external extraction module |
| `aln-{name}:` | An alignment module |
| `{scheme}:` | A taxonomy scheme |
| `skos:` | W3C SKOS |
| `sssom:` | SSSOM |
| `prov:` | PROV-O |
