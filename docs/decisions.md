# Decision Register

## Framework decisions, and the decisions that an enterprise makes before each build phase

| Item | Value |
|---|---|
| Document | Decision register |
| Version | 4.2 |
| Status | Draft for review |
| Scope | The framework decisions with their outcomes, the framework defaults that an enterprise may override, the open framework questions, and the catalog of enterprise decisions for each build phase |
| Writing standard | ASD-STE100 Simplified Technical English |

---

## Table of contents

- [1. How to use this register](#1-how-to-use-this-register)
- [2. Summary](#2-summary)
- [3. Framework decisions](#3-framework-decisions)
  - [3.1 Decided framework decisions](#31-decided-framework-decisions)
    - [D-01](#d-01-canonical-and-sub-domain-ontologies) · [D-02](#d-02-sub-domain-extension-and-depth) · [D-03](#d-03-rule-instances-are-the-source-of-truth) · [D-04](#d-04-one-partitioning-taxonomy) · [D-05](#d-05-ownership-of-the-standards-layer) · [D-06](#d-06-standards-team-and-council-are-separate) · [D-07](#d-07-five-business-rule-kinds) · [D-08](#d-08-order-of-deliverables) · [D-09](#d-09-sub-domains-are-the-line-of-sight-to-data-providers) · [D-10](#d-10-tool-vocabulary-in-the-standards-layer) · [D-11](#d-11-business-rules-and-reasoning-hints) · [D-12](#d-12-operand-scopes-for-formula-inputs) · [D-13](#d-13-working-abox-for-each-question) · [D-14](#d-14-product-domain-views-and-binding-storage) · [D-15](#d-15-request-context-taxonomy-family) · [D-16](#d-16-output-variants-of-a-tool) · [D-17](#d-17-entitlement-boundary) · [D-18](#d-18-tool-descriptors-and-hints-are-governed-items) · [D-19](#d-19-one-governance-configuration-that-fails-closed) · [D-20](#d-20-output-variants-and-context-schemes-are-governed-items) · [D-21](#d-21-tool-definition-digest) · [D-22](#d-22-obqc-is-a-secondary-control) · [D-23](#d-23-reserved-test-namespace-for-fixtures) · [D-24](#d-24-context-schemes-have-the-reference-role) · [D-25](#d-25-binding-iri-space) · [D-26](#d-26-variant-selection-before-the-call-plan) · [D-27](#d-27-concept-valued-jurisdiction-on-rules) · [D-28](#d-28-aggregation-in-formula-inputs) · [D-29](#d-29-rule-output-dependency-order) · [D-30](#d-30-owl-2-profile-split-of-modules) · [D-31](#d-31-datatypes-outside-the-owl-2-datatype-map) · [D-T1](#d-t1-owners-write-competency-questions) · [D-T2](#d-t2-sub-domains-re-run-inherited-parent-tests) · [D-T3](#d-t3-reasoning-profile-for-pull-requests) · [D-T4](#d-t4-one-enterprise-test-runner) · [D-T5](#d-t5-coverage-thresholds-are-parameters) · [Q1](#q1-relaxation-of-canonical-rules) · [Q2](#q2-approval-of-rule-instance-changes) · [Q3](#q3-rule-changes-that-need-compliance-approval) · [Q5](#q5-formula-language) · [Q6](#q6-authoring-tools-for-rule-owners) · [Q7](#q7-security-policy-code-as-linked-policy-rules) · [Q8](#q8-release-cadence-and-lanes) · [Q10](#q10-repository-model) · [Q11](#q11-registry-product) · [Q12](#q12-repositories-for-sub-domains) · [Q13](#q13-sources-that-serve-a-whole-canonical-scope) · [Q15](#q15-owner-of-tool-registry-links) · [Q16](#q16-source-of-truth-for-metric-definitions) · [Q25](#q25-governance-metadata-model-requirements) · [Q-O3](#q-o3-new-rtv-relationship-types) · [Q-O4](#q-o4-core-iris-or-external-iris-in-domains) · [Q-O6](#q-o6-instance-iri-policy-model) · [Q-O9](#q-o9-place-of-answer-templates) · [Q-O11](#q-o11-response-when-the-context-is-unknown) · [Q-O13](#q-o13-approval-of-output-variants) · [Q-O14](#q-o14-product-domain-view-format) · [Q-O15](#q-o15-digest-input-of-a-tool-definition) · [Q-T1](#q-t1-format-of-table-results) · [Q-T2](#q-t2-reasoner-products) · [Q-T3](#q-t3-masked-real-values-in-recorded-responses) · [Q-T4](#q-t4-when-the-mutation-check-runs) · [Q-T5](#q-t5-generator-unit-tests) · [D-32](#d-32-three-layers-of-external-ontologies) · [D-33](#d-33-two-tracks) · [D-34](#d-34-decision-file-odrs-and-phase-gate) · [D-35](#d-35-toolchain) · [D-36](#d-36-adapters-with-file-based-reference-implementations) · [D-37](#d-37-distribution-and-ci) · [D-38](#d-38-domain-packs-and-the-scope-of-the-distribution) · [D-39](#d-39-neutral-core-and-core-extensions) · [D-40](#d-40-reference-fixture-and-domain-samples) · [D-41](#d-41-baseline-rules-of-a-domain-pack) · [Q32](#q32-license-of-the-distribution) · [Q26](#q26-merge-of-facts-across-sub-domains) · [D-45](#d-45-agent-skills-and-agents-in-the-template) · [D-50](#d-50-framework-vocabulary-iri-space) · [D-51](#d-51-provenance-of-payload-mapping-output)
  - [3.2 Framework defaults](#32-framework-defaults)
    - [Q4](#q4-lens-taxonomies-of-version-1) · [Q19](#q19-reasoner-for-the-fast-profile) · [Q-O12](#q-o12-jurisdiction-scheme-and-iso-3166) · [D-42](#d-42-payload-mapping-language) · [D-43](#d-43-toolkit-components) · [D-44](#d-44-template-versioning-and-upgrade) · [D-46](#d-46-packaging-for-more-than-one-coding-agent) · [D-47](#d-47-headless-runs-in-ci) · [D-48](#d-48-source-types-and-extractors-of-onto-from-code) · [D-49](#d-49-publication-of-the-template-repository-and-the-toolkit-image)
  - [3.3 Open framework questions](#33-open-framework-questions)
    - 
- [4. Enterprise decision catalog](#4-enterprise-decision-catalog)
  - [4.1 Phase 0](#41-phase-0)
    - [Q29](#q29-domain-pack) · [Q27](#q27-foundation-ontology) · [PH-01](#ph-01-enterprise-base-iri) · [Q21](#q21-source-control-identity-and-ci-services) · [Q23](#q23-access-control-groups-for-code-owners) · [P-03](#p-03-council-meeting-cadence) · [Q17](#q17-owner-of-the-use-case-register) · [Q36](#q36-coding-agents-for-the-agent-skills) · [Q22](#q22-build-and-release-locations) · [Q33](#q33-adapter-of-each-workflow) · [P-20](#p-20-test-time-budgets) · [Q35](#q35-sources-that-agent-skills-may-read-and-send-to-a-model-provider) · [PH-02](#ph-02-pinned-external-releases) · [PH-03](#ph-03-verified-external-iris) · [PH-08](#ph-08-core-and-core-extension-definitions) · [PH-10](#ph-10-instance-iri-policy) · [Q28](#q28-industry-reference-ontologies) · [Q30](#q30-core-extension) · [PH-04](#ph-04-partitioning-taxonomy-source) · [PH-17](#ph-17-intent-capability-journey-and-data-concept-scheme-sources-and-owners) · [Q24](#q24-first-domain)
  - [4.2 Phase 1](#42-phase-1)
    - [Q9](#q9-domain-register) · [Q31](#q31-adoption-of-the-baseline-rule-types) · [Q-O8](#q-o8-monetary-and-quantity-attributes) · [Q18](#q18-lineage-for-risk-and-regulatory-reporting) · [PH-05](#ph-05-domain-list-and-domain-owners) · [PH-06](#ph-06-canonical-ontologies-per-domain) · [PH-07](#ph-07-sub-domains-per-domain) · [PH-09](#ph-09-enterprise-function-library) · [PH-11](#ph-11-authorization-scope-names) · [PH-12](#ph-12-reference-scheme-content) · [PH-13](#ph-13-supported-languages) · [PH-14](#ph-14-mcp-server-registry) · [PH-16](#ph-16-product-domain-views-and-owners) · [PH-18](#ph-18-approved-data-catalog-enterprise-data-model-metadata-source-and-dcat-exchange-profile) · [PH-19](#ph-19-context-scheme-sources-and-owners-segment-channel-jurisdiction) · [P-01](#p-01-enterprise-release-cadence) · [P-02](#p-02-release-cut-off-point) · [P-04](#p-04-forum-cadences) · [P-05](#p-05-expedited-review-response-time) · [P-07](#p-07-publication-objection-window) · [P-08](#p-08-minimum-provisional-period) · [P-09](#p-09-minimum-deprecation-period) · [P-10](#p-10-minimum-test-cases-per-rule-type) · [P-12](#p-12-standards-review-cadence) · [P-13](#p-13-metric-targets) · [P-14](#p-14-phase-durations) · [P-15](#p-15-taxonomy-refresh-cadences) · [P-16](#p-16-maximum-expansion-rounds) · [P-17](#p-17-triple-store) · [P-18](#p-18-taxonomy-to-ontology-mapping-predicate) · [P-19](#p-19-test-coverage-thresholds) · [P-21](#p-21-context-combination-limit) · [P-22](#p-22-obqc-rule-thresholds) · [P-23](#p-23-intent-selection-threshold) · [Q34](#q34-headless-agent-runs)
  - [4.3 Phase 2 and later](#43-phase-2-and-later)
    - [P-06](#p-06-finding-response-times) · [P-11](#p-11-ai-detector-review)
- [5. Moved, merged, and renumbered identifiers](#5-moved-merged-and-renumbered-identifiers)
- [6. Change history](#6-change-history)

---

## 1. How to use this register

This register has two parts.

1. **Framework decisions** (Section 3). They are the same for every enterprise and every industry. Each decided framework decision has its outcome and the sections of the specifications that state it. They are required: an enterprise cannot change them in its decision file. A change to a framework decision is a change of the framework, in a new framework version.
2. **Enterprise decision catalog** (Section 4). It lists the decisions that an enterprise must make before each build phase and stage. It has no outcomes. Each enterprise records its outcomes in its decision file, `governance/decisions.yaml`, with an ODR for each one (D-34). A domain pack records the outcomes that it decides. The template has the catalog in machine-readable form, and `onto-gov phase check` uses it as the phase gate (Governance and Tooling Specification Section 25.6).

**Kinds of records**

| Kind | Where the outcome is | Can an enterprise change it? |
|---|---|---|
| Framework decision | This register | No |
| Framework default | This register | Yes, in the `overrides` list of its decision file, with an ODR |
| Framework question | This register, when decided | No |
| Enterprise decision | The decision file of the enterprise, or of its domain pack | Yes. It is the enterprise's decision. |

**Status values of framework records**

| Status | Meaning |
|---|---|
| Decided | The framework owner decided. The specifications state the outcome in the sections of "Specified in". |
| Needs review | The specifications contain a proposal in the sections of "Written in". The framework owner must accept, change, or reject it. |
| Open | The framework owner must decide. No proposal exists. |

**Criticality.** Criticality applies to framework records that are not decided, and to every enterprise record. It comes from the first stage or phase that needs the record:

| Criticality | Needed by |
|---|---|
| Critical | Track A, before its first stage that uses the record; or Phase 0, Stage 0 |
| High | Track A later stages; or Phase 0, Stages 1 to 5 |
| Medium | Phase 1 |
| Low | Phase 2 or later |

**Rules**

1. Add a record here only. Use the next free number of its type. Do not reuse a number.
2. A decided framework record SHALL have at least one link in "Specified in".
3. Do not invent values, dates, or service levels. An enterprise record has no outcome in this register.
4. The template regenerates `governance/catalog/decision-catalog.yaml` from Section 4 at each framework release (Track A, Stage A0).
5. The "Needed by" field of an enterprise record is the only source of its stage. The stage tables of Section 4.1 are views of that field. The generator fails when a table and a field disagree (Governance and Tooling Specification REQ-CAT-1, REQ-CAT-2).

---

## 2. Summary

**Framework records**

| Kind | Decided | Needs review | Open | Total |
|---|---|---|---|---|
| Framework decisions | 78 | 0 | 0 | 78 |
| Framework defaults | 10 | 0 | 0 | 10 |
| Framework questions | 0 | 0 | 0 | 0 |

**Framework records that need the framework owner**

None. The framework owner decided every framework record in the framework decision review of 2026-12-03.


**Enterprise decision catalog**

| Phase | Critical | High | Medium | Low | Total |
|---|---|---|---|---|---|
| Phase 0 | 4 | 17 | 0 | 0 | 21 |
| Phase 1 | 0 | 0 | 35 | 0 | 35 |
| Phase 2 and later | 0 | 0 | 0 | 2 | 2 |

---

## 3. Framework decisions

### 3.1 Decided framework decisions

These decisions are required for every enterprise. They come from the decisions and answered questions of versions 3.0 to 3.2, which the framework owner accepted, and from the owner answers of version 4.0.

| ID | Title |
|---|---|
| [D-01](#d-01-canonical-and-sub-domain-ontologies) | Canonical and sub-domain ontologies |
| [D-02](#d-02-sub-domain-extension-and-depth) | Sub-domain extension and depth |
| [D-03](#d-03-rule-instances-are-the-source-of-truth) | Rule instances are the source of truth |
| [D-04](#d-04-one-partitioning-taxonomy) | One partitioning taxonomy |
| [D-05](#d-05-ownership-of-the-standards-layer) | Ownership of the standards layer |
| [D-06](#d-06-standards-team-and-council-are-separate) | Standards team and council are separate |
| [D-07](#d-07-five-business-rule-kinds) | Five business rule kinds |
| [D-08](#d-08-order-of-deliverables) | Order of deliverables |
| [D-09](#d-09-sub-domains-are-the-line-of-sight-to-data-providers) | Sub-domains are the line of sight to data providers |
| [D-10](#d-10-tool-vocabulary-in-the-standards-layer) | Tool Vocabulary in the standards layer |
| [D-11](#d-11-business-rules-and-reasoning-hints) | Business rules and reasoning hints |
| [D-12](#d-12-operand-scopes-for-formula-inputs) | Operand scopes for formula inputs |
| [D-13](#d-13-working-abox-for-each-question) | Working ABox for each question |
| [D-14](#d-14-product-domain-views-and-binding-storage) | Product-domain views and binding storage |
| [D-15](#d-15-request-context-taxonomy-family) | Request context taxonomy family |
| [D-16](#d-16-output-variants-of-a-tool) | Output variants of a tool |
| [D-17](#d-17-entitlement-boundary) | Entitlement boundary |
| [D-18](#d-18-tool-descriptors-and-hints-are-governed-items) | Tool descriptors and hints are governed items |
| [D-19](#d-19-one-governance-configuration-that-fails-closed) | One governance configuration that fails closed |
| [D-20](#d-20-output-variants-and-context-schemes-are-governed-items) | Output variants and context schemes are governed items |
| [D-21](#d-21-tool-definition-digest) | Tool definition digest |
| [D-22](#d-22-obqc-is-a-secondary-control) | OBQC is a secondary control |
| [D-23](#d-23-reserved-test-namespace-for-fixtures) | Reserved test namespace for fixtures |
| [D-24](#d-24-context-schemes-have-the-reference-role) | Context schemes have the REFERENCE role |
| [D-25](#d-25-binding-iri-space) | Binding IRI space |
| [D-26](#d-26-variant-selection-before-the-call-plan) | Variant selection before the call plan |
| [D-27](#d-27-concept-valued-jurisdiction-on-rules) | Concept-valued jurisdiction on rules |
| [D-28](#d-28-aggregation-in-formula-inputs) | Aggregation in formula inputs |
| [D-29](#d-29-rule-output-dependency-order) | Rule output dependency order |
| [D-30](#d-30-owl-2-profile-split-of-modules) | OWL 2 profile split of modules |
| [D-31](#d-31-datatypes-outside-the-owl-2-datatype-map) | Datatypes outside the OWL 2 datatype map |
| [D-T1](#d-t1-owners-write-competency-questions) | Owners write competency questions |
| [D-T2](#d-t2-sub-domains-re-run-inherited-parent-tests) | Sub-domains re-run inherited parent tests |
| [D-T3](#d-t3-reasoning-profile-for-pull-requests) | Reasoning profile for pull requests |
| [D-T4](#d-t4-one-enterprise-test-runner) | One enterprise test runner |
| [D-T5](#d-t5-coverage-thresholds-are-parameters) | Coverage thresholds are parameters |
| [Q1](#q1-relaxation-of-canonical-rules) | Relaxation of canonical rules |
| [Q2](#q2-approval-of-rule-instance-changes) | Approval of rule instance changes |
| [Q3](#q3-rule-changes-that-need-compliance-approval) | Rule changes that need compliance approval |
| [Q5](#q5-formula-language) | Formula language |
| [Q6](#q6-authoring-tools-for-rule-owners) | Authoring tools for rule owners |
| [Q7](#q7-security-policy-code-as-linked-policy-rules) | Security policy code as linked policy rules |
| [Q8](#q8-release-cadence-and-lanes) | Release cadence and lanes |
| [Q10](#q10-repository-model) | Repository model |
| [Q11](#q11-registry-product) | Registry product |
| [Q12](#q12-repositories-for-sub-domains) | Repositories for sub-domains |
| [Q13](#q13-sources-that-serve-a-whole-canonical-scope) | Sources that serve a whole canonical scope |
| [Q15](#q15-owner-of-tool-registry-links) | Owner of tool registry links |
| [Q16](#q16-source-of-truth-for-metric-definitions) | Source of truth for metric definitions |
| [Q25](#q25-governance-metadata-model-requirements) | Governance metadata model requirements |
| [Q-O3](#q-o3-new-rtv-relationship-types) | New RTV relationship types |
| [Q-O4](#q-o4-core-iris-or-external-iris-in-domains) | Core IRIs or external IRIs in domains |
| [Q-O6](#q-o6-instance-iri-policy-model) | Instance IRI policy model |
| [Q-O9](#q-o9-place-of-answer-templates) | Place of answer templates |
| [Q-O11](#q-o11-response-when-the-context-is-unknown) | Response when the context is unknown |
| [Q-O13](#q-o13-approval-of-output-variants) | Approval of output variants |
| [Q-O14](#q-o14-product-domain-view-format) | Product-domain view format |
| [Q-O15](#q-o15-digest-input-of-a-tool-definition) | Digest input of a tool definition |
| [Q-T1](#q-t1-format-of-table-results) | Format of table results |
| [Q-T2](#q-t2-reasoner-products) | Reasoner products |
| [Q-T3](#q-t3-masked-real-values-in-recorded-responses) | Masked real values in recorded responses |
| [Q-T4](#q-t4-when-the-mutation-check-runs) | When the mutation check runs |
| [Q-T5](#q-t5-generator-unit-tests) | Generator unit tests |
| [D-32](#d-32-three-layers-of-external-ontologies) | Three layers of external ontologies |
| [D-33](#d-33-two-tracks) | Two tracks |
| [D-34](#d-34-decision-file-odrs-and-phase-gate) | Decision file, ODRs, and phase gate |
| [D-35](#d-35-toolchain) | Toolchain |
| [D-36](#d-36-adapters-with-file-based-reference-implementations) | Adapters with file-based reference implementations |
| [D-37](#d-37-distribution-and-ci) | Distribution and CI |
| [D-38](#d-38-domain-packs-and-the-scope-of-the-distribution) | Domain packs and the scope of the distribution |
| [D-39](#d-39-neutral-core-and-core-extensions) | Neutral core and core extensions |
| [D-40](#d-40-reference-fixture-and-domain-samples) | Reference fixture and domain samples |
| [D-41](#d-41-baseline-rules-of-a-domain-pack) | Baseline rules of a domain pack |
| [Q32](#q32-license-of-the-distribution) | License of the distribution |
| [Q26](#q26-merge-of-facts-across-sub-domains) | Merge of facts across sub-domains |
| [D-45](#d-45-agent-skills-and-agents-in-the-template) | Agent skills and agents in the template |
| [D-50](#d-50-framework-vocabulary-iri-space) | Framework vocabulary IRI space |
| [D-51](#d-51-provenance-of-payload-mapping-output) | Provenance of payload mapping output |


#### D-01 Canonical and sub-domain ontologies

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | A canonical domain ontology represents a subject area. Sub-domain ontologies represent specializations. |
| Specified in | [Ontology 15](./ontology-design-spec.md#15-canonical-domain-ontology-template); [Ontology 16](./ontology-design-spec.md#16-sub-domain-ontology-template) |
| Source | Original design (confirmed in version 3.0) |

#### D-02 Sub-domain extension and depth

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | A sub-domain MAY extend one or more canonical ontologies. Maximum depth is 2. |
| Specified in | [Ontology 16.3](./ontology-design-spec.md#163-parents-and-depth) |
| Source | Original design (confirmed in version 3.0) |

#### D-03 Rule instances are the source of truth

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Rule instances are RDF individuals of Rule Schema types and are the source of truth. Executables are generated from them or linked to them. |
| Specified in | [Ontology 10](./ontology-design-spec.md#10-common-rule-vocabulary-crv); [Ontology 17](./ontology-design-spec.md#17-rule-catalog-template) |
| Source | Original design (confirmed in version 3.0) |

#### D-04 One partitioning taxonomy

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | The enterprise subject-area taxonomy is the partitioning taxonomy. All other taxonomies are lenses. |
| Specified in | [Ontology 14.2](./ontology-design-spec.md#142-taxonomy-roles) |
| Source | Original design (confirmed in version 3.0) |

#### D-05 Ownership of the standards layer

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | The standards governance team owns the standards layer and the check catalog. |
| Specified in | [Ontology 6](./ontology-design-spec.md#6-dependency-rules); [Governance 4](./governance-tooling-design-spec.md#4-roles) |
| Notes | The governance specification adds the check catalog to this ownership. The ontology specification stated the standards layer only. This record keeps the complete text. |
| Source | Original design (confirmed in version 3.0) |

#### D-06 Standards team and council are separate

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | The standards governance team and the Enterprise Ontology Council are separate. |
| Specified in | [Governance 4](./governance-tooling-design-spec.md#4-roles); [Governance 5](./governance-tooling-design-spec.md#5-decision-rights) |
| Source | Original design (confirmed in version 3.0) |

#### D-07 Five business rule kinds

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | CRV version 1 has five business rule kinds: constraint, derivation, decision, state transition, and policy. |
| Specified in | [Ontology 10](./ontology-design-spec.md#10-common-rule-vocabulary-crv) |
| Source | Original design (confirmed in version 3.0) |

#### D-08 Order of deliverables

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | The deliverables are the governance design, then the updates to the runtime design and the backlog. |
| Specified in | [FS pack 8](./domains/financial-services/fs-domain-spec.md#8-runtime-design-notes) |
| Source | Original design (confirmed in version 3.0) |

#### D-09 Sub-domains are the line of sight to data providers

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Sub-domain ontologies are the line of sight to data providers. Tools, APIs, mappings, and system-of-record claims bind to sub-domain terms. |
| Specified in | [Ontology 16.6](./ontology-design-spec.md#166-provider-binding-module-the-line-of-sight-to-data-providers); [Governance 6](./governance-tooling-design-spec.md#6-governance-scope) |
| Notes | The governance specification stated the first sentence only. This record keeps the complete text. |
| Source | Original design (confirmed in version 3.0) |

#### D-10 Tool Vocabulary in the standards layer

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | The standards layer includes a **Tool Vocabulary (TLV)**. Every data source tool (MCP tool or API operation) is a tool descriptor that states the classes and properties it returns and the inputs it needs. |
| Specified in | [Ontology 11](./ontology-design-spec.md#11-tool-vocabulary-tlv) |
| Also decided by | Q-O1 |
| Notes | Also decided by Q-O1: the standards governance team owns the TLV. Data providers own the tool descriptors. |
| Source | Question Q-O1 (owner answer, version 3.0) |

#### D-11 Business rules and reasoning hints

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | The CRV has two branches under `crv:KnowledgeRule`: **business rules** (the five kinds of D-07) and **reasoning hints** (answer guideline, context gap, expansion hint, fact summary, context seed, inference hint). |
| Specified in | [Ontology 10](./ontology-design-spec.md#10-common-rule-vocabulary-crv); [Governance 5](./governance-tooling-design-spec.md#5-decision-rights) |
| Also decided by | Q-O2 |
| Notes | Also decided by Q-O2: domain stewards own hints. The domain owner and the AI platform lead approve `crv:appliesAlways` hints. |
| Source | Question Q-O2 (owner answer, version 3.0) |

#### D-12 Operand scopes for formula inputs

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Derivation rules bind formula inputs with **operand scopes** (subject, linked, neighborhood, question slot, parameter). Formulas run only when every required input is a retrieved literal. |
| Specified in | [Ontology 10.5](./ontology-design-spec.md#105-inputs-operands-and-formulas) |
| Source | Question Q-O5, Q-O8 (owner answer, version 3.0) |

#### D-13 Working ABox for each question

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | An agent builds a **working ABox** for each question from tool outputs only. The working ABox is not stored in the enterprise ontology. |
| Specified in | [Ontology 11.6](./ontology-design-spec.md#116-how-an-agent-builds-the-working-abox) |
| Also decided by | Q-O7 |
| Notes | Also decided by Q-O7: only the evidence of the answer is kept, in the audit record. The working ABox is not kept after the answer. |
| Source | Question Q-O7 (owner answer, version 3.0) |

#### D-14 Product-domain views and binding storage

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | A product-domain view composes published canonical or sub-domain terms. Product- or service-specific provider binding modules may be stored under a product-domain folder. Each tool descriptor stays linked to one or more approved sub-domain scopes. The data provider keeps ownership and approval rights. |
| Specified in | [Ontology 16.6](./ontology-design-spec.md#166-provider-binding-module-the-line-of-sight-to-data-providers); [Ontology 16.7](./ontology-design-spec.md#167-product-domain-view-module); [Ontology 22](./ontology-design-spec.md#22-repository-layout); [Repository: semantic-model/federated/product-domains/](./repository-design-spec.md#semantic-modelfederatedproduct-domains) |
| Also decided by | Q-O10, Q14 |
| Notes | Also decided by Q-O10 and Q14: data providers keep ownership. Product or service owners manage the integration context. Each binding links to one or more approved sub-domain scopes. |
| Source | Question Q-O10, Q14 (owner answer, version 3.0) |

#### D-15 Request context taxonomy family

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Request context is a separate taxonomy family. It has three concept schemes, one for each dimension: segment, channel, and jurisdiction. It is not part of the intent and journey taxonomy. |
| Specified in | [Ontology 14.9](./ontology-design-spec.md#149-request-context-schemes) |
| Notes | Amended by D-24: the context schemes have the REFERENCE role. |
| Source | Question Q-O11, Q-O12 (owner answer, version 3.0) |

#### D-16 Output variants of a tool

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | A data source tool MAY have several **output variants**. Each variant gives the response shape (SHACL) of the tool for a set of context concepts. The data provider owns the variants and stores them with the provider binding in a `response-shapes/` folder. A variant narrows the tool contract. It never widens it. |
| Specified in | [Ontology 11.8](./ontology-design-spec.md#118-context-specific-response-shapes); [Ontology 16.6](./ontology-design-spec.md#166-provider-binding-module-the-line-of-sight-to-data-providers) |
| Source | Question Q-O13 (owner answer, version 3.0) |

#### D-17 Entitlement boundary

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Entitlement and access decisions stay outside the ontology. A response shape describes the response that a context normally receives. It does not grant or deny access. |
| Specified in | [Ontology 11.9](./ontology-design-spec.md#119-entitlement-boundary) |
| Source | Question Q-O13 (owner answer, version 3.0) |

#### D-18 Tool descriptors and hints are governed items

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Tool descriptors and reasoning hints are governed items with the same lifecycle, checks, and release as other items. |
| Specified in | [Governance 6](./governance-tooling-design-spec.md#6-governance-scope); [Governance 12](./governance-tooling-design-spec.md#12-validation-checks) |
| Source | Question Q15 (owner answer, version 3.0) |

#### D-19 One governance configuration that fails closed

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Every governance tool reads parameter values from one versioned governance configuration. A tool fails closed when a value is missing. |
| Specified in | [Governance 20.4](./governance-tooling-design-spec.md#204-governance-configuration); [Governance Appendix E](./governance-tooling-design-spec.md#appendix-e-governance-configuration-template) |
| Source | Proposed in version 3.0 (governance D-15). No question confirmed it.; Accepted by the owner on 2026-12-03 (version 4.0) |

#### D-20 Output variants and context schemes are governed items

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Output variants and context schemes are governed items. Entitlement stays outside the ontology. A response shape is not an access control. |
| Specified in | [Governance 6](./governance-tooling-design-spec.md#6-governance-scope); [Governance 12.5](./governance-tooling-design-spec.md#125-checks-for-context-schemes-and-output-variants) |
| Source | Question Q-O13 (owner answer, version 3.0) |

#### D-21 Tool definition digest

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Each tool descriptor records the digest of the approved tool definition (`tlv:schemaDigest`). The runtime does not call a tool whose live definition has a different digest. |
| Specified in | [Ontology 11.3](./ontology-design-spec.md#113-properties); [Ontology 11.4](./ontology-design-spec.md#114-requirements); [Ontology 11.6](./ontology-design-spec.md#116-how-an-agent-builds-the-working-abox); [Governance 12.6](./governance-tooling-design-spec.md#126-checks-for-tool-safety-fixtures-and-data-conformance) |
| Source | Peer review M11; Accepted by the owner on 2026-12-03 (version 4.0) |

#### D-22 OBQC is a secondary control

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Ontology-based query checks (OBQC) in the runtime are a secondary control. A check rule becomes blocking only after its catch rate and false-alarm rate are measured on recorded questions (P-22). The primary controls are deterministic intent and scope selection, the tool contracts, and the data conformance check V-40. |
| Specified in | [FS pack 8.1](./domains/financial-services/fs-domain-spec.md#81-runtime-design-pd-v22); [Governance 23.1](./governance-tooling-design-spec.md#231-metrics) |
| Source | Peer review M13; Accepted by the owner on 2026-12-03 (version 4.0) |

#### D-23 Reserved test namespace for fixtures

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Test fixtures use the reserved namespace `{base}test/` and module prefixes that start with `t-`. A module with `test_only: true` cannot enter a release. |
| Specified in | [Ontology 5.2](./ontology-design-spec.md#52-module-types); [Ontology 18](./ontology-design-spec.md#18-reference-fixture-service-agreements); [Governance 12.6](./governance-tooling-design-spec.md#126-checks-for-tool-safety-fixtures-and-data-conformance); [Test 12](./test-design-spec.md#12-test-data) |
| Source | Peer review B5; Accepted by the owner on 2026-12-03 (version 4.0) |

#### D-24 Context schemes have the REFERENCE role

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Context schemes have the REFERENCE role, not the LENS role. Amends D-15. |
| Specified in | [Ontology 14.2](./ontology-design-spec.md#142-taxonomy-roles); [Ontology 14.9](./ontology-design-spec.md#149-request-context-schemes) |
| Source | Peer review m3; Accepted by the owner on 2026-12-03 (version 4.0) |

#### D-25 Binding IRI space

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Provider binding modules and output variants have their own IRI space, `{base}bind/{provider}/{binding}/`. The IRI does not depend on the storage folder or on one sub-domain. |
| Specified in | [Ontology 5.2](./ontology-design-spec.md#52-module-types); [Ontology 16.6](./ontology-design-spec.md#166-provider-binding-module-the-line-of-sight-to-data-providers); [Repository: semantic-model/federated/product-domains/](./repository-design-spec.md#semantic-modelfederatedproduct-domains) |
| Source | Peer review M5; Accepted by the owner on 2026-12-03 (version 4.0) |

#### D-26 Variant selection before the call plan

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | The runtime selects the output variant of each candidate tool before it plans the calls. It plans with the effective contract of the tool. |
| Specified in | [Ontology 11.6](./ontology-design-spec.md#116-how-an-agent-builds-the-working-abox); [Ontology 11.7](./ontology-design-spec.md#117-tool-selection-decision-table); [Ontology 11.8](./ontology-design-spec.md#118-context-specific-response-shapes) |
| Source | Peer review M2; Accepted by the owner on 2026-12-03 (version 4.0) |

#### D-27 Concept-valued jurisdiction on rules

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | `crv:jurisdiction` takes a concept of the jurisdiction context scheme. The runtime selects rules by effective date and by the jurisdiction of the request context. |
| Specified in | [Ontology 10.7](./ontology-design-spec.md#107-business-rule-metadata); [Ontology 19](./ontology-design-spec.md#19-what-the-enterprise-release-gives-agents); [Ontology Appendix A](./ontology-design-spec.md#appendix-a-common-rule-vocabulary-12-turtle) |
| Source | Peer review M8; Accepted by the owner on 2026-12-03 (version 4.0) |

#### D-28 Aggregation in formula inputs

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | A `crv:LinkedScope` or `crv:NeighborhoodScope` input that can have more than one value names an aggregation function (`crv:Sum`, `crv:Count`, `crv:Min`, `crv:Max`). Sum and count give 0 for no value; min and max give no value. Values with different units are not combined. Without an aggregation, more than one value is an error. |
| Rationale | Formulas such as a sum over all lines of an order, or all accounts that fund a goal, need a sum over many values. Every operand scope of version 3.1 binds one value. |
| Specified in | [Ontology 10.5](./ontology-design-spec.md#105-inputs-operands-and-formulas); [Ontology 18.3](./ontology-design-spec.md#183-excerpts); [FS pack 9.6](./domains/financial-services/fs-domain-spec.md#96-business-rules); [Ontology Appendix A](./ontology-design-spec.md#appendix-a-common-rule-vocabulary-12-turtle); [Governance 12.1](./governance-tooling-design-spec.md#121-check-catalog) |
| Source | Peer review of set 12022026-1302, Risk 1; Accepted by the owner on 2026-12-03 (version 4.0) |

#### D-29 Rule output dependency order

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Rules that read the outputs of other rules (`crv:RuleOutputScope`) run in the order of these dependencies. The dependencies do not form a cycle; V-29 rejects a cycle. |
| Rationale | The worked example chains rules (the holding term reads the holding days). Version 3.1 did not define the order or reject a cycle. |
| Specified in | [Ontology 10.5](./ontology-design-spec.md#105-inputs-operands-and-formulas); [Ontology 11.6](./ontology-design-spec.md#116-how-an-agent-builds-the-working-abox); [Governance 12.1](./governance-tooling-design-spec.md#121-check-catalog) |
| Source | Peer review of set 12022026-1302, Risk 1; Accepted by the owner on 2026-12-03 (version 4.0) |

#### D-30 OWL 2 profile split of modules

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Each module puts the property characteristics that are not in OWL 2 EL (inverse, symmetric, asymmetric, functional object, inverse functional, irreflexive) in a separate characteristics part, `{prefix}-characteristics.ttl`, with the same version. The main part of the core, the RTV, and each Entity Schema stays in OWL 2 EL. The fast profile and module-level V-13 use the EL closure (main parts). The full and RL profiles, V-14, integration V-13, the graph build, and the runtime use the full closure (main and characteristics parts). No module imports a characteristics part. RTV becomes version 1.2. |
| Rationale | An OWL 2 EL reasoner is complete only for OWL 2 EL. Without the split, the RTV characteristics put every Entity Schema outside OWL 2 EL, so the fast profile could not prove absence claims or consistency in pull requests. The runtime still gets the characteristics through the full closure. The cost: an inconsistency that a characteristic causes is found at integration level, not in the pull request. |
| Specified in | [Ontology 9.3](./ontology-design-spec.md#93-owl-2-profile-split); [Ontology 15.4](./ontology-design-spec.md#154-entity-schema-template); [Ontology 18.3](./ontology-design-spec.md#183-excerpts); [FS pack 9.4](./domains/financial-services/fs-domain-spec.md#94-entity-schema-excerpts); [Ontology Appendix B](./ontology-design-spec.md#appendix-b-relationship-type-vocabulary-12-turtle); [Governance 12.1](./governance-tooling-design-spec.md#121-check-catalog); [Governance 12.2](./governance-tooling-design-spec.md#122-competency-questions); [Test 5](./test-design-spec.md#5-open-world-and-closed-world-rules); [Test 11](./test-design-spec.md#11-reasoning-profiles) |
| Source | Peer review of set 12022026-1302, DEF-01 (optional part, requested by the owner); Accepted by the owner on 2026-12-03 (version 4.0) |

#### D-31 Datatypes outside the OWL 2 datatype map

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Data property ranges use the OWL 2 datatype map, plus an approved list of other datatypes (Ontology Table 13-1). The list has one entry: `xsd:date`. These datatypes are not used in datatype restrictions, data ranges, or class expressions. Before reasoning, the closure builder replaces their ranges with `rdfs:Literal` and their literals with `xsd:string` literals of the same lexical form, and changes the inferred literals back. Source files, loaded graphs, SHACL, SPARQL, and answers keep the original datatype. SHACL and V-40 check the literals. |
| Rationale | `xsd:date` is not in the OWL 2 datatype map. Some full reasoners reject it, and the OWL 2 profile validators report it, so V-13 and V-14 could fail on correct modules. Business dates are calendar dates; `xsd:dateTime` would add a time of day that the data does not have. The transformation is independent of the reasoner product. |
| Specified in | [Ontology 13.2](./ontology-design-spec.md#132-logic-profile); [Governance 12.1](./governance-tooling-design-spec.md#121-check-catalog); [Governance 12.2](./governance-tooling-design-spec.md#122-competency-questions); [Governance F.7](./governance-tooling-design-spec.md#f7-reasoning-boundary); [Test 5](./test-design-spec.md#5-open-world-and-closed-world-rules) |
| Source | Found while the OWL 2 profile split was written (version 3.2); Accepted by the owner on 2026-12-03 (version 4.0) |

#### D-T1 Owners write competency questions

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Module owners write competency questions and expected answers. The platform generates starter tests from templates for repeated structure. |
| Rationale | Owners know the intended meaning. Generators remove repeated work. |
| Specified in | [Test 8](./test-design-spec.md#8-test-responsibilities-by-module); [Test 16](./test-design-spec.md#16-generated-starter-tests) |
| Source | Original design (confirmed in version 3.0) |

#### D-T2 Sub-domains re-run inherited parent tests

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | A sub-domain re-runs every inheritable test of its parents (Section 9). |
| Rationale | It protects the canonical meaning from a specialization. |
| Specified in | [Test 9](./test-design-spec.md#9-inherited-tests) |
| Source | Original design (confirmed in version 3.0) |

#### D-T3 Reasoning profile for pull requests

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Pull request checks use the fast reasoning profile on the EL closure (D-30), by the kind of claim. A positive claim that the fast profile proves passes; a positive claim that fails runs again with the full profile on the full closure when the full closure has more axioms. An absence claim uses the fast profile when the EL closure is in OWL 2 EL, and the full profile otherwise; at integration level every absence claim runs again on the full closure. Module-level V-13 follows the same rule. Full reasoning of all modules together runs in the integration build. |
| Rationale | Pull requests stay fast. A fast reasoner is complete only inside OWL 2 EL, but it never derives a false fact from the axioms that it uses. The standards layer, the TLV, and many domain modules use OWL 2 RL characteristics (peer review of set 12022026-1302, DEF-01). The profile split (D-30) keeps most EL closures in OWL 2 EL. |
| Specified in | [Test 10](./test-design-spec.md#10-execution-levels); [Test 11](./test-design-spec.md#11-reasoning-profiles); [Governance 12.2](./governance-tooling-design-spec.md#122-competency-questions) |
| Notes | Replaces the version 3.0 decision: "Pull request checks use the fast reasoning profile. Full reasoning runs in the integration build." |
| Source | Original design; amendment from peer review M7; revised after the peer review of set 12022026-1302 (DEF-01, DEF-02); Accepted by the owner on 2026-12-03 (version 4.0) |

#### D-T4 One enterprise test runner

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | One enterprise test runner reads the test manifests and calls the toolkit tools. |
| Rationale | One format and one report. |
| Specified in | [Test 17](./test-design-spec.md#17-test-runner-design) |
| Source | Proposed in version 3.0. No question confirmed it.; Accepted by the owner on 2026-12-03 (version 4.0) |

#### D-T5 Coverage thresholds are parameters

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Coverage thresholds are governance parameters (P-19). |
| Rationale | The council sets targets after a baseline period. |
| Specified in | [Test 14](./test-design-spec.md#14-coverage-and-quality-gates) |
| Source | Proposed in version 3.0. No question confirmed it.; Accepted by the owner on 2026-12-03 (version 4.0) |

#### Q1 Relaxation of canonical rules

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | May a sub-domain relax a canonical rule, or only add stricter rules? |
| Decision | Stricter only. Relaxation only through a council-approved `crv:overrides`. |
| Rationale | Rule conflicts and regulatory risk |
| Specified in | [Ontology 16.2](./ontology-design-spec.md#162-extension-contract); [Governance 5](./governance-tooling-design-spec.md#5-decision-rights) |
| Source | Owner answer, version 3.0 |

#### Q2 Approval of rule instance changes

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Who approves rule instance changes? |
| Decision | Rule owner approves; domain steward reviews CRV conformance; domain owner approves only new rule types. |
| Rationale | Speed versus control |
| Specified in | [Governance 5](./governance-tooling-design-spec.md#5-decision-rights) |
| Source | Owner answer, version 3.0 |

#### Q3 Rule changes that need compliance approval

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Which rule changes need compliance approval? |
| Decision | Rules whose authority is a regulation, and all policy rules. |
| Rationale | Rule review workflow |
| Specified in | [Governance 7.2](./governance-tooling-design-spec.md#72-release-criteria) |
| Source | Owner answer, version 3.0 |

#### Q5 Formula language

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Is the FEEL subset the only formula language, or may derivation rules link to code? |
| Decision | FEEL subset by default; linked code for complex derivations with test vectors. Also decided by Q-O5: the enterprise expression language is a FEEL subset plus the enterprise function library. |
| Rationale | Generators and rule review |
| Specified in | [Ontology 10.5](./ontology-design-spec.md#105-inputs-operands-and-formulas) |
| Also decided by | Q-O5 |
| Source | Owner answer, version 3.0 |

#### Q6 Authoring tools for rule owners

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Which authoring tools do business rule owners use? |
| Decision | Forms for parameters and effective dates; DMN modeler for linked decision models. |
| Rationale | Adoption |
| Specified in | [Governance 17](./governance-tooling-design-spec.md#17-platform-components) |
| Source | Owner answer, version 3.0 |

#### Q7 Security policy code as linked policy rules

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Is security's access policy code in the rule catalog as linked policy rules? |
| Decision | Yes, with metadata and tests in the catalog; code owned by security. |
| Rationale | Ownership boundary |
| Specified in | [Governance 20.1](./governance-tooling-design-spec.md#201-enterprise-integrations); [Ontology 10.3](./ontology-design-spec.md#103-business-rule-kinds) |
| Source | Owner answer, version 3.0 |

#### Q8 Release cadence and lanes

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Which release-train cadence, and do rule effective dates need a faster lane? |
| Decision | Cadence decided by the council (P-01); effective-date lane inside the train; hotfix lane. |
| Rationale | Business agility |
| Specified in | [Governance 9.1](./governance-tooling-design-spec.md#91-streams) |
| Source | Owner answer, version 3.0 |

#### Q10 Repository model

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Polyrepository per domain, or monorepository with code owners? |
| Decision | Monorepository with code owners, as in the Repository Design Specification. One repository holds the governance tools and the semantic model. Folder-level code owners and path-based pipeline rules give each owner control. Split a folder into its own repository only when it needs separate access control. |
| Rationale | Access control and pipeline independence |
| Specified in | [Governance 18.1](./governance-tooling-design-spec.md#181-repositories); [Repository: Repository layout](./repository-design-spec.md#enterprise-repository-layout) |
| Source | Owner answer, version 3.0 |

#### Q11 Registry product

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Registry: extend the enterprise data catalog, or a dedicated registry? |
| Decision | Dedicated registry, synchronized with the data catalog. |
| Rationale | Build effort |
| Specified in | [Governance 19.1](./governance-tooling-design-spec.md#191-overview) |
| Source | Owner answer, version 3.0 |

#### Q12 Repositories for sub-domains

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Do sub-domains get their own repositories? |
| Decision | In the primary domain's repository unless access control needs a separate one. |
| Rationale | Ownership and access |
| Specified in | [Governance 18.1](./governance-tooling-design-spec.md#181-repositories) |
| Source | Owner answer, version 3.0 |

#### Q13 Sources that serve a whole canonical scope

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Does a source that serves the whole canonical scope bind through a provider-aligned sub-domain? |
| Decision | Yes, so the line-of-sight rule has no exceptions. |
| Rationale | Canonical stays provider-neutral |
| Specified in | [Ontology 16.1](./ontology-design-spec.md#161-kinds) |
| Source | Owner answer, version 3.0 |

#### Q15 Owner of tool registry links

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Which team owns the link between tool descriptors and the API catalog and MCP server registry? |
| Decision | The product or provider owner owns the link between a tool descriptor and the API catalog and MCP server registry. The AI platform team owns the registries and the automated link checks. Security reviews new authorization scopes. |
| Rationale | Endpoint validity checks |
| Specified in | [Governance 20.1](./governance-tooling-design-spec.md#201-enterprise-integrations) |
| Source | Owner answer, version 3.0 |

#### Q16 Source of truth for metric definitions

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Where are metric definitions (measures, dimensions, and their formulas) kept: as derivation rules in the rule catalogs, in a semantic-layer metric format such as the Open Semantic Interchange (OSI) specification, or both with a crosswalk? |
| Decision | Derivation rules are the source of truth. Export to an interchange format when a consumer needs it. |
| Rationale | Two sources of truth for one metric give different answers |
| Specified in | [Ontology 10.5](./ontology-design-spec.md#105-inputs-operands-and-formulas) |
| Source | Peer review m18; Accepted by the owner on 2026-12-03 (version 4.0) |

#### Q25 Governance metadata model requirements

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Are REQ-GM-1 to REQ-GM-3 of the governance metadata model accepted? |
| Decision | REQ-GM-1 and REQ-GM-3 are accepted as written. REQ-GM-2 is changed: each governance field has one authoritative source (Governance Table 19-1). The registry and the other copies take the value from that source only. A copy that differs from its source is reported as stale; the pipeline does not choose a value and does not change the source. Consumer registrations are kept in `registries/consumers.yaml`, so that the registry can be rebuilt (REQ-GM-3). |
| Rationale | With two editable places for one value, the pipeline cannot know which value is correct. One source per field removes that conflict and keeps the registry a derived index that can be rebuilt. |
| Specified in | [Governance 19.1](./governance-tooling-design-spec.md#191-overview); [Repository layout](./repository-design-spec.md#enterprise-repository-layout) |
| Source | Open question of version 3.0; owner answer, framework decision review of 2026-12-03 |

#### Q-O3 New RTV relationship types

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Are the new RTV types accepted (`rt:appliesWithin`, `rt:isContextFor`, `rt:hasRelationshipWith`, `rt:supports`, `rt:hasParty`)? |
| Decision | Yes. |
| Rationale | Needed by the worked example |
| Specified in | [Ontology Appendix B](./ontology-design-spec.md#appendix-b-relationship-type-vocabulary-12-turtle) |
| Source | Owner answer, version 3.0 |

#### Q-O4 Core IRIs or external IRIs in domains

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Do domains use core IRIs, or the IRIs of external ontologies directly? |
| Decision | Core and core extension IRIs. External ontologies only through EXTRACT, ADOPT, and ALIGN (REQ-EXT-3). |
| Rationale | Insulation from changes of external ontologies versus direct interoperability |
| Specified in | [Ontology 8.2](./ontology-design-spec.md#82-three-modes-of-use) |
| Notes | Version 3.0 asked this question for FIBO. Version 4.0 states it for any external ontology. |
| Source | Owner answer, version 3.0 |

#### Q-O6 Instance IRI policy model

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Is the instance IRI policy central, or does each provider define its own with a crosswalk? |
| Decision | Central policy (PH-10) |
| Rationale | Facts from different tools must join |
| Specified in | [Ontology 11.4](./ontology-design-spec.md#114-requirements) |
| Source | Owner answer, version 3.0 |

#### Q-O9 Place of answer templates

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Do answer templates belong in the ontology, or in the runtime? |
| Decision | In the ontology for deterministic answers; the runtime fills them with evidence references. |
| Rationale | Ownership of answer wording |
| Specified in | [Ontology 10.8](./ontology-design-spec.md#108-presentation-properties) |
| Source | Owner answer, version 3.0 |

#### Q-O11 Response when the context is unknown

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | What does the runtime do when the request has no context, or no context-specific variant matches (REQ-CTX-8)? |
| Decision | Use the default variant. The data provider reviews it as the fail-safe response. |
| Rationale | The default variant is the response for a caller whose context is not known |
| Specified in | [Ontology 11.8](./ontology-design-spec.md#118-context-specific-response-shapes) |
| Source | Owner answer, version 3.0 |

#### Q-O13 Approval of output variants

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Who approves an output variant (D-16)? |
| Decision | The data provider approves. The data classification owner also reviews a variant that gives a property with a client-confidential classification. The domain steward is informed. |
| Rationale | A variant decides what a context receives |
| Specified in | [Governance 5](./governance-tooling-design-spec.md#5-decision-rights) |
| Source | Owner answer, version 3.0 |

#### Q-O14 Product-domain view format

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Is the product-domain view module of Section 16.7 (manifest plus optional `view.ttl` with `nav:includesTerm` and `nav:includesScope`) accepted? |
| Decision | Yes. |
| Rationale | V-02 cannot check a view without a format |
| Specified in | [Ontology 16.7](./ontology-design-spec.md#167-product-domain-view-module) |
| Source | Peer review M6; Accepted by the owner on 2026-12-03 (version 4.0) |

#### Q-O15 Digest input of a tool definition

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Which digest input is canonical for an MCP tool definition (D-21)? |
| Decision | The tool name, description, and input schema, serialized as canonical JSON (RFC 8785), hashed with SHA-256. |
| Rationale | Two runtimes must compute the same digest |
| Specified in | [Ontology 11.3](./ontology-design-spec.md#113-properties) |
| Source | Peer review M11; Accepted by the owner on 2026-12-03 (version 4.0) |

#### Q-T1 Format of table results

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Which result format for table results: CSV or SPARQL Results XML/JSON? |
| Decision | CSV, because reviewers read it in a diff. |
| Rationale | Affects: Expected files |
| Specified in | [Test 7](./test-design-spec.md#7-expected-results) |
| Source | Owner answer, version 3.0 |

#### Q-T2 Reasoner products

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Which reasoner products fill the fast and full profiles? |
| Decision | The template uses ELK for the fast profile and HermiT for the full profile, with the same products for V-13 and V-14 (D-43). An enterprise can replace a reasoner only through an override with an ODR; the replacement must pass the template self-test. |
| Rationale | One named product for each profile makes the template executable and its results repeatable. |
| Specified in | [Test 11](./test-design-spec.md#11-reasoning-profiles); [Governance 25.2](./governance-tooling-design-spec.md#252-standalone-tools-and-clis) |
| Notes | Version 3.0 decision: "The platform team selects, with the same products as V-13 and V-14." Changed by D-43. |
| Source | Owner answer, version 3.0; changed by D-43 in the framework decision review of 2026-12-03 |

#### Q-T3 Masked real values in recorded responses

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Is a recorded provider response allowed to contain masked real values? |
| Decision | Synthetic values only. Masked real values need a data-protection decision. |
| Rationale | Affects: Provider tests |
| Specified in | [Test 12](./test-design-spec.md#12-test-data) |
| Source | Owner answer, version 3.0 |

#### Q-T4 When the mutation check runs

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | When does the restriction mutation check run? |
| Decision | On a schedule, on the integration build, advisory only. |
| Rationale | Affects: Run time |
| Specified in | [Test 14](./test-design-spec.md#14-coverage-and-quality-gates) |
| Source | Owner answer, version 3.0 |

#### Q-T5 Generator unit tests

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Does the test runner also run the unit tests of generators? |
| Decision | No. The generators have their own software tests (V-11 checks their output). |
| Rationale | Affects: Scope |
| Specified in | [Test 1](./test-design-spec.md#1-purpose-and-scope) |
| Source | Owner answer, version 3.0 |

#### D-32 Three layers of external ontologies

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | The framework fixes the open standards layer (OWL 2, RDF, SKOS, SHACL, PROV-O, DCAT, OWL-Time, SSSOM, DMN, FEEL). The enterprise or its domain pack chooses the foundation ontology (Q27) and the industry reference ontologies (Q28). Domain modules use only core, core extension, and RTV IRIs (REQ-EXT-3), so the foundation can change. |
| Rationale | Keeps the framework domain-neutral. Replaces the version 3.2 decision to use FIBO and OMG Commons for every enterprise. |
| Specified in | [Ontology 8](./ontology-design-spec.md#8-foundation-and-industry-ontologies) |
| Source | Owner answers, 2026-12-03 (version 4.0) |

#### D-33 Two tracks

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Track A builds the bootstrap-build template once. Track B is the work of each enterprise with the template, phase by phase. |
| Rationale | The governance tools are common to all enterprises. Only the content, decisions, and adapters are specific. |
| Specified in | [Governance 23.2](./governance-tooling-design-spec.md#232-roadmap); [Bootstrap build plan 1. Purpose](./bootstrap-build-plan.md#1-purpose); [Adopter guide 1. Purpose](./adopter-phase-guide.md#1-purpose) |
| Source | Owner answers, 2026-12-03 (version 4.0) |

#### D-34 Decision file, ODRs, and phase gate

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Each enterprise records its decision outcomes in `governance/decisions.yaml`, with an ODR for each outcome. `onto-gov phase check` confirms the decisions that a phase needs before it starts. The build-phase documents show a generated list of the decisions made. |
| Rationale | Decisions that only exist in prose cannot be checked by tools. |
| Specified in | [Governance 25.6](./governance-tooling-design-spec.md#256-decision-file-and-phase-gate); [Governance 20.4](./governance-tooling-design-spec.md#204-governance-configuration); [Governance Appendix G](./governance-tooling-design-spec.md#appendix-g-decision-file-schema) |
| Source | Owner answers, 2026-12-03 (version 4.0) |

#### D-35 Toolchain

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | The CLIs are Python (RDFLib, pySHACL). They run pinned JVM tools (ROBOT with OWL reasoners and profile validators) inside one versioned toolkit image. |
| Rationale | Reasoners and OWL profile validators are JVM tools. One image gives the same results on a laptop and in CI. |
| Specified in | [Governance 25.2](./governance-tooling-design-spec.md#252-standalone-tools-and-clis); [Governance 11. Toolkit image](./governance-tooling-design-spec.md#11-toolkit-image) |
| Source | Owner answers, 2026-12-03 (version 4.0) |

#### D-36 Adapters with file-based reference implementations

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | Every interaction with an enterprise system goes through an adapter interface. The template ships a file-based reference adapter and contract tests for each interface. |
| Rationale | Every tool and workflow runs end to end before any enterprise system is connected. |
| Specified in | [Governance 25.4](./governance-tooling-design-spec.md#254-adapter-interfaces); [Governance 25.1](./governance-tooling-design-spec.md#251-principles) |
| Source | Owner answers, 2026-12-03 (version 4.0) |

#### D-37 Distribution and CI

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | The template is the folder `bootstrap-build/` of the distribution repository, published as a GitHub template repository. No CI service is required: each pipeline is one command (`scripts/ci-run <pipeline>` in the template, `tools/check` in the distribution repository) that a person, a Git hook, a scheduler, or a CI service can start. The template ships optional wrappers for GitHub Actions and Jenkins in `ci/`, which `onto-gov ci install` puts in place. Amended 2026-12-09 (owner request): the corporate GitHub where the build and the enterprise repositories run can disable or restrict GitHub Actions. Before, GitHub Actions was the first CI target. |
| Rationale | One place for the specifications and the template. Checks, gates, and releases work where no CI service is available, and any CI service can call the same commands (Governance REQ-CI-1 to REQ-CI-5). |
| Specified in | [Repository Distribution repository layout](./repository-design-spec.md#distribution-repository-layout); [Bootstrap build plan Stage A1: Skeleton, toolkit image, `onto-gov`, and CI](./bootstrap-build-plan.md#stage-a1-skeleton-toolkit-image-onto-gov-and-ci); [Governance 25.5](./governance-tooling-design-spec.md#255-what-the-distribution-contains) (publication, D-49) |
| Source | Owner answers, 2026-12-03 (version 4.0) |

#### D-38 Domain packs and the scope of the distribution

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | The distribution ships the framework, the template, and domain packs. A domain pack ships the Phase 0 build of one industry with its decisions. Phase 1 and later builds are specific to each enterprise and are not in the distribution. |
| Rationale | Later phases follow the internal workflows, tools, and practices of each enterprise. |
| Specified in | [Governance 25.5](./governance-tooling-design-spec.md#255-what-the-distribution-contains); [Adopter guide 1. Purpose](./adopter-phase-guide.md#1-purpose); [FS pack 1. Purpose and scope](./domains/financial-services/fs-domain-spec.md#1-purpose-and-scope) |
| Source | Owner answers, 2026-12-03 (version 4.0) |

#### D-39 Neutral core and core extensions

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | The framework core is domain-neutral (party, role, agreement, product, quantity, time, identifier, event, state, objective, location, document). A domain pack may add one core extension module with industry classes (REQ-CORE-4). |
| Rationale | Every industry uses the same core. Industry classes stay with the pack. |
| Specified in | [Ontology 7](./ontology-design-spec.md#7-enterprise-core); [FS pack 4. Financial services core extension](./domains/financial-services/fs-domain-spec.md#4-financial-services-core-extension) |
| Source | Owner answers, 2026-12-03 (version 4.0) |

#### D-40 Reference fixture and domain samples

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | The template ships a small domain-neutral reference fixture that proves every tool. Each domain pack adds its own fixture. A short retail sample shows portability. |
| Rationale | The tools are proved without industry content; packs prove their own content. |
| Specified in | [Ontology 18](./ontology-design-spec.md#18-reference-fixture-service-agreements); [Ontology Appendix F](./ontology-design-spec.md#appendix-f-portability-sample-retail-order-fulfillment) |
| Source | Owner answers, 2026-12-03 (version 4.0) |

#### D-41 Baseline rules of a domain pack

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | A domain pack ships rule types, rule templates, and hint types as a baseline with Provisional maturity. Rule instances with values ship only as samples (`test_only: true`). |
| Rationale | Rule values depend on jurisdiction and time. A sample must not become an enterprise rule. |
| Specified in | [FS pack 6. Baseline rule types, hint types, and samples](./domains/financial-services/fs-domain-spec.md#6-baseline-rule-types-hint-types-and-samples) |
| Source | Owner answers, 2026-12-03 (version 4.0) |

#### Q32 License of the distribution

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | Under which license is the distribution (specifications, template, and domain packs) published? |
| Decision | The Apache License, Version 2.0, for the whole distribution: specifications, template, and domain packs. Copyright holder: Mevan Samaratunga. Contributions are accepted with a Developer Certificate of Origin sign-off, which CI checks. Packs do not contain external ontology files; `onto-gov init` gets the pinned releases, and extracted modules keep the source copyright and license. The template generates a third-party notices file and fails the build on a license outside its allowlist. The license does not apply to the content that an enterprise makes with the template. |
| Rationale | Enterprises copy and change the template and keep their ontologies private, so a permissive license is necessary. Apache-2.0 has an explicit patent grant and is compatible with the bundled components; HermiT (LGPL 3.0) is used without change. One license for prose and code covers the snippets that adopters copy from the specifications. FIBO is MIT-licensed; the license of the pinned OMG Commons release is confirmed at pack release (REQ-LIC-4). |
| Specified in | [Governance 25.5](./governance-tooling-design-spec.md#255-what-the-distribution-contains) (REQ-LIC-1 to REQ-LIC-5); [Repository: distribution layout](./repository-design-spec.md#distribution-repository-layout); [Bootstrap build plan Stage A0](./bootstrap-build-plan.md#stage-a0-setup); [README 1](./README.md#1-what-the-distribution-contains) |
| Source | Version 4.0; owner answer, framework decision review of 2026-12-03 |

#### Q26 Merge of facts across sub-domains

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Question | A question at canonical scope covers every sub-domain that specializes the grounded terms. How do the facts of several sub-domains merge when they describe one shared entity, such as a household or a person? |
| Decision | Both mechanisms. A system-of-record claim may have canonical scope (REQ-LOS-3); only the primary domain owner approves it, and it decides precedence across the sub-domains of that canonical ontology. Equal values are one fact, and a value from only one scope is kept. Differing values without a claim are an ambiguity: they stay in their call graphs with provenance and do not enter the graph that the reasoner and the formulas use, so a formula that needs the value does not run and the answer states the conflict (REQ-LOS-7). The runtime adds exactly one `core:asOfDate`, the as-of time of the question; mappings do not produce it, and a tool's own as-of time is provenance (REQ-TLV-15). The detector raises the advisory finding C-XSC when two sub-domains provide one property for one canonical class with no claim of canonical scope. |
| Rationale | Claims of sub-domain scope cannot decide between sub-domains. A conflict on a functional property would make the whole working ABox inconsistent if both values reached the reasoner. The rules keep the decision with the primary domain owner, never choose silently, and limit the effect of a conflict to the formulas that need the value. |
| Specified in | [Ontology 11.4](./ontology-design-spec.md#114-requirements) (REQ-TLV-15); [Ontology 11.6](./ontology-design-spec.md#116-how-an-agent-builds-the-working-abox); [Ontology 16.6](./ontology-design-spec.md#166-provider-binding-module-the-line-of-sight-to-data-providers) (REQ-LOS-3, REQ-LOS-7); [Governance 12.6](./governance-tooling-design-spec.md#126-checks-for-tool-safety-fixtures-and-data-conformance) (V-40); [Governance 13.1](./governance-tooling-design-spec.md#131-finding-types) (C-XSC); [FS pack 9](./domains/financial-services/fs-domain-spec.md#9-worked-example-household-wealth-planning) |
| Source | Peer review of set 12022026-1302, Risk 3; owner answer, framework decision review of 2026-12-03 |

#### D-45 Agent skills and agents in the template

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | The template distributes the agent skills and agents of Tier 1 and Tier 2 (Agent skills and agents design specification, Sections 4 and 6). They help people use the common tooling layer. They prepare work and call the CLIs; the checks and the owners decide (REQ-AI-1 to REQ-AI-8). Skills for framework maintainers stay in the distribution repository. |
| Rationale | Much governance work is still manual: Phase 0 decisions, modeling, tool binding, review, and triage. Skills give each enterprise the same tested procedures, and agents give each role a limited write scope. |
| Specified in | [Agent skills 2](./agent-skills-design-spec.md#2-ground-rules); [Agent skills 4](./agent-skills-design-spec.md#4-skill-catalog); [Agent skills 6](./agent-skills-design-spec.md#6-agents); [Bootstrap build plan Stage A10](./bootstrap-build-plan.md#stage-a10-agent-skills-and-agents) |
| Source | Owner answers, 2026-12-03 (Tier 1 and Tier 2) |

#### D-50 Framework vocabulary IRI space

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | The framework vocabularies (RTV, CRV, TLV, `ent`, and `nav`) have one IRI space, `{framework-base}`, that does not depend on the enterprise base IRI (PH-01). Every enterprise that uses a template version has the same IRIs and the same files for them. The core and the core extension of a pack stay under the enterprise base. The framework owner sets the value of `{framework-base}` before Stage A4 of the bootstrap build plan. |
| Rationale | A rule, a tool descriptor, or a test written against the CRV or the TLV must work in every enterprise. One IRI space makes the vocabulary files identical and lets `onto-gov upgrade` replace them as template-owned files (D-44). PH-01 stays an enterprise decision for enterprise content. |
| Specified in | [Ontology 5.1](./ontology-design-spec.md#51-base-iri); [Ontology 5.2](./ontology-design-spec.md#52-module-types) (REQ-NS-7); [Governance 25.7](./governance-tooling-design-spec.md#257-template-versions-and-upgrade) (Table 25-6) |
| Source | Peer review of version 4.1 (finding GAP-7); owner answer, 2026-12-03 |

#### D-51 Provenance of payload mapping output

| Field | Value |
|---|---|
| Type | Framework decision |
| Status | Decided |
| Decision | A payload mapping writes the triples of one tool call in one named graph. It records the provenance of the call (tool, tool version, call identifier, retrieval time, as-of time) as PROV-O triples about that graph, inside that graph. It does not use RDF reification or RDF-star for each triple. |
| Rationale | One graph for each call gives the provenance of every fact it holds at the cost of a few triples. It works in RDF 1.1 and in every triple store that supports named graphs. RML processors write named graphs. Per-triple provenance would need RDF-star, which the toolkit components do not all support. |
| Specified in | [Ontology 11.4](./ontology-design-spec.md#114-requirements) (REQ-TLV-6, REQ-TLV-13, REQ-TLV-16); [Governance 12.6](./governance-tooling-design-spec.md#126-checks-for-tool-safety-fixtures-and-data-conformance) (V-40) |
| Source | Peer review of version 4.1 (finding GAP-4); owner answer, 2026-12-03 |

### 3.2 Framework defaults

A framework default applies to every enterprise until the enterprise overrides it in its decision file, with an ODR (REQ-GATE-3).

| ID | Title | Status |
|---|---|---|
| [Q4](#q4-lens-taxonomies-of-version-1) | Lens taxonomies of version 1 | Decided |
| [Q19](#q19-reasoner-for-the-fast-profile) | Reasoner for the fast profile | Decided |
| [Q-O12](#q-o12-jurisdiction-scheme-and-iso-3166) | Jurisdiction scheme and ISO 3166 | Decided |
| [D-42](#d-42-payload-mapping-language) | Payload mapping language | Decided |
| [D-43](#d-43-toolkit-components) | Toolkit components | Decided |
| [D-44](#d-44-template-versioning-and-upgrade) | Template versioning and upgrade | Decided |
| [D-46](#d-46-packaging-for-more-than-one-coding-agent) | Packaging for more than one coding agent | Decided |
| [D-47](#d-47-headless-runs-in-ci) | Headless runs in CI | Decided |
| [D-48](#d-48-source-types-and-extractors-of-onto-from-code) | Source types and extractors of onto-from-code | Decided |
| [D-49](#d-49-publication-of-the-template-repository-and-the-toolkit-image) | Publication of the template repository and the toolkit image | Decided |


#### Q4 Lens taxonomies of version 1

| Field | Value |
|---|---|
| Type | Framework default |
| Status | Decided |
| Default | The user intent / journey task taxonomy (verbs) and the data-concept taxonomy (nouns). Other taxonomies join later through the hub. |
| Override | The enterprise records another outcome in the `overrides` list of its decision file, with an ODR (REQ-GATE-3). |
| Rationale | Adapters to build first |
| Specified in | [Ontology 14.1](./ontology-design-spec.md#141-purpose) |
| Source | Owner answer, version 3.0 |

#### Q19 Reasoner for the fast profile

| Field | Value |
|---|---|
| Type | Framework default |
| Status | Decided |
| Default | ELK through ROBOT, with the OWL 2 EL profile test and the rules of Test Design Specification Section 11. HermiT for the full profile. Evaluate a reasoner that covers OWL 2 EL and OWL 2 RL in Track A. |
| Override | The enterprise records another outcome in the `overrides` list of its decision file, with an ODR (REQ-GATE-3). |
| Rationale | The profile split (D-30) keeps most EL closures in OWL 2 EL. A module whose main part stays outside OWL 2 EL uses the slower full profile for absence claims. A combined EL and RL reasoner would cover more of them. |
| Specified in | [Test 11](./test-design-spec.md#11-reasoning-profiles); [Governance 12.2](./governance-tooling-design-spec.md#122-competency-questions) |
| Source | Peer review M7; Accepted by the owner on 2026-12-03 (version 4.0) |

#### Q-O12 Jurisdiction scheme and ISO 3166

| Field | Value |
|---|---|
| Type | Framework default |
| Status | Decided |
| Default | Own scheme with reviewed mappings to ISO 3166, because a jurisdiction can be a regulatory region that is not a country. |
| Override | The enterprise records another outcome in the `overrides` list of its decision file, with an ODR (REQ-GATE-3). |
| Rationale | Jurisdictions of rules are not always countries |
| Specified in | [Ontology 14.2](./ontology-design-spec.md#142-taxonomy-roles) |
| Source | Owner answer, version 3.0 |

#### D-42 Payload mapping language

| Field | Value |
|---|---|
| Type | Framework default |
| Status | Decided |
| Criticality | Critical |
| Needed by | Track A, Stage A2 |
| Owner | Framework owner |
| Default | RML: RML-Core, RML-IO (JSON source), and RML-FNML (functions), as the W3C Knowledge Graph Construction Community Group final reports define them. Authors write and review mappings in YARRRML; `onto-map` converts them to RML Turtle, and releases contain the Turtle form. The template runs mappings with Morph-KGC; the runtime may use any RML processor that passes the mapping test suite of the template. Each payload goes to the mapping in a call envelope that carries the provenance values (REQ-TLV-13). Released mappings use only the functions of the template function list (REQ-TLV-14). Replaces placeholder PH-15. |
| Override | The enterprise records another outcome in the `overrides` list of its decision file, with an ODR (REQ-GATE-3). |
| Rationale | The mapping language is a contract between data providers, the governance pipeline, and the runtime. RML is declarative, so reviewers can read it and checks can analyse it, and it can mint IRIs from templates (REQ-TLV-5). RML is a community specification, not a W3C Recommendation. The release form in Turtle and the mapping test suite keep the runtime free to choose its processor. The call envelope gives the mapping the provenance values that the payload does not hold. The function list keeps mappings portable between processors. |
| Specified in | [Ontology 11.4](./ontology-design-spec.md#114-requirements) (REQ-TLV-12 to REQ-TLV-14); [Ontology 11.3](./ontology-design-spec.md#113-properties); [Governance 12.6](./governance-tooling-design-spec.md#126-checks-for-tool-safety-fixtures-and-data-conformance) (V-40); [Governance 25.2](./governance-tooling-design-spec.md#252-standalone-tools-and-clis); [Bootstrap build plan Stage A2](./bootstrap-build-plan.md#stage-a2-module-checks-the-test-runner-and-the-mapping-runner) |
| Source | Version 4.0 proposal; PH-15 of version 3.2; owner answer, framework decision review of 2026-12-03 |

#### D-43 Toolkit components

| Field | Value |
|---|---|
| Type | Framework default |
| Status | Decided |
| Criticality | Critical |
| Needed by | Track A, Stage A1 |
| Owner | Framework owner |
| Default | The components of Governance Table 25-2: Python with RDFLib and pySHACL; ROBOT with ELK (fast profile) and HermiT (full profile); `owlrl` (RDFLib OWL-RL) on Oxigraph for the OWL 2 RL closure; Morph-KGC (D-42); Oxigraph as the embedded store; FEEL-Scala for FEEL and DMN-Scala for DMN files; SHA-256 over JSON canonicalized by RFC 8785. Stage A1 pins the exact versions in a lock file (REQ-CTL-4). The specifications do not fix version numbers. |
| Override | The enterprise records another outcome in the `overrides` list of its decision file, with an ODR (REQ-GATE-3). A replacement must pass the template self-test. |
| Rationale | The template needs named components so that Stage A1 can build the image without a further choice. `owlrl` is maintained by the RDFLib project and can run on Oxigraph. FEEL-Scala is maintained, accepts custom functions (the enterprise function library of Q5), and runs on the JVM that the image already has for ROBOT. |
| Specified in | [Governance 11](./governance-tooling-design-spec.md#11-toolkit-image); [Governance 25.2](./governance-tooling-design-spec.md#252-standalone-tools-and-clis); [Test 11](./test-design-spec.md#11-reasoning-profiles) |
| Notes | HermiT is licensed under LGPL 3.0; the other components have permissive licenses. Q32 takes this into account. Q-T2 now points to this record. |
| Source | Version 4.0 proposal; owner answer, framework decision review of 2026-12-03 |

#### D-44 Template versioning and upgrade

| Field | Value |
|---|---|
| Type | Framework default |
| Status | Decided |
| Criticality | High |
| Needed by | Track A, Stage A11 |
| Owner | Framework owner |
| Default | Four versions (Governance Table 25-5): the framework (MAJOR.MINOR), the template and each domain pack (semantic versioning, each stating what it supports), and the toolkit image (same version as the template). Every file of an enterprise repository is template-owned, pack-owned, or enterprise-owned (Table 25-6); `governance/template.lock` records the versions and a digest of each template-owned and pack-owned file. `onto-gov upgrade --to <version> [--pack-version <version>]` replaces only template-owned files (and pack-owned files on request), applies the migration steps of each major version in order, stops on a locally changed template-owned file, and opens one pull request. A new check is advisory in a minor release and blocking only in a major release. A new catalog record for a phase that already passed its gate opens a work item and does not block CI. The release notes state the supported template versions; the specification sets no support period. |
| Override | An enterprise chooses when it upgrades, and may make a new check blocking earlier. It cannot change the versioning scheme or the file ownership classes. |
| Rationale | A repository made from a GitHub template repository has its own history, so Git cannot merge template changes. The ownership classes and the lock file let the upgrade change tool files without touching enterprise content. The advisory-first rule and the phase rule keep an upgrade from breaking a running enterprise. |
| Specified in | [Governance 25.7](./governance-tooling-design-spec.md#257-template-versions-and-upgrade) (REQ-UPG-1 to REQ-UPG-7); [Governance Appendix G](./governance-tooling-design-spec.md#appendix-g-decision-file-schema); [Repository layout](./repository-design-spec.md#enterprise-repository-layout); [Bootstrap build plan Stage A11](./bootstrap-build-plan.md#stage-a11-template-release) |
| Source | Version 4.0 proposal; owner answer, framework decision review of 2026-12-03 |

#### D-46 Packaging for more than one coding agent

| Field | Value |
|---|---|
| Type | Framework default |
| Status | Decided |
| Criticality | High |
| Needed by | Track A, Stage A10 |
| Owner | Framework owner |
| Default | Neutral sources: skills in `source/skills/<name>/` (Agent Skills format, portable fields only) and agents in `source/agents/<name>.md`. `onto-agent render` generates the skill and agent files of each coding agent that the enterprise selects (Q36), in the folders of `source/agents/targets.yaml`: for example `.claude/` for Claude Code, `.cursor/` for the Grok Build desktop app, `.grok/` for the Grok Build terminal app, and `.github/skills/` and `.github/agents/` for GitHub Copilot. Each selected coding agent finds exactly one copy of each skill and agent (REQ-PKG-3). Generated files are committed and never edited; `governance/agents.lock` records them. `AGENTS.md` is the only instruction file; a `CLAUDE.md` that imports it is generated only when an enterprise records in Q36 that its Claude Code setup does not read `AGENTS.md`. |
| Override | The enterprise selects its coding agents in Q36. It cannot change the rendering rules. |
| Rationale | The owner requires that the skills work in Claude Code, Grok Build (formerly Cursor; any model that it offers), and GitHub Copilot, with one neutral source generated for each tool, and `AGENTS.md` as the instruction file because the tools converge on it. Coding agents also read the folders of other coding agents, so the render selects the folders that give each selected coding agent exactly one copy. Vendor folders are data in `targets.yaml`, so a vendor change is a data change. |
| Specified in | [Agent skills 3](./agent-skills-design-spec.md#3-packaging-for-more-than-one-coding-agent) (REQ-PKG-1 to REQ-PKG-7); [Agent skills 6.2](./agent-skills-design-spec.md#62-agent-definition-and-rendering); [Repository layout](./repository-design-spec.md#enterprise-repository-layout); [Governance 25.7](./governance-tooling-design-spec.md#257-template-versions-and-upgrade) |
| Notes | Vendors change their discovery folders. The template self-test checks the discovery before each release (REQ-EVAL-3). Amended 2026-12-06: on 2026-11-30 Cursor was renamed the Grok Build desktop app, and the Grok Build terminal app took over the Cursor agent harness. The two apps read different folders, so `targets.yaml` has the targets `grok-build-desktop` and `grok-build-terminal` in place of `cursor`. The rendering rules (REQ-PKG-3) did not change. |
| Source | Owner answers, 2026-12-03 (tool-neutral; neutral sources generated for each tool; `AGENTS.md`); owner request, 2026-12-06 (Cursor and Grok Build are one product) |

#### D-47 Headless runs in CI

| Field | Value |
|---|---|
| Type | Framework default |
| Status | Decided |
| Criticality | High |
| Needed by | Track A, Stage A10 |
| Owner | Framework owner |
| Default | `onto-agent run` runs a skill headless: the CLIs prepare a deterministic input bundle; a runner adapter starts Claude Code (`claude -p`), the Grok Build terminal app (`grok -p`), or GitHub Copilot (`copilot -p`) with least permissions; `onto-agent` validates the output against the skill schema; CI posts the comment, opens the pull request, or writes the work item. Headless runs are advisory and never block a merge. The reference runner adapter is off. The template ships optional wrappers for GitHub Actions and Jenkins in `ci/` (D-37); the `agents` pipeline of `scripts/ci-run` starts a run without a CI service. The distribution contains no coding-agent CLI: the template has a recipe, and the enterprise builds a runner image (toolkit image plus the selected CLI, pinned) (REQ-HL-7). A run on an input bundle with the digest of a completed run is not repeated (REQ-HL-8). Headless runs may open draft pull requests, only through a bot identity that cannot approve or merge and is not a code owner (REQ-HL-9). |
| Override | The enterprise records another outcome in the `overrides` list of its decision file, with an ODR (REQ-GATE-3). |
| Rationale | The owner requires headless runs that an enterprise can start from its CI service or any scheduler, for example Jenkins or GitHub Actions through the optional wrappers of `ci/`. A deterministic input bundle and CI-side actions keep the model away from repository writes and make runs repeatable and auditable. The coding-agent CLIs have vendor licenses, so they are not in the Apache-licensed distribution. Reusing completed runs keeps cost predictable and matches REQ-CTL-6. Owner approval still gates every draft pull request. |
| Specified in | [Agent skills 7](./agent-skills-design-spec.md#7-headless-runs-in-ci) (REQ-HL-1 to REQ-HL-9); [Governance 25.2](./governance-tooling-design-spec.md#252-standalone-tools-and-clis); [Governance 25.3](./governance-tooling-design-spec.md#253-workflows-that-need-enterprise-systems); [Governance 25.4](./governance-tooling-design-spec.md#254-adapter-interfaces); [Bootstrap build plan Stage A10](./bootstrap-build-plan.md#stage-a10-agent-skills-and-agents) |
| Source | Owner answers, 2026-12-03 (headless in CI; runner image, run reuse, and draft pull requests through a bot identity accepted) |

#### D-48 Source types and extractors of onto-from-code

| Field | Value |
|---|---|
| Type | Framework default |
| Status | Decided |
| Criticality | Medium |
| Needed by | Track A, Stage A10 |
| Owner | Framework owner |
| Default | Source types: SQL DDL; OpenAPI and JSON Schema; GraphQL; Protocol Buffers; dbt; Java (JPA and Hibernate entities, records and POJOs, Jackson DTOs, Spring controllers); Python (SQLAlchemy, Django, Pydantic); JavaScript and TypeScript for Node.js (interfaces and types, TypeORM, Sequelize, Prisma, Mongoose, Zod, NestJS, Express). Deterministic extractors write one source model; the model does not parse code. Components: `sqlglot`, `graphql-core`, `protoc` with the `protobuf` library, `tree-sitter` with the Java, JavaScript, and TypeScript grammars and template framework patterns, the Python `ast` module, template readers for Prisma, OpenAPI, JSON Schema, and dbt, and `detect-secrets`. Each run writes a coverage report (REQ-SRC-7). Other source types use the extractor plug-in interface, with contract tests on the source model (REQ-SRC-8). The components extend D-43 and pass the license check (REQ-LIC-2). |
| Override | The enterprise adds source types through the extractor plug-in interface. A replacement of a template extractor is an override with an ODR (REQ-GATE-3). |
| Rationale | Deterministic extraction gives repeatable candidates with source locations, can be tested, and sends only the source model and short extracts to the model provider (REQ-SRC-4). The coverage report shows what the extractors did not recognize, so a gap in extraction does not look like a gap in the domain. The plug-in interface lets an enterprise add source types without a change to the template. |
| Specified in | [Agent skills 5](./agent-skills-design-spec.md#5-ontology-candidates-from-source-code) (REQ-SRC-1 to REQ-SRC-8); [Governance 25.2](./governance-tooling-design-spec.md#252-standalone-tools-and-clis); [Repository layout](./repository-design-spec.md#enterprise-repository-layout); [Bootstrap build plan Stage A10](./bootstrap-build-plan.md#stage-a10-agent-skills-and-agents) |
| Source | Owner answers, 2026-12-03 (source types; extractors, coverage report, and plug-in interface accepted) |

#### D-49 Publication of the template repository and the toolkit image

| Field | Value |
|---|---|
| Type | Framework default |
| Status | Decided |
| Criticality | High |
| Needed by | Track A, Stage A11 |
| Owner | Framework owner |
| Default | Each template release copies `bootstrap-build/` at the release tag to a separate template repository, `{template-repository}`, commits and tags it with the template version, and marks it as a GitHub template repository. Nobody changes the template repository directly (REQ-DIST-1, REQ-DIST-2). The toolkit image recipe is in `source/pipelines/toolkit-image/`; each release builds the image and publishes it to `{image-registry}` with the template version, and the release notes give its digest (REQ-DIST-3). Enterprises refer to the image by digest: they use the published image, mirror it (Q22), or build it from the recipe and pass the template self-test (REQ-DIST-4). The framework owner sets `{template-repository}` and `{image-registry}` at the first release. |
| Override | An enterprise chooses how it gets the toolkit image (REQ-DIST-4). It cannot change the publication of the distribution. |
| Rationale | A GitHub template repository must be a full repository, so the folder of D-37 needs a publication step. Every CLI runs in the toolkit image, so adopters need a defined way to get it; a published image with a digest gives the same tools everywhere, and the recipe lets an enterprise build its own image under its own controls. |
| Specified in | [Governance 25.5](./governance-tooling-design-spec.md#255-what-the-distribution-contains) (REQ-DIST-1 to REQ-DIST-4); [Repository: distribution layout](./repository-design-spec.md#distribution-repository-layout); [Bootstrap build plan Stage A11](./bootstrap-build-plan.md#stage-a11-template-release) |
| Source | Gaps found while writing the root README, 2026-12-03; owner answer, 2026-12-03 (accepted; names set at the first release) |

### 3.3 Open framework questions

None. A new framework question gets the next free number and is listed here until the framework owner decides it.


---

## 4. Enterprise decision catalog

The enterprise records the outcome of each record in its decision file. The column "FS pack outcome" shows the outcome when the enterprise applies the financial-services pack. The [adopter phase guide](./adopter-phase-guide.md) and the Phase 0 build of each pack use this catalog.

### 4.1 Phase 0

The stage of a record is the stage in which the enterprise decides it. The exit gate of Stage n is `onto-gov phase check 0 --stage n`. It needs an outcome, a decision date, and an ODR for every record of Stages 0 to n, of every criticality (Governance and Tooling Specification REQ-GATE-1, REQ-GATE-4).

**Stage 0: Decisions**

| ID | Title | Criticality | Owner | FS pack outcome |
|---|---|---|---|---|
| [Q29](#q29-domain-pack) | Domain pack | Critical | Council; standards governance team | financial-services |
| [Q27](#q27-foundation-ontology) | Foundation ontology | Critical | Standards governance team; council | OMG Commons Ontology Library |
| [PH-01](#ph-01-enterprise-base-iri) | Enterprise base IRI | Critical | Standards governance team |  |
| [Q21](#q21-source-control-identity-and-ci-services) | Source-control, identity, and CI services | Critical | Platform owners |  |


**Stage 1: Repository and governance foundation**

| ID | Title | Criticality | Owner | FS pack outcome |
|---|---|---|---|---|
| [Q23](#q23-access-control-groups-for-code-owners) | Access-control groups for code owners | High | Platform owners; domain owners |  |
| [P-03](#p-03-council-meeting-cadence) | Council meeting cadence | High | Council charter |  |
| [Q17](#q17-owner-of-the-use-case-register) | Owner of the use-case register | High | Council |  |
| [Q36](#q36-coding-agents-for-the-agent-skills) | Coding agents for the agent skills | High | Platform team; developer tooling owner |  |


**Stage 2: Pipeline and adapters**

| ID | Title | Criticality | Owner | FS pack outcome |
|---|---|---|---|---|
| [Q22](#q22-build-and-release-locations) | Build and release locations | High | Platform owners |  |
| [Q33](#q33-adapter-of-each-workflow) | Adapter of each workflow | High | Platform owners; workflow owners |  |
| [P-20](#p-20-test-time-budgets) | Test time budgets | High | Platform lead |  |
| [Q35](#q35-sources-that-agent-skills-may-read-and-send-to-a-model-provider) | Sources that agent skills may read and send to a model provider | High | Security; data classification owner; council |  |


**Stage 3: Standards layer**

| ID | Title | Criticality | Owner | FS pack outcome |
|---|---|---|---|---|
| [PH-02](#ph-02-pinned-external-releases) | Pinned external releases | High | Standards governance team | Not decided by the pack. The pack names the FIBO and Commons releases that its fixture was tested with. |
| [PH-03](#ph-03-verified-external-iris) | Verified external IRIs | High | Standards governance team |  |
| [PH-08](#ph-08-core-and-core-extension-definitions) | Core and core extension definitions | High | Standards governance team | Draft definitions of `corefs` (pack Table 4-1) |
| [PH-10](#ph-10-instance-iri-policy) | Instance IRI policy | High | Standards governance team, with data providers |  |
| [Q28](#q28-industry-reference-ontologies) | Industry reference ontologies | High | Standards governance team; domain owners | FIBO, Release-maturity ontologies, one pinned FIBO Production release |
| [Q30](#q30-core-extension) | Core extension | High | Standards governance team | `corefs` with the classes of pack Table 4-1 |


**Stage 4: Taxonomy hub**

| ID | Title | Criticality | Owner | FS pack outcome |
|---|---|---|---|---|
| [PH-04](#ph-04-partitioning-taxonomy-source) | Partitioning taxonomy source | High | Taxonomy owner of the subject-area taxonomy |  |
| [PH-17](#ph-17-intent-capability-journey-and-data-concept-scheme-sources-and-owners) | Intent, capability, journey, and data-concept scheme sources and owners | High | Taxonomy owners, with product and domain owners |  |


**Stage 5: Fixture**

| ID | Title | Criticality | Owner | FS pack outcome |
|---|---|---|---|---|
| [Q24](#q24-first-domain) | First domain | High | Council; domain owners |  |


#### Q29 Domain pack

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | Critical |
| Needed by | Phase 0, Stage 0 |
| Owner | Council; standards governance team |
| Question | Which domain pack does `onto-gov init` apply, or none? |
| FS pack outcome | financial-services |
| Guidance | Choose the pack of the industry of the enterprise. Without a pack, the enterprise also decides Q27, Q28, and Q30. |
| Used in | [Adopter guide 3. Phase 0 without a domain pack](./adopter-phase-guide.md#3-phase-0-without-a-domain-pack) |
| Source | Version 4.0 |

#### Q27 Foundation ontology

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | Critical |
| Needed by | Phase 0, Stage 0 |
| Owner | Standards governance team; council |
| Question | Which upper or mid-level ontology does the neutral core adopt or align to, or none? |
| FS pack outcome | OMG Commons Ontology Library |
| Guidance | Score the candidates with the criteria of Ontology Table 8-3 and record the scores in the ODR. |
| Used in | [Ontology 8.3](./ontology-design-spec.md#83-selection-criteria) |
| Source | Version 4.0 (replaces the version 3.2 decision to use OMG Commons for every enterprise) |

#### PH-01 Enterprise base IRI

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | Critical |
| Needed by | Phase 0, Stage 0 |
| Owner | Standards governance team |
| Guidance | Choose a stable HTTP IRI base under enterprise control. Do not use a host name of a system. Record it in an Ontology Decision Record. |
| Used in | [Ontology 5.1](./ontology-design-spec.md#51-base-iri) |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### Q21 Source-control, identity, and CI services

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | Critical |
| Needed by | Phase 0, Stage 0 |
| Owner | Platform owners |
| Question | Which approved source-control, identity, and CI services does the repository use? |
| Framework default | GitHub, with the GitHub source control adapter. CI service: none; people and Git hooks run `scripts/ci-run` (D-37). When the enterprise approves a CI service, `onto-gov ci install github` or `onto-gov ci install jenkins` adds its wrapper. |
| Guidance | **Use this template** needs GitHub. An enterprise that uses other source control clones `{template-repository}` at the release tag, pushes it to its own system, and runs `onto-gov init` there. Q21 then decides where the repository lives and which CI runs it. Other CI services call the same CLIs (Governance REQ-DIST-5). |
| Used in | [Adopter guide Stage 0: Decisions](./adopter-phase-guide.md#stage-0-decisions); [Adopter guide Stage 1: Repository and governance foundation](./adopter-phase-guide.md#stage-1-repository-and-governance-foundation) |
| Source | Repository Design Specification, Build Phase 0, and Governance 24.1 (unnumbered open items in version 3.0) |

#### Q23 Access-control groups for code owners

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 1 |
| Owner | Platform owners; domain owners |
| Question | Which identity groups map to the folder-level code owners of the repository? |
| Guidance | Map each owner group of `governance/owners.yaml` to an identity group of the enterprise. `onto-gov owners build` generates the code owner file from this mapping (Governance REQ-OWN-2). Use groups, not persons, so that a change of staff does not change the file. |
| Used in | [Repository: Open decisions](./repository-design-spec.md#open-decisions) |
| Source | Repository Design Specification, Build Phase 0, and Governance 24.1 (unnumbered open items in version 3.0) |

#### P-03 Council meeting cadence

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 1 |
| Owner | Council charter |
| Question | Council meeting cadence. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Governance 4](./governance-tooling-design-spec.md#4-roles); [Governance 14.3](./governance-tooling-design-spec.md#143-forums) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### Q17 Owner of the use-case register

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 1 |
| Owner | Council |
| Question | Who owns the use-case register and the maturity self-assessment (Section 20.5)? |
| Guidance | Name one owner for the use-case register and the maturity self-assessment (Governance REQ-UC-1, REQ-UC-3). Each business owner keeps its own entries. Record the owner in an ODR. |
| Framework default | The council secretariat, with each business owner for its entries. |
| Used in | [Governance 20.5](./governance-tooling-design-spec.md#205-use-case-register-and-maturity-self-assessment) |
| Source | Peer review m19 |

#### Q36 Coding agents for the agent skills

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 1 |
| Owner | Platform team; developer tooling owner |
| Question | For which coding agents does `onto-agent render` generate the skill and agent files: Claude Code, Grok Build (desktop app, terminal app, or both), GitHub Copilot, or a combination? Does the Claude Code setup of the enterprise read `AGENTS.md`? |
| Framework default | Claude Code, Grok Build (both apps), and GitHub Copilot; Claude Code reads `AGENTS.md` |
| Guidance | Select the coding agents that the developers and the CI runner (Q34) use. When the Claude Code setup does not read `AGENTS.md` (for example when it cannot load its feature settings), record it; the render then generates a `CLAUDE.md` that imports `AGENTS.md`. |
| Used in | [Agent skills 3.2](./agent-skills-design-spec.md#32-sources-and-rendering) |
| Source | Version 4.1; owner answer, 2026-12-03 |

#### Q22 Build and release locations

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 2 |
| Owner | Platform owners |
| Question | Where do the pipeline build outputs and the signed enterprise releases go? |
| Framework default | The folders of the reference adapters (Governance Table 25-4) |
| Guidance | Also decide where the toolkit image comes from: the published image, a mirror in the enterprise registry, or an image that the enterprise builds from the recipe (Governance REQ-DIST-4). |
| Used in | [Repository: Open decisions](./repository-design-spec.md#open-decisions) |
| Source | Repository Design Specification, Build Phase 0, and Governance 24.1 (unnumbered open items in version 3.0) |

#### Q33 Adapter of each workflow

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 2 |
| Owner | Platform owners; workflow owners |
| Question | Which adapter does each workflow of Governance Table 25-3 use: the file-based reference adapter or an enterprise adapter? |
| Framework default | The file-based reference adapters |
| Guidance | Keep a reference adapter where no enterprise system is needed yet. A new enterprise adapter must pass the contract tests (REQ-CTL-7). Revisit for Phase 1. |
| Used in | [Governance 25.4](./governance-tooling-design-spec.md#254-adapter-interfaces) |
| Source | Version 4.0 |

#### P-20 Test time budgets

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 2 |
| Owner | Platform lead |
| Question | Time budget and timeout of each test level. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Test 10](./test-design-spec.md#10-execution-levels) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### Q35 Sources that agent skills may read and send to a model provider

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 2 |
| Owner | Security; data classification owner; council |
| Question | Which source repositories and documents may `onto-from-code` and `onto-from-documents` read? Which content may go to the model provider: the source model only, short code extracts, or whole documents? |
| Guidance | Decide before anyone runs a harvesting skill, interactively or headless. The skills send the source model and short extracts only (REQ-SRC-4). Exclude repositories with regulated content unless the model provider is approved for it. |
| Used in | [Agent skills 5.4](./agent-skills-design-spec.md#54-rules); [Agent skills 7](./agent-skills-design-spec.md#7-headless-runs-in-ci) |
| Source | Version 4.1 |

#### PH-02 Pinned external releases

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 3 |
| Owner | Standards governance team |
| FS pack outcome | Not decided by the pack. The pack names the FIBO and Commons releases that its fixture was tested with. |
| Guidance | Pin the releases of the foundation ontology and of each industry reference ontology. Use only released modules (REQ-EXT-1). With a pack, the `external_releases` of the pack decision file are the default (Governance and Tooling Specification REQ-PACK-1). Confirm or replace them. |
| Used in | [Ontology 8.2](./ontology-design-spec.md#82-three-modes-of-use) |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### PH-03 Verified external IRIs

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 3 |
| Owner | Standards governance team |
| Guidance | Verify each adopted and aligned external IRI against the pinned release (REQ-EXT-4). |
| Used in | [Ontology 7.2](./ontology-design-spec.md#72-core-areas) |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### PH-08 Core and core extension definitions

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 3 |
| Owner | Standards governance team |
| FS pack outcome | Draft definitions of `corefs` (pack Table 4-1) |
| Guidance | Confirm or replace the draft definitions of the neutral core that the template ships, and the definitions of the core extension of the pack. |
| Used in | [Ontology 7.2](./ontology-design-spec.md#72-core-areas) |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### PH-10 Instance IRI policy

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 3 |
| Owner | Standards governance team, with data providers |
| Guidance | Define how payload mappings mint instance IRIs from source keys, so that facts from different tools join (REQ-TLV-5). Sources such as planning, CRM, custody, and workplace systems seldom share a natural key. Decide where the shared enterprise identifier comes from. One pattern is an identity resolution tool that returns the enterprise identifier for a source key; other tools take it as a `tlv:PriorToolOutput` input. |
| Used in | [Ontology 5.2](./ontology-design-spec.md#52-module-types); [Ontology 11.4](./ontology-design-spec.md#114-requirements) |
| Source | Placeholder register, Ontology 20 (version 3.0); guidance extended after the peer review of set 12022026-1302 (Risk 2) |

#### Q28 Industry reference ontologies

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 3 |
| Owner | Standards governance team; domain owners |
| Question | Which industry reference ontologies does the core extension and the canonical ontologies adopt or align to? |
| FS pack outcome | FIBO, Release-maturity ontologies, one pinned FIBO Production release |
| Guidance | Score the candidates with the criteria of Ontology Table 8-3. Without a pack, decide it in Stage 3. Record the outcome "none", with an ODR, when the enterprise adopts no industry ontology. |
| Used in | [Ontology 8.1](./ontology-design-spec.md#81-three-layers-of-external-ontologies) |
| Source | Version 4.0 (replaces the version 3.2 decision to use FIBO for every enterprise) |

#### Q30 Core extension

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 3 |
| Owner | Standards governance team |
| Question | Does the enterprise need a core extension module, and which classes does it hold? |
| FS pack outcome | `corefs` with the classes of pack Table 4-1 |
| Guidance | Add only industry classes that many domains use (REQ-CORE-4). |
| Used in | [Ontology 7.2](./ontology-design-spec.md#72-core-areas) |
| Source | Version 4.0 |

#### PH-04 Partitioning taxonomy source

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 4 |
| Owner | Taxonomy owner of the subject-area taxonomy |
| Guidance | Register the source, its format, and its current version in the taxonomy hub. |
| Used in | [Ontology 14.2](./ontology-design-spec.md#142-taxonomy-roles) |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### PH-17 Intent, capability, journey, and data-concept scheme sources and owners

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 4 |
| Owner | Taxonomy owners, with product and domain owners |
| Guidance | Register each approved scheme, its source, format, version, owner, and intended use. Keep source ownership when the hub ingests the scheme. |
| Used in | [Ontology 20](./ontology-design-spec.md#20-placeholders) |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### Q24 First domain

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 0 |
| Criticality | High |
| Needed by | Phase 0, Stage 5 |
| Owner | Council; domain owners |
| Question | Which domain comes first, and which sources give its first lens taxonomies? |
| Guidance | The gate of Stage 5 needs an outcome (REQ-GATE-1). When the enterprise has not chosen the first domain yet, record the outcome "deferred to Phase 1" with an ODR. Phase 1 planning then decides it. |
| Used in | [Adopter guide Stage 5: Fixture](./adopter-phase-guide.md#stage-5-fixture) |
| Source | Repository Design Specification, Build Phase 0, and Governance 24.1 (unnumbered open items in version 3.0) |

### 4.2 Phase 1

| ID | Title | Criticality | Owner | FS pack outcome |
|---|---|---|---|---|
| [Q9](#q9-domain-register) | Domain register | Medium | Council; domain owners | The candidate domains of pack Table 5-1 |
| [Q31](#q31-adoption-of-the-baseline-rule-types) | Adoption of the baseline rule types | Medium | Domain owners; business rule owners | The baseline of pack Section 6, Provisional |
| [Q-O8](#q-o8-monetary-and-quantity-attributes) | Monetary and quantity attributes | Medium | Standards governance team | Decimal literal with `ent:unit`; `corefs:MonetaryAmount` node only for more than one currency |
| [Q18](#q18-lineage-for-risk-and-regulatory-reporting) | Lineage for risk and regulatory reporting | Medium | Business owners; compliance |  |
| [PH-05](#ph-05-domain-list-and-domain-owners) | Domain list and domain owners | Medium | Enterprise Ontology Council |  |
| [PH-06](#ph-06-canonical-ontologies-per-domain) | Canonical ontologies per domain | Medium | Domain owner, council approves |  |
| [PH-07](#ph-07-sub-domains-per-domain) | Sub-domains per domain | Medium | Primary domain owner |  |
| [PH-09](#ph-09-enterprise-function-library) | Enterprise function library | Medium | Standards governance team |  |
| [PH-11](#ph-11-authorization-scope-names) | Authorization scope names | Medium | Security team |  |
| [PH-12](#ph-12-reference-scheme-content) | Reference scheme content | Medium | Reference data owners |  |
| [PH-13](#ph-13-supported-languages) | Supported languages | Medium | Standards governance team |  |
| [PH-14](#ph-14-mcp-server-registry) | MCP server registry | Medium | AI platform team |  |
| [PH-16](#ph-16-product-domain-views-and-owners) | Product-domain views and owners | Medium | Product or service owners, with domain owners |  |
| [PH-18](#ph-18-approved-data-catalog-enterprise-data-model-metadata-source-and-dcat-exchange-profile) | Approved data catalog, enterprise data model metadata source, and DCAT exchange profile | Medium | Data governance and platform owners |  |
| [PH-19](#ph-19-context-scheme-sources-and-owners-segment-channel-jurisdiction) | Context scheme sources and owners (segment, channel, jurisdiction) | Medium | Client segmentation owner, channel owner, and jurisdiction (legal or compliance) owner, with taxonomy owners |  |
| [P-01](#p-01-enterprise-release-cadence) | Enterprise release cadence | Medium | Council |  |
| [P-02](#p-02-release-cut-off-point) | Release cut-off point | Medium | Council |  |
| [P-04](#p-04-forum-cadences) | Forum cadences | Medium | Council |  |
| [P-05](#p-05-expedited-review-response-time) | Expedited review response time | Medium | Council |  |
| [P-07](#p-07-publication-objection-window) | Publication objection window | Medium | Council |  |
| [P-08](#p-08-minimum-provisional-period) | Minimum Provisional period | Medium | Council |  |
| [P-09](#p-09-minimum-deprecation-period) | Minimum deprecation period | Medium | Council |  |
| [P-10](#p-10-minimum-test-cases-per-rule-type) | Minimum test cases per rule type | Medium | Standards governance team |  |
| [P-12](#p-12-standards-review-cadence) | Standards review cadence | Medium | Council |  |
| [P-13](#p-13-metric-targets) | Metric targets | Medium | Council, after a baseline period |  |
| [P-14](#p-14-phase-durations) | Phase durations | Medium | Program leadership |  |
| [P-15](#p-15-taxonomy-refresh-cadences) | Taxonomy refresh cadences | Medium | Taxonomy owner |  |
| [P-16](#p-16-maximum-expansion-rounds) | Maximum expansion rounds | Medium | AI platform lead, approved by the council |  |
| [P-17](#p-17-triple-store) | Triple store | Medium | Platform lead, approved by the council |  |
| [P-18](#p-18-taxonomy-to-ontology-mapping-predicate) | Taxonomy-to-ontology mapping predicate | Medium | Ontology lead, approved by the council |  |
| [P-19](#p-19-test-coverage-thresholds) | Test coverage thresholds | Medium | Council, after a baseline period |  |
| [P-21](#p-21-context-combination-limit) | Context combination limit | Medium | Platform lead |  |
| [P-22](#p-22-obqc-rule-thresholds) | OBQC rule thresholds | Medium | AI platform lead, approved by the council, after a baseline period |  |
| [P-23](#p-23-intent-selection-threshold) | Intent selection threshold | Medium | AI platform lead, approved by the council, after a baseline period |  |
| [Q34](#q34-headless-agent-runs) | Headless agent runs | Medium | Platform team; security; council |  |


#### Q9 Domain register

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council; domain owners |
| Question | Which domains and candidate canonical ontologies does the domain register hold? |
| FS pack outcome | The candidate domains of pack Table 5-1 |
| Guidance | Derive the domains from the partitioning taxonomy (D-04). The council confirms each row (PH-05, PH-06). |
| Used in | [Ontology 15.2](./ontology-design-spec.md#152-domain-register) |
| Source | Q9 of version 3.0 (financial-services list moved to the pack) |

#### Q31 Adoption of the baseline rule types

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Domain owners; business rule owners |
| Question | Which baseline rule types and hint types of the domain pack does each domain owner confirm? |
| FS pack outcome | The baseline of pack Section 6, Provisional |
| Guidance | Confirm, change, or remove each baseline type. Write real rule instances with authority and effective dates. Do not release samples (D-41). |
| Used in | [FS pack 6. Baseline rule types, hint types, and samples](./domains/financial-services/fs-domain-spec.md#6-baseline-rule-types-hint-types-and-samples) |
| Source | Version 4.0 |

#### Q-O8 Monetary and quantity attributes

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Standards governance team |
| Question | How are monetary and quantity attributes modeled? |
| FS pack outcome | Decimal literal with `ent:unit`; `corefs:MonetaryAmount` node only for more than one currency |
| Guidance | Choose between a literal with a unit annotation and a quantity node. |
| Used in | [Ontology 13.1](./ontology-design-spec.md#131-pattern-library) |
| Source | Q-O8 of version 3.0 |

#### Q18 Lineage for risk and regulatory reporting

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Business owners; compliance |
| Question | Will answers of the runtime platform feed risk or regulatory reporting? |
| Guidance | Answer yes when an answer of the runtime platform goes into risk or regulatory reporting. Then the audit record must let a reviewer trace each fact to its source (Governance REQ-LIN-1). With a domain pack, read the guidance of the pack for the industry principles. |
| Used in | [Governance 20.6](./governance-tooling-design-spec.md#206-lineage-evidence-for-risk-and-regulatory-reporting) |
| Source | Peer review m20 |

#### PH-05 Domain list and domain owners

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Enterprise Ontology Council |
| Guidance | Confirm each row of Table 15-2 and name one accountable owner per domain. |
| Used in | [Ontology 15.2](./ontology-design-spec.md#152-domain-register) |
| Notes | Related decided question: Q9 accepted the proposed domain list of Ontology Table 15-2. The owner names stay open here. |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### PH-06 Canonical ontologies per domain

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Domain owner, council approves |
| Guidance | Confirm the prefixes and the level-2 nodes that each canonical ontology covers. |
| Used in | [Ontology 15.2](./ontology-design-spec.md#152-domain-register) |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### PH-07 Sub-domains per domain

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Primary domain owner |
| Guidance | List the sub-domains, their kind, their parents, and their stewards. Start with the sub-domains that have data providers. |
| Used in | [Ontology 16.1](./ontology-design-spec.md#161-kinds) |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### PH-09 Enterprise function library

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Standards governance team |
| Guidance | List the functions that formulas may use (for example `days_between`, `years_between`, `add_months`). Give each a definition in FEEL and test vectors. |
| Used in | [Ontology 10.5](./ontology-design-spec.md#105-inputs-operands-and-formulas) |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### PH-11 Authorization scope names

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Security team |
| Guidance | Define the scope names that tool descriptors use and that on-behalf-of tokens carry. |
| Used in | [Ontology 11.3](./ontology-design-spec.md#113-properties) |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### PH-12 Reference scheme content

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Reference data owners |
| Guidance | Supply the concepts of each reference scheme (tax treatment, engagement model, registration type, filing status, goal health, holding term, and others). |
| Used in | [Ontology 14.2](./ontology-design-spec.md#142-taxonomy-roles) |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### PH-13 Supported languages

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Standards governance team |
| Guidance | List the languages for labels and retrieval cues. |
| Used in | [Ontology 12.2](./ontology-design-spec.md#122-required-annotations) |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### PH-14 MCP server registry

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | AI platform team |
| Guidance | Define where MCP servers are registered and how a tool descriptor refers to one. |
| Used in | [Ontology 11.3](./ontology-design-spec.md#113-properties) |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### PH-16 Product-domain views and owners

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Product or service owners, with domain owners |
| Guidance | Register each product or service view and its published canonical and sub-domain modules. Do not create a new ontology ownership area. |
| Used in | [Ontology 20](./ontology-design-spec.md#20-placeholders) |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### PH-18 Approved data catalog, enterprise data model metadata source, and DCAT exchange profile

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Data governance and platform owners |
| Guidance | Identify the catalog and the data model metadata interface, the model-element identifiers, and the links to data concepts and provider bindings. |
| Used in | [Ontology 20](./ontology-design-spec.md#20-placeholders) |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### PH-19 Context scheme sources and owners (segment, channel, jurisdiction)

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Client segmentation owner, channel owner, and jurisdiction (legal or compliance) owner, with taxonomy owners |
| Guidance | Register each context scheme, its source, format, version, owner, and the source-system codes that it maps to. Do not invent concepts or definitions. |
| Used in | [Ontology 14.9](./ontology-design-spec.md#149-request-context-schemes) |
| Notes | Related decided question: Q-O12 (own jurisdiction scheme with mappings to ISO 3166). |
| Source | Placeholder register, Ontology 20 (version 3.0) |

#### P-01 Enterprise release cadence

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council |
| Question | Enterprise release cadence. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Governance 9.1](./governance-tooling-design-spec.md#91-streams) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-02 Release cut-off point

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council |
| Question | Release cut-off point in each cycle. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Governance 9.2](./governance-tooling-design-spec.md#92-enterprise-release-train) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-04 Forum cadences

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council |
| Question | Cadence of domain triage, rule and hint review, provider binding review, and the cross-domain working session. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Governance 14.3](./governance-tooling-design-spec.md#143-forums) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-05 Expedited review response time

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council |
| Question | Response time for expedited reviews. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Governance 14.3](./governance-tooling-design-spec.md#143-forums) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-07 Publication objection window

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council |
| Question | Objection window when a canonical term is published. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Governance 5](./governance-tooling-design-spec.md#5-decision-rights) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-08 Minimum Provisional period

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council |
| Question | Minimum Provisional period before Release. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Governance 7.2](./governance-tooling-design-spec.md#72-release-criteria) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-09 Minimum deprecation period

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council |
| Question | Minimum deprecation period before retirement. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Governance 8.3](./governance-tooling-design-spec.md#83-deprecation) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-10 Minimum test cases per rule type

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Standards governance team |
| Question | Minimum number of test cases per business rule type. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Ontology 15.3](./ontology-design-spec.md#153-two-partitions) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-12 Standards review cadence

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council |
| Question | Standards review cadence. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Governance 14.3](./governance-tooling-design-spec.md#143-forums) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-13 Metric targets

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council, after a baseline period |
| Question | Metric targets not enforced by checks. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Governance 23.1](./governance-tooling-design-spec.md#231-metrics) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-14 Phase durations

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Program leadership |
| Question | Phase durations. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Governance 23.2](./governance-tooling-design-spec.md#232-roadmap) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-15 Taxonomy refresh cadences

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Taxonomy owner |
| Question | Refresh cadence of each source taxonomy. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Governance 9.1](./governance-tooling-design-spec.md#91-streams) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-16 Maximum expansion rounds

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | AI platform lead, approved by the council |
| Question | Maximum number of expansion rounds when an agent builds the working ABox. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Ontology 11.6](./ontology-design-spec.md#116-how-an-agent-builds-the-working-abox) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-17 Triple store

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Platform lead, approved by the council |
| Question | Triple store product and version for the integration graph and the release graph. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Governance Appendix F](./governance-tooling-design-spec.md#appendix-f-semantic-model-build-and-load-design) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-18 Taxonomy-to-ontology mapping predicate

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Ontology lead, approved by the council |
| Question | Predicate that links a taxonomy concept to an OWL class or property in a mapping record. |
| Guidance | Choose from the SSSOM recommended predicates when the meaning fits (for example `rdfs:seeAlso`), or define an enterprise annotation property. Never `oboInOwl:hasDbXref`. |
| Used in | [Ontology 14.4](./ontology-design-spec.md#144-crosswalks-and-ontology-mappings) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-19 Test coverage thresholds

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council, after a baseline period |
| Question | Test coverage thresholds for V-33 and the severity of uncovered terms. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Test 14](./test-design-spec.md#14-coverage-and-quality-gates) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-21 Context combination limit

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Platform lead |
| Question | Maximum number of request-context combinations that V-37 enumerates for one tool. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Governance 12.5](./governance-tooling-design-spec.md#125-checks-for-context-schemes-and-output-variants) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-22 OBQC rule thresholds

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | AI platform lead, approved by the council, after a baseline period |
| Question | Catch-rate and false-alarm-rate thresholds that an OBQC rule must meet before it blocks a query, and the size of the recorded question set. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [FS pack 8.1](./domains/financial-services/fs-domain-spec.md#81-runtime-design-pd-v22); [Governance 23.1](./governance-tooling-design-spec.md#231-metrics) |
| Source | Peer review M13 |

#### P-23 Intent selection threshold

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | AI platform lead, approved by the council, after a baseline period |
| Question | Score threshold and margin for the selection of one intent candidate (Ontology Design Specification REQ-TAX-20). |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Ontology 14.7](./ontology-design-spec.md#147-intent-navigation-profiles) |
| Source | Peer review M9 |

#### Q34 Headless agent runs

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 1 |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Platform team; security; council |
| Question | Which runner (Claude Code, the Grok Build terminal app, or GitHub Copilot) and which model do headless runs use? Which triggers of Agent skills Section 7.2 run? What is the time limit of a run? Which bot identity opens the draft pull requests? |
| Framework default | Off (no headless runs) |
| Guidance | Select a runner and a model that the enterprise AI policy approves. Start with `onto-review` on pull requests. Keep the reference runner adapter (off) until this record is decided. Store credentials in the secret store of the CI service, or in the environment of the scheduler that starts the run (REQ-HL-3). Build the runner image from the template recipe (REQ-HL-7). Create a bot identity that is not a code owner and cannot approve or merge (REQ-HL-9). |
| Used in | [Agent skills 7](./agent-skills-design-spec.md#7-headless-runs-in-ci); [Governance 25.4](./governance-tooling-design-spec.md#254-adapter-interfaces) |
| Source | Version 4.1 |

### 4.3 Phase 2 and later

| ID | Title | Criticality | Owner |
|---|---|---|---|
| [P-06](#p-06-finding-response-times) | Finding response times | Low | Council |
| [P-11](#p-11-ai-detector-review) | AI detector review | Low | Platform team, approved by the council |


#### P-06 Finding response times

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 2 or later |
| Criticality | Low |
| Needed by | Phase 2 or later |
| Owner | Council |
| Question | Acknowledge and resolve times for each finding severity. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Governance 14.2](./governance-tooling-design-spec.md#142-routing-and-response-times) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

#### P-11 AI detector review

| Field | Value |
|---|---|
| Type | Enterprise decision |
| Phase | 2 or later |
| Criticality | Low |
| Needed by | Phase 2 or later |
| Owner | Platform team, approved by the council |
| Question | Review cadence and acceptance threshold for AI-assisted detectors. |
| Guidance | The owner decides the value and records it in the decision file of the enterprise, with an ODR. `onto-gov config build` adds it to the governance configuration. The specifications propose no value. |
| Used in | [Governance 13.5](./governance-tooling-design-spec.md#135-use-of-ai-in-detection); [Governance 23.1](./governance-tooling-design-spec.md#231-metrics) |
| Source | Parameter register, Governance 24.2 (version 3.0) |

---

## 5. Moved, merged, and renumbered identifiers

**Merged questions**

| Retired ID | Merged into | Reason |
|---|---|---|
| Q-O1 | [D-10](#d-10-tool-vocabulary-in-the-standards-layer) | The answer confirmed D-10. |
| Q-O2 | [D-11](#d-11-business-rules-and-reasoning-hints) | The answer confirmed D-11. |
| Q-O5 | [Q5](#q5-formula-language) | Both questions decided the formula language. |
| Q-O7 | [D-13](#d-13-working-abox-for-each-question) | The answer confirmed D-13. |
| Q-O10, Q14 | [D-14](#d-14-product-domain-views-and-binding-storage) | The answer confirmed D-14. |
| Q-O16 | D-21, D-23 to D-27 | The question asked to accept these decisions. The owner accepted them in version 4.0. |
| Q20 | [D-22](#d-22-obqc-is-a-secondary-control) | The question asked to accept D-22. The owner accepted it in version 4.0. |
| PH-15 | [D-42](#d-42-payload-mapping-language) | The template needs one mapping language. It is now a framework default. |

**Renumbered decisions (version 3.1)**

| Version 3.0 (governance) | Now |
|---|---|
| D-14 | D-18 |
| D-15 | D-19 |
| D-16 | D-20 |

**Content moved to the financial-services pack (version 4.0)**

| Version 3.2 | Version 4.0 |
|---|---|
| REQ-FIBO-1 to REQ-FIBO-5 | Kept in the pack. The framework has REQ-EXT-1 to REQ-EXT-6. |
| REQ-CORE-3 (household) | REQ-FSCORE-1 of the pack |
| Ontology Sections 8 (FIBO and Commons), 15.2 (candidate domains), 18 (worked example) | Pack Sections 3, 5, and 9 |
| Governance Section 25 (runtime design and MVP backlog changes) | Pack Section 8 |
| Build Phase 0 (version 3.2) | Bootstrap build plan (tool stages), adopter phase guide (generic Phase 0), financial-services Phase 0 build |

---

## 6. Change history

| Version | Change |
|---|---|
| 3.1 (set 12022026-1302) | First register, from the decision tables of the specifications. |
| 3.1 (in-place change) | All decisions, questions, parameters, and placeholders moved into this register. |
| 3.2 | D-28 to D-31 and Q26 added. |
| 4.0 | Domain-neutral framework. The register now has framework decisions with outcomes and a catalog of enterprise decisions by phase and stage. The owner accepted all records that needed review (D-19, D-21 to D-31, D-T3 to D-T5, Q16, Q19, Q-O14, Q-O15). New framework decisions D-32 to D-41 from the owner answers of 2026-12-03. New framework defaults D-42 to D-44 (need review). New enterprise records Q27 to Q31 and Q33. New framework question Q32. Q9, Q-O8, and the parameters and placeholders are enterprise records. |
| 4.0 (framework decision review, 2026-12-03) | Q25 decided: REQ-GM-2 changed to one authoritative source for each governance field. D-43 decided: toolkit components named (`owlrl`, FEEL-Scala, DMN-Scala); Q-T2 changed to point to D-43. D-42 decided: RML modules pinned, YARRRML authoring with RML Turtle in releases, call envelope (REQ-TLV-13), and function list (REQ-TLV-14). D-44 decided: four versions, file ownership classes, `template.lock`, and `onto-gov upgrade` (REQ-UPG-1 to REQ-UPG-7). Q32 decided: Apache License 2.0, copyright Mevan Samaratunga, Developer Certificate of Origin (REQ-LIC-1 to REQ-LIC-5). Q26 decided: claims of canonical scope, merge rules (REQ-LOS-7), as-of date from the request (REQ-TLV-15), and finding C-XSC. No framework record is open. |
| 4.1 | Agent skills and agents (new Agent skills and agents design specification). D-45 decided (owner answers of 2026-12-03). New framework defaults D-46 to D-48 (need review). New enterprise records Q34 and Q35. Template release becomes Stage A11; Stage A10 builds the skills and agents. |
| 4.1 (framework decision review) | D-46 decided: neutral sources of skills and agents, generated for each selected coding agent with exactly one copy each; `AGENTS.md` only. New enterprise record Q36. | D-47 decided: headless runs, with an enterprise-built runner image, reuse of completed runs, and draft pull requests through a bot identity. | D-48 decided: extractor components, coverage report, and extractor plug-in interface. No framework record is open. |
| 4.1 (publication) | D-49 decided: publication of the template repository and the toolkit image (REQ-DIST-1 to REQ-DIST-4); the framework owner sets the repository and registry names at the first release. Q22 guidance covers the toolkit image source. No framework record is open. |
| 4.2 | Peer review corrections. D-50 decided: one IRI space for the framework vocabularies. D-51 decided: provenance of payload mapping output on the call graph. Stage gate meaning fixed (REQ-GATE-1, REQ-GATE-4); stage of each Phase 0 record has one source (REQ-CAT-1, REQ-CAT-2). Q28 guidance and PH-02 guidance changed. Q36 criticality raised from Medium to High. See `v4.2-change-log.md` of set 12032026-2207. |
| 4.2 (review of the corrections) | Root README gates aligned with REQ-GATE-1 and REQ-GATE-4. P-20 undecided no longer stops a step (REQ-CFG-5). Template files with enterprise IRIs are rendered with the enterprise base (REQ-UPG-8, REQ-UPG-9; `init --base`, `rebase`). `owners check` runs without enterprise systems; `owners build` generates the code owner file (REQ-OWN-1, REQ-OWN-2). V-29 query uses `{base}` and `{framework-base}`. Q24 guidance added. Identifier fixes. |
| 4.2 (bootstrap walkthrough) | Repository creation and `init` are Stage 0, step 1 in every plan. CI states before and after `init` (REQ-DIST-5, `onto-gov selftest`). The published toolkit image is used until Q22 is decided (REQ-DIST-4). Q21 guidance for source control other than GitHub. The interim council accepts the Stage 0 ODRs. Stage A2 builds the JVM runner first. Folders for adapters and workflows. |
| 4.2 (template build walkthrough) | Stage A4 runs before Stage A2; Stage A9 needs Stage A8. Acceptance that needs the fixture moved from Stages A1 and A2 to Stage A5. The approval gate lists D-50, D-51, and the owner inputs by stage; `{framework-base}` is set before Stage A4. |
| 4.2 (build runbooks) | Track A stages can run with a coding agent (bootstrap build plan Section 4.1, REQ-RUN-1 to REQ-RUN-3): `AGENTS.md` of the distribution repository, stage runbooks, build state file, and framework inputs file in `docs/build/`, and the skills `framework-build-stage` and `framework-review-stage`. Stage A10, step 1, cites REQ-PKG-6. No decision changed. |
| 4.2 (Grok Build) | Cursor was renamed the Grok Build desktop app on 2026-11-30, and the Grok Build terminal app took over its agent harness. D-46 amended: the targets `grok-build-desktop` and `grok-build-terminal` replace `cursor`; the render table of Agent skills Section 3.2 is recomputed. D-47: the Grok Build runner is `grok -p`. Q34 and Q36 name Grok Build. |
| 4.2 (build settings) | The Track A build uses no fixed branch name (bootstrap build plan REQ-RUN-4). A setup runbook (`docs/build/setup.md`) records the release branch, the integration branch, the stage branch pattern, the review mode, the coding agent, the models, and the local tools in `docs/build/build-settings.yaml` before Stage A0. Stage branches start from and merge into the integration branch; the owner merges the integration branch into the release branch before the Stage A11 publication. No decision changed. |
| 4.2 (build fixes from A0 and A1) | Guidance added to Q17, Q18, and Q23. Governance REQ-CAT-2: a record without Guidance or with an unknown criticality fails the catalog generator. REQ-CAT-3 and new Appendix H.1.1: the value type of each record that a tool reads; Stage A0 copies the file. Appendix E: P-04 and P-19 show their fields. REQ-LIC-2: the framework owner sets the license allowlist at Stage A1, with no exemptions. Bootstrap build plan REQ-RUN-5 (the stage that adds each toolkit component) and REQ-RUN-6 (acceptance per condition, CI commands before hand-over, review before merge). No decision changed. |
| 4.2 (no CI service required) | D-37 amended: no check, gate, acceptance condition, or release step depends on a CI service (Governance REQ-CI-1 to REQ-CI-5). The template pipelines are `scripts/ci-run <pipeline>` with run reports and Git hooks; the wrappers for GitHub Actions and Jenkins move to `ci/` and are optional (`onto-gov ci install`). The distribution build uses `tools/check` and Git hooks. Q21 default: no CI service. D-47 and Q34 updated for the optional wrappers. |
