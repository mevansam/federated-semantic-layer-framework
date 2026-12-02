# Decision Register

## All design decisions, questions, parameters, and placeholders of the semantic layer governance specifications

| Item | Value |
|---|---|
| Document | Decision register |
| Version | 3.2 |
| Status | In force from Build Phase 0 Stage 0 |
| Scope | Every design decision, question, parameter, and placeholder of the specification set: decided, needing review, or open |
| Writing standard | ASD-STE100 Simplified Technical English |

---

## Table of contents

- [1. How to use this register](#1-how-to-use-this-register)
- [2. Status summary](#2-status-summary)
- [3. Pending decisions](#3-pending-decisions)
- [4. Design decisions](#4-design-decisions)
  - [D-01](#d-01-canonical-and-sub-domain-ontologies) · [D-02](#d-02-sub-domain-extension-and-depth) · [D-03](#d-03-rule-instances-are-the-source-of-truth) · [D-04](#d-04-one-partitioning-taxonomy) · [D-05](#d-05-ownership-of-the-standards-layer) · [D-06](#d-06-standards-team-and-council-are-separate) · [D-07](#d-07-five-business-rule-kinds) · [D-08](#d-08-order-of-deliverables) · [D-09](#d-09-sub-domains-are-the-line-of-sight-to-data-providers) · [D-10](#d-10-tool-vocabulary-in-the-standards-layer) · [D-11](#d-11-business-rules-and-reasoning-hints) · [D-12](#d-12-operand-scopes-for-formula-inputs) · [D-13](#d-13-working-abox-for-each-question) · [D-14](#d-14-product-domain-views-and-binding-storage) · [D-15](#d-15-request-context-taxonomy-family) · [D-16](#d-16-output-variants-of-a-tool) · [D-17](#d-17-entitlement-boundary) · [D-18](#d-18-tool-descriptors-and-hints-are-governed-items) · [D-19](#d-19-one-governance-configuration-that-fails-closed) · [D-20](#d-20-output-variants-and-context-schemes-are-governed-items) · [D-21](#d-21-tool-definition-digest) · [D-22](#d-22-obqc-is-a-secondary-control) · [D-23](#d-23-reserved-test-namespace-for-fixtures) · [D-24](#d-24-context-schemes-have-the-reference-role) · [D-25](#d-25-binding-iri-space) · [D-26](#d-26-variant-selection-before-the-call-plan) · [D-27](#d-27-concept-valued-jurisdiction-on-rules) · [D-28](#d-28-aggregation-in-formula-inputs) · [D-29](#d-29-rule-output-dependency-order) · [D-30](#d-30-owl-2-profile-split-of-modules) · [D-31](#d-31-datatypes-outside-the-owl-2-datatype-map)
- [5. Test design decisions](#5-test-design-decisions)
  - [D-T1](#d-t1-owners-write-competency-questions) · [D-T2](#d-t2-sub-domains-re-run-inherited-parent-tests) · [D-T3](#d-t3-reasoning-profile-for-pull-requests) · [D-T4](#d-t4-one-enterprise-test-runner) · [D-T5](#d-t5-coverage-thresholds-are-parameters)
- [6. Questions](#6-questions)
  - [Q1](#q1-relaxation-of-canonical-rules) · [Q2](#q2-approval-of-rule-instance-changes) · [Q3](#q3-rule-changes-that-need-compliance-approval) · [Q4](#q4-lens-taxonomies-of-version-1) · [Q5](#q5-formula-language) · [Q6](#q6-authoring-tools-for-rule-owners) · [Q7](#q7-security-policy-code-as-linked-policy-rules) · [Q8](#q8-release-cadence-and-lanes) · [Q9](#q9-domain-list-and-canonical-ontologies) · [Q10](#q10-repository-model) · [Q11](#q11-registry-product) · [Q12](#q12-repositories-for-sub-domains) · [Q13](#q13-sources-that-serve-a-whole-canonical-scope) · [Q15](#q15-owner-of-tool-registry-links) · [Q16](#q16-source-of-truth-for-metric-definitions) · [Q17](#q17-owner-of-the-use-case-register) · [Q18](#q18-lineage-for-risk-and-regulatory-reporting) · [Q19](#q19-reasoner-for-the-fast-profile) · [Q-O3](#q-o3-new-rtv-relationship-types) · [Q-O4](#q-o4-core-iris-or-fibo-iris-in-domains) · [Q-O6](#q-o6-instance-iri-policy-model) · [Q-O8](#q-o8-monetary-attributes) · [Q-O9](#q-o9-place-of-answer-templates) · [Q-O11](#q-o11-response-when-the-context-is-unknown) · [Q-O12](#q-o12-jurisdiction-scheme-and-iso-3166) · [Q-O13](#q-o13-approval-of-output-variants) · [Q-O14](#q-o14-product-domain-view-format) · [Q-O15](#q-o15-digest-input-of-a-tool-definition) · [Q-T1](#q-t1-format-of-table-results) · [Q-T2](#q-t2-reasoner-products) · [Q-T3](#q-t3-masked-real-values-in-recorded-responses) · [Q-T4](#q-t4-when-the-mutation-check-runs) · [Q-T5](#q-t5-generator-unit-tests) · [Q21](#q21-source-control-identity-and-ci-services) · [Q22](#q22-build-and-release-locations) · [Q23](#q23-access-control-groups-for-code-owners) · [Q24](#q24-first-domain) · [Q25](#q25-governance-metadata-model-requirements) · [Q26](#q26-merge-of-facts-across-sub-domains)
- [7. Parameters](#7-parameters)
  - [P-01](#p-01-enterprise-release-cadence) · [P-02](#p-02-release-cut-off-point) · [P-03](#p-03-council-meeting-cadence) · [P-04](#p-04-forum-cadences) · [P-05](#p-05-expedited-review-response-time) · [P-06](#p-06-finding-response-times) · [P-07](#p-07-publication-objection-window) · [P-08](#p-08-minimum-provisional-period) · [P-09](#p-09-minimum-deprecation-period) · [P-10](#p-10-minimum-test-cases-per-rule-type) · [P-11](#p-11-ai-detector-review) · [P-12](#p-12-standards-review-cadence) · [P-13](#p-13-metric-targets) · [P-14](#p-14-phase-durations) · [P-15](#p-15-taxonomy-refresh-cadences) · [P-16](#p-16-maximum-expansion-rounds) · [P-17](#p-17-triple-store) · [P-18](#p-18-taxonomy-to-ontology-mapping-predicate) · [P-19](#p-19-test-coverage-thresholds) · [P-20](#p-20-test-time-budgets) · [P-21](#p-21-context-combination-limit) · [P-22](#p-22-obqc-rule-thresholds) · [P-23](#p-23-intent-selection-threshold)
- [8. Placeholders](#8-placeholders)
  - [PH-01](#ph-01-enterprise-base-iri) · [PH-02](#ph-02-pinned-fibo-production-release-and-omg-commons-version) · [PH-03](#ph-03-verified-fibo-and-commons-iris) · [PH-04](#ph-04-partitioning-taxonomy-source) · [PH-05](#ph-05-domain-list-and-domain-owners) · [PH-06](#ph-06-canonical-ontologies-per-domain) · [PH-07](#ph-07-sub-domains-per-domain) · [PH-08](#ph-08-core-class-definitions) · [PH-09](#ph-09-enterprise-function-library) · [PH-10](#ph-10-instance-iri-policy) · [PH-11](#ph-11-authorization-scope-names) · [PH-12](#ph-12-reference-scheme-content) · [PH-13](#ph-13-supported-languages) · [PH-14](#ph-14-mcp-server-registry) · [PH-15](#ph-15-payload-mapping-language) · [PH-16](#ph-16-product-domain-views-and-owners) · [PH-17](#ph-17-intent-capability-journey-and-data-concept-scheme-sources-and-owners) · [PH-18](#ph-18-approved-data-catalog-enterprise-data-model-metadata-source-and-dcat-exchange-profile) · [PH-19](#ph-19-context-scheme-sources-and-owners-segment-channel-jurisdiction)
- [9. Merged, renumbered, and removed identifiers](#9-merged-renumbered-and-removed-identifiers)
- [10. Change history](#10-change-history)

---

## 1. How to use this register

This register is the only list of design decisions, questions, parameters, and placeholders of the specification set. The specifications do not keep a copy. A specification cites a record by its identifier, for example D-21, Q10, P-20, or PH-01, and points to this register.

**Rules**

1. Add a new record here only. Use the next free number of its type. Do not reuse a number, also not after a record is withdrawn or merged.
2. When a record becomes Decided:
   1. write the final decision in the record;
   2. write the decision into the specification section that it affects;
   3. add a link to that section in the field "Specified in";
   4. file the Ontology Decision Record (ODR) and write its number in the field "ODR".
3. A Decided record SHALL have at least one link in "Specified in". A record without that link is not Decided.
4. To change a Decided record, set its status to Needs review, write the proposed change, and keep the current decision in the record until the owner decides.
5. Do not invent values, dates, or service levels. A record without an owner decision stays Open or Needs review.

**Status values**

| Status | Meaning | Next step |
|---|---|---|
| Open | The owner must decide. The specifications propose no answer. | The owner decides, or asks for a proposal. |
| Needs review | The specifications contain a proposed decision, or a proposed change to a decision. The owner has not accepted it. | The owner accepts, changes, or rejects the proposal. |
| Decided | The owner decided. The decision is written into a specification section. | File the ODR, if not yet filed. |
| Merged | The identifier is retired. Another record holds its content (Section 9). | Cite the other record. |

```mermaid
stateDiagram-v2
  [*] --> Open
  [*] --> NeedsReview: proposal written
  Open --> NeedsReview: proposal written
  NeedsReview --> Decided: owner accepts
  NeedsReview --> Open: owner rejects the proposal
  Decided --> NeedsReview: change proposed
  Decided --> [*]
```

**Criticality.** Criticality applies to records that are Open or Needs review. It comes from the first stage or phase that cannot complete without the record:

| Criticality | The record is needed by |
|---|---|
| Critical | Build Phase 0 Stage 0, or the start of Stage 1 |
| High | Build Phase 0 Stages 1 to 5 |
| Medium | Roadmap Phase 1 |
| Low | Roadmap Phase 2 or later |

The phases are those of Governance Tooling Design Specification Section 23.2. This register does not set dates or durations. Program leadership sets durations (P-14).

**Fields of a record**

| Field | Content |
|---|---|
| Type | Design decision, test design decision, question, parameter, or placeholder |
| Status | Open, Needs review, Decided, or Merged |
| Criticality | Critical, High, Medium, or Low. Only for Open and Needs review. |
| Needed by | The first stage or phase that needs the record |
| Owner | Who decides |
| Question | What must be decided |
| Decision | The final decision (Decided only) |
| Current decision | The decision in force while a change is in review |
| Proposed decision | The proposal that the owner must review |
| Guidance | How to decide, when the specifications give instructions |
| Rationale | Why the decision matters, or why it was made |
| If rejected | What changes in the specifications when the owner rejects the proposal |
| Specified in | The specification sections that state the decision (Decided only) |
| Written in | The sections that contain the proposal (Needs review) |
| Used in | The sections that use the value (Open) |
| Also decided by | Merged identifiers whose content this record holds |
| Notes | Other facts, for example a merge of two texts |
| Source | Where the record comes from |
| ODR | The Ontology Decision Record, or its state |

---

## 2. Status summary

| Type | Decided | Needs review | Open | Total |
|---|---|---|---|---|
| Design decisions | 19 | 12 | 0 | 31 |
| Test design decisions | 2 | 3 | 0 | 5 |
| Questions | 27 | 5 | 7 | 39 |
| Parameters | 0 | 0 | 23 | 23 |
| Placeholders | 0 | 0 | 19 | 19 |
| **All** | **48** | **20** | **49** | **117** |

| Criticality of pending records | Count |
|---|---|
| Critical | 10 |
| High | 17 |
| Medium | 40 |
| Low | 2 |

---

## 3. Pending decisions

This table lists every record that is Open or Needs review. It is sorted by criticality, then by type and identifier. Build Phase 0 Stage 0 resolves the Critical records.

| ID | Title | Status | Criticality | Needed by | Owner |
|---|---|---|---|---|---|
| [D-21](#d-21-tool-definition-digest) | Tool definition digest | Needs review | Critical | Phase 0 Stage 0 (Stages 2, 3, and 5 use it) | Standards governance team; AI platform lead |
| [D-23](#d-23-reserved-test-namespace-for-fixtures) | Reserved test namespace for fixtures | Needs review | Critical | Phase 0 Stage 0 (Stage 1 reserves the namespace) | Standards governance team |
| [D-25](#d-25-binding-iri-space) | Binding IRI space | Needs review | Critical | Phase 0 Stage 0 (Stage 1 registers prefixes; Stage 5 uses the IRIs) | Standards governance team |
| [D-27](#d-27-concept-valued-jurisdiction-on-rules) | Concept-valued jurisdiction on rules | Needs review | Critical | Phase 0 Stage 0 (Stage 3 builds CRV 1.2) | Standards governance team; compliance |
| [Q21](#q21-source-control-identity-and-ci-services) | Source-control, identity, and CI services | Open | Critical | Phase 0 Stage 0 (Stage 1 creates the repository) | Platform owners |
| [Q24](#q24-first-domain) | First domain | Open | Critical | Phase 0 Stage 0 | Council; domain owners |
| [PH-01](#ph-01-enterprise-base-iri) | Enterprise base IRI | Open | Critical | Phase 0 Stage 0 | Standards governance team |
| [PH-04](#ph-04-partitioning-taxonomy-source) | Partitioning taxonomy source | Open | Critical | Phase 0 Stage 0 | Taxonomy owner of the subject-area taxonomy |
| [PH-10](#ph-10-instance-iri-policy) | Instance IRI policy | Open | Critical | Phase 0 Stage 0 (V-40 on the fixture) | Standards governance team, with data providers |
| [PH-15](#ph-15-payload-mapping-language) | Payload mapping language | Open | Critical | Phase 0 Stage 0 (V-40 on the fixture) | Standards governance team, with data providers |
| [D-19](#d-19-one-governance-configuration-that-fails-closed) | One governance configuration that fails closed | Needs review | High | Phase 0 Stage 1 (WP-G1 creates the configuration) | Standards governance team; platform team |
| [D-28](#d-28-aggregation-in-formula-inputs) | Aggregation in formula inputs | Needs review | High | Phase 0 Stage 3 (CRV 1.2 includes `crv:aggregation`) | Standards governance team; business rule owners |
| [D-30](#d-30-owl-2-profile-split-of-modules) | OWL 2 profile split of modules | Needs review | High | Phase 0 Stage 2 (closure builder and V-41); Stage 3 builds RTV 1.2 | Standards governance team; platform team |
| [D-31](#d-31-datatypes-outside-the-owl-2-datatype-map) | Datatypes outside the OWL 2 datatype map | Needs review | High | Phase 0 Stage 2 (closure builder and V-42); Stage 3 builds CRV 1.2, which uses `xsd:date` | Standards governance team; platform team |
| [D-T3](#d-t3-reasoning-profile-for-pull-requests) | Reasoning profile for pull requests | Needs review | High | Phase 0 Stage 2 (V-13 and the test runner) | Platform team; standards governance team |
| [D-T4](#d-t4-one-enterprise-test-runner) | One enterprise test runner | Needs review | High | Phase 0 Stage 2 (WP-G14) | Platform team |
| [Q19](#q19-reasoner-for-the-fast-profile) | Reasoner for the fast profile | Needs review | High | Phase 0 Stage 2 (WP-G2 selects the tools) | Platform team |
| [Q22](#q22-build-and-release-locations) | Build and release locations | Open | High | Phase 0 Stage 2 (build outputs); Phase 1 (releases) | Platform owners |
| [Q23](#q23-access-control-groups-for-code-owners) | Access-control groups for code owners | Open | High | Phase 0 Stage 1 | Platform owners; domain owners |
| [Q25](#q25-governance-metadata-model-requirements) | Governance metadata model requirements | Open | High | Phase 0 Stage 1 (WP-G1 registry) | Standards governance team |
| [Q-O15](#q-o15-digest-input-of-a-tool-definition) | Digest input of a tool definition | Needs review | High | Phase 0 Stage 2 (V-26) | AI platform team |
| [P-03](#p-03-council-meeting-cadence) | Council meeting cadence | Open | High | Phase 0 (council charter) | Council charter |
| [P-20](#p-20-test-time-budgets) | Test time budgets | Open | High | Phase 0 Stage 2 | Platform lead |
| [PH-02](#ph-02-pinned-fibo-production-release-and-omg-commons-version) | Pinned FIBO Production release and OMG Commons version | Open | High | Phase 0 Stage 3 (WP-O3) | Standards governance team |
| [PH-03](#ph-03-verified-fibo-and-commons-iris) | Verified FIBO and Commons IRIs | Open | High | Phase 0 Stage 3 (WP-O3) | Standards governance team |
| [PH-08](#ph-08-core-class-definitions) | Core class definitions | Open | High | Phase 0 Stage 3 (else the core classes stay Provisional) | Standards governance team |
| [PH-17](#ph-17-intent-capability-journey-and-data-concept-scheme-sources-and-owners) | Intent, capability, journey, and data-concept scheme sources and owners | Open | High | Phase 0 Stage 4 | Taxonomy owners, with product and domain owners |
| [D-22](#d-22-obqc-is-a-secondary-control) | OBQC is a secondary control | Needs review | Medium | Phase 1 (runtime design update) | AI platform lead; council |
| [D-24](#d-24-context-schemes-have-the-reference-role) | Context schemes have the REFERENCE role | Needs review | Medium | Phase 1 (context schemes) | Taxonomy owners |
| [D-26](#d-26-variant-selection-before-the-call-plan) | Variant selection before the call plan | Needs review | Medium | Phase 1 (runtime design update; output variants) | AI platform lead |
| [D-29](#d-29-rule-output-dependency-order) | Rule output dependency order | Needs review | Medium | Phase 1 (rule executors, V-29) | Standards governance team; AI platform lead |
| [D-T5](#d-t5-coverage-thresholds-are-parameters) | Coverage thresholds are parameters | Needs review | Medium | Phase 1 (V-33 coverage gate) | Council |
| [Q16](#q16-source-of-truth-for-metric-definitions) | Source of truth for metric definitions | Needs review | Medium | Phase 1 (first derivation rules used as metrics) | Data governance; council |
| [Q17](#q17-owner-of-the-use-case-register) | Owner of the use-case register | Needs review | Medium | Phase 1 (first canonical module, REQ-UC-2) | Council |
| [Q18](#q18-lineage-for-risk-and-regulatory-reporting) | Lineage for risk and regulatory reporting | Open | Medium | Phase 1 (runtime audit record) | Business owners; compliance |
| [Q26](#q26-merge-of-facts-across-sub-domains) | Merge of facts across sub-domains | Open | Medium | Phase 1 (first question at canonical scope over more than one sub-domain) | Domain owners; AI platform lead |
| [Q-O14](#q-o14-product-domain-view-format) | Product-domain view format | Needs review | Medium | Phase 1 (first product-domain view) | Product owners; standards governance team |
| [P-01](#p-01-enterprise-release-cadence) | Enterprise release cadence | Open | Medium | Phase 1 (first enterprise release) | Council |
| [P-02](#p-02-release-cut-off-point) | Release cut-off point | Open | Medium | Phase 1 | Council |
| [P-04](#p-04-forum-cadences) | Forum cadences | Open | Medium | Phase 1 | Council |
| [P-05](#p-05-expedited-review-response-time) | Expedited review response time | Open | Medium | Phase 1 | Council |
| [P-07](#p-07-publication-objection-window) | Publication objection window | Open | Medium | Phase 1 | Council |
| [P-08](#p-08-minimum-provisional-period) | Minimum Provisional period | Open | Medium | Phase 1 | Council |
| [P-09](#p-09-minimum-deprecation-period) | Minimum deprecation period | Open | Medium | Phase 1 | Council |
| [P-10](#p-10-minimum-test-cases-per-rule-type) | Minimum test cases per rule type | Open | Medium | Phase 1 (first rule types) | Standards governance team |
| [P-12](#p-12-standards-review-cadence) | Standards review cadence | Open | Medium | Phase 1 | Council |
| [P-13](#p-13-metric-targets) | Metric targets | Open | Medium | Phase 1, after a baseline | Council, after a baseline period |
| [P-14](#p-14-phase-durations) | Phase durations | Open | Medium | Before each phase plan | Program leadership |
| [P-15](#p-15-taxonomy-refresh-cadences) | Taxonomy refresh cadences | Open | Medium | Phase 1 (scheduled refresh) | Taxonomy owner |
| [P-16](#p-16-maximum-expansion-rounds) | Maximum expansion rounds | Open | Medium | Phase 1 (runtime) | AI platform lead, approved by the council |
| [P-17](#p-17-triple-store) | Triple store | Open | Medium | Phase 1 (WP-G13) | Platform lead, approved by the council |
| [P-18](#p-18-taxonomy-to-ontology-mapping-predicate) | Taxonomy-to-ontology mapping predicate | Open | Medium | Phase 1 (data-concept mappings) | Ontology lead, approved by the council |
| [P-19](#p-19-test-coverage-thresholds) | Test coverage thresholds | Open | Medium | Phase 1 (V-33) | Council, after a baseline period |
| [P-21](#p-21-context-combination-limit) | Context combination limit | Open | Medium | Phase 1 (output variants) | Platform lead |
| [P-22](#p-22-obqc-rule-thresholds) | OBQC rule thresholds | Open | Medium | Phase 1 (runtime) | AI platform lead, approved by the council, after a baseline period |
| [P-23](#p-23-intent-selection-threshold) | Intent selection threshold | Open | Medium | Phase 1 (runtime) | AI platform lead, approved by the council, after a baseline period |
| [PH-05](#ph-05-domain-list-and-domain-owners) | Domain list and domain owners | Open | Medium | Phase 1 | Enterprise Ontology Council |
| [PH-06](#ph-06-canonical-ontologies-per-domain) | Canonical ontologies per domain | Open | Medium | Phase 1 | Domain owner, council approves |
| [PH-07](#ph-07-sub-domains-per-domain) | Sub-domains per domain | Open | Medium | Phase 1 | Primary domain owner |
| [PH-09](#ph-09-enterprise-function-library) | Enterprise function library | Open | Medium | Phase 1 (WP-G5) | Standards governance team |
| [PH-11](#ph-11-authorization-scope-names) | Authorization scope names | Open | Medium | Phase 1 (first real tool) | Security team |
| [PH-12](#ph-12-reference-scheme-content) | Reference scheme content | Open | Medium | Phase 1 | Reference data owners |
| [PH-13](#ph-13-supported-languages) | Supported languages | Open | Medium | Phase 1 | Standards governance team |
| [PH-14](#ph-14-mcp-server-registry) | MCP server registry | Open | Medium | Phase 1 (first real tool) | AI platform team |
| [PH-16](#ph-16-product-domain-views-and-owners) | Product-domain views and owners | Open | Medium | Phase 1 | Product or service owners, with domain owners |
| [PH-18](#ph-18-approved-data-catalog-enterprise-data-model-metadata-source-and-dcat-exchange-profile) | Approved data catalog, enterprise data model metadata source, and DCAT exchange profile | Open | Medium | Phase 1 | Data governance and platform owners |
| [PH-19](#ph-19-context-scheme-sources-and-owners-segment-channel-jurisdiction) | Context scheme sources and owners (segment, channel, jurisdiction) | Open | Medium | Phase 1 (context schemes) | Client segmentation owner, channel owner, and jurisdiction (legal or compliance) owner, with taxonomy owners |
| [P-06](#p-06-finding-response-times) | Finding response times | Open | Low | Phase 2 (detector) | Council |
| [P-11](#p-11-ai-detector-review) | AI detector review | Open | Low | Phase 3 (AI-assisted detection) | Platform team, approved by the council |

---

## 4. Design decisions

Decisions about the structure and behavior of the ontology, its governance, and its tools.

### D-01 Canonical and sub-domain ontologies

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | A canonical domain ontology represents a subject area. Sub-domain ontologies represent specializations. |
| Specified in | [Ontology 15](./ontology-design-spec.md#15-canonical-domain-ontology-template); [Ontology 16](./ontology-design-spec.md#16-sub-domain-ontology-template) |
| Source | Original design (confirmed in version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-02 Sub-domain extension and depth

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | A sub-domain MAY extend one or more canonical ontologies. Maximum depth is 2. |
| Specified in | [Ontology 16.3](./ontology-design-spec.md#163-parents-and-depth) |
| Source | Original design (confirmed in version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-03 Rule instances are the source of truth

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | Rule instances are RDF individuals of Rule Schema types and are the source of truth. Executables are generated from them or linked to them. |
| Specified in | [Ontology 10](./ontology-design-spec.md#10-common-rule-vocabulary-crv); [Ontology 17](./ontology-design-spec.md#17-rule-catalog-template) |
| Source | Original design (confirmed in version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-04 One partitioning taxonomy

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | The enterprise subject-area taxonomy is the partitioning taxonomy. All other taxonomies are lenses. |
| Specified in | [Ontology 14.2](./ontology-design-spec.md#142-taxonomy-roles) |
| Source | Original design (confirmed in version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-05 Ownership of the standards layer

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | The standards governance team owns the standards layer and the check catalog. |
| Specified in | [Ontology 6](./ontology-design-spec.md#6-dependency-rules); [Governance 4](./governance-tooling-design-spec.md#4-roles) |
| Notes | The governance specification adds the check catalog to this ownership. The ontology specification stated the standards layer only. This record keeps the complete text. |
| Source | Original design (confirmed in version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-06 Standards team and council are separate

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | The standards governance team and the Enterprise Ontology Council are separate. |
| Specified in | [Governance 4](./governance-tooling-design-spec.md#4-roles); [Governance 5](./governance-tooling-design-spec.md#5-decision-rights) |
| Source | Original design (confirmed in version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-07 Five business rule kinds

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | CRV version 1 has five business rule kinds: constraint, derivation, decision, state transition, and policy. |
| Specified in | [Ontology 10](./ontology-design-spec.md#10-common-rule-vocabulary-crv) |
| Source | Original design (confirmed in version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-08 Order of deliverables

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | The deliverables are the governance design, then the updates to the runtime design and the backlog. |
| Specified in | [Governance 25](./governance-tooling-design-spec.md#25-changes-required-in-companion-documents) |
| Source | Original design (confirmed in version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-09 Sub-domains are the line of sight to data providers

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | Sub-domain ontologies are the line of sight to data providers. Tools, APIs, mappings, and system-of-record claims bind to sub-domain terms. |
| Specified in | [Ontology 16.6](./ontology-design-spec.md#166-provider-binding-module-the-line-of-sight-to-data-providers); [Governance 6](./governance-tooling-design-spec.md#6-governance-scope) |
| Notes | The governance specification stated the first sentence only. This record keeps the complete text. |
| Source | Original design (confirmed in version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-10 Tool Vocabulary in the standards layer

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | The standards layer includes a **Tool Vocabulary (TLV)**. Every data source tool (MCP tool or API operation) is a tool descriptor that states the classes and properties it returns and the inputs it needs. |
| Specified in | [Ontology 11](./ontology-design-spec.md#11-tool-vocabulary-tlv) |
| Also decided by | Q-O1 |
| Notes | Also decided by Q-O1: the standards governance team owns the TLV. Data providers own the tool descriptors. |
| Source | Question Q-O1 (owner answer, version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-11 Business rules and reasoning hints

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | The CRV has two branches under `crv:KnowledgeRule`: **business rules** (the five kinds of D-07) and **reasoning hints** (answer guideline, context gap, expansion hint, fact summary, context seed, inference hint). |
| Specified in | [Ontology 10](./ontology-design-spec.md#10-common-rule-vocabulary-crv); [Governance 5](./governance-tooling-design-spec.md#5-decision-rights) |
| Also decided by | Q-O2 |
| Notes | Also decided by Q-O2: domain stewards own hints. The domain owner and the AI platform lead approve `crv:appliesAlways` hints. |
| Source | Question Q-O2 (owner answer, version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-12 Operand scopes for formula inputs

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | Derivation rules bind formula inputs with **operand scopes** (subject, linked, neighborhood, question slot, parameter). Formulas run only when every required input is a retrieved literal. |
| Specified in | [Ontology 10.5](./ontology-design-spec.md#105-inputs-operands-and-formulas) |
| Source | Question Q-O5, Q-O8 (owner answer, version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-13 Working ABox for each question

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | An agent builds a **working ABox** for each question from tool outputs only. The working ABox is not stored in the enterprise ontology. |
| Specified in | [Ontology 11.6](./ontology-design-spec.md#116-how-an-agent-builds-the-working-abox) |
| Also decided by | Q-O7 |
| Notes | Also decided by Q-O7: only the evidence of the answer is kept, in the audit record. The working ABox is not kept after the answer. |
| Source | Question Q-O7 (owner answer, version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-14 Product-domain views and binding storage

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | A product-domain view composes published canonical or sub-domain terms. Product- or service-specific provider binding modules may be stored under a product-domain folder. Each tool descriptor stays linked to one or more approved sub-domain scopes. The data provider keeps ownership and approval rights. |
| Specified in | [Ontology 16.6](./ontology-design-spec.md#166-provider-binding-module-the-line-of-sight-to-data-providers); [Ontology 16.7](./ontology-design-spec.md#167-product-domain-view-module); [Ontology 22](./ontology-design-spec.md#22-repository-layout); [Repository: semantic-model/federated/product-domains/](./repository-design-spec.md#semantic-modelfederatedproduct-domains) |
| Also decided by | Q-O10, Q14 |
| Notes | Also decided by Q-O10 and Q14: data providers keep ownership. Product or service owners manage the integration context. Each binding links to one or more approved sub-domain scopes. |
| Source | Question Q-O10, Q14 (owner answer, version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-15 Request context taxonomy family

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | Request context is a separate taxonomy family. It has three concept schemes, one for each dimension: segment, channel, and jurisdiction. It is not part of the intent and journey taxonomy. |
| Specified in | [Ontology 14.9](./ontology-design-spec.md#149-request-context-schemes) |
| Notes | D-24 (Needs review) proposes to change the role of the context schemes from LENS to REFERENCE. |
| Source | Question Q-O11, Q-O12 (owner answer, version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-16 Output variants of a tool

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | A data source tool MAY have several **output variants**. Each variant gives the response shape (SHACL) of the tool for a set of context concepts. The data provider owns the variants and stores them with the provider binding in a `response-shapes/` folder. A variant narrows the tool contract. It never widens it. |
| Specified in | [Ontology 11.8](./ontology-design-spec.md#118-context-specific-response-shapes); [Ontology 16.6](./ontology-design-spec.md#166-provider-binding-module-the-line-of-sight-to-data-providers) |
| Source | Question Q-O13 (owner answer, version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-17 Entitlement boundary

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | Entitlement and access decisions stay outside the ontology. A response shape describes the response that a context normally receives. It does not grant or deny access. |
| Specified in | [Ontology 11.9](./ontology-design-spec.md#119-entitlement-boundary) |
| Source | Question Q-O13 (owner answer, version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-18 Tool descriptors and hints are governed items

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | Tool descriptors and reasoning hints are governed items with the same lifecycle, checks, and release as other items. |
| Specified in | [Governance 6](./governance-tooling-design-spec.md#6-governance-scope); [Governance 12](./governance-tooling-design-spec.md#12-validation-checks) |
| Source | Question Q15 (owner answer, version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-19 One governance configuration that fails closed

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Needs review |
| Criticality | High |
| Needed by | Phase 0 Stage 1 (WP-G1 creates the configuration) |
| Owner | Standards governance team; platform team |
| Proposed decision | Every governance tool reads parameter values from one versioned governance configuration. A tool fails closed when a value is missing. |
| If rejected | Each tool must define its own handling of an undecided value. |
| Written in | [Governance 20.4](./governance-tooling-design-spec.md#204-governance-configuration); [Governance Appendix E](./governance-tooling-design-spec.md#appendix-e-governance-configuration-template) |
| Source | Proposed in version 3.0 (governance D-15). No question confirmed it. |
| ODR | Not yet |

### D-20 Output variants and context schemes are governed items

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Decided |
| Decision | Output variants and context schemes are governed items. Entitlement stays outside the ontology. A response shape is not an access control. |
| Specified in | [Governance 6](./governance-tooling-design-spec.md#6-governance-scope); [Governance 12.5](./governance-tooling-design-spec.md#125-checks-for-context-schemes-and-output-variants) |
| Source | Question Q-O13 (owner answer, version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-21 Tool definition digest

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Needs review |
| Criticality | Critical |
| Needed by | Phase 0 Stage 0 (Stages 2, 3, and 5 use it) |
| Owner | Standards governance team; AI platform lead |
| Proposed decision | Each tool descriptor records the digest of the approved tool definition (`tlv:schemaDigest`). The runtime does not call a tool whose live definition has a different digest. |
| If rejected | Remove the digest from TLV 1.1, V-26, and REQ-TLV-10. Record tool poisoning as an accepted risk. |
| Written in | [Ontology 11.3](./ontology-design-spec.md#113-properties); [Ontology 11.4](./ontology-design-spec.md#114-requirements); [Ontology 11.6](./ontology-design-spec.md#116-how-an-agent-builds-the-working-abox); [Governance 12.6](./governance-tooling-design-spec.md#126-checks-for-tool-safety-fixtures-and-data-conformance) |
| Source | Peer review M11 |
| ODR | Not yet |

### D-22 OBQC is a secondary control

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Needs review |
| Criticality | Medium |
| Needed by | Phase 1 (runtime design update) |
| Owner | AI platform lead; council |
| Proposed decision | Ontology-based query checks (OBQC) in the runtime are a secondary control. A check rule becomes blocking only after its catch rate and false-alarm rate are measured on recorded questions (P-22). The primary controls are deterministic intent and scope selection, the tool contracts, and the data conformance check V-40. |
| If rejected | The runtime design keeps OBQC as a blocking control. Record the false-alarm risk. |
| Written in | [Governance 25.1](./governance-tooling-design-spec.md#251-runtime-design-pd-v22) |
| Source | Peer review M13 |
| ODR | Not yet |

### D-23 Reserved test namespace for fixtures

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Needs review |
| Criticality | Critical |
| Needed by | Phase 0 Stage 0 (Stage 1 reserves the namespace) |
| Owner | Standards governance team |
| Proposed decision | Test fixtures use the reserved namespace `{base}test/` and module prefixes that start with `t-`. A module with `test_only: true` cannot enter a release. |
| If rejected | Define another way to keep the fixture out of releases before Stage 5. |
| Written in | [Ontology 5.2](./ontology-design-spec.md#52-module-types); [Ontology 18](./ontology-design-spec.md#18-worked-example-household-wealth-planning); [Governance 12.6](./governance-tooling-design-spec.md#126-checks-for-tool-safety-fixtures-and-data-conformance); [Test 12](./test-design-spec.md#12-test-data) |
| Source | Peer review B5 |
| ODR | Not yet |

### D-24 Context schemes have the REFERENCE role

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Needs review |
| Criticality | Medium |
| Needed by | Phase 1 (context schemes) |
| Owner | Taxonomy owners |
| Proposed decision | Context schemes have the REFERENCE role, not the LENS role. Amends D-15. |
| If rejected | Restore the LENS role in Ontology Section 14.2 and in V-36. |
| Written in | [Ontology 14.2](./ontology-design-spec.md#142-taxonomy-roles); [Ontology 14.9](./ontology-design-spec.md#149-request-context-schemes) |
| Source | Peer review m3 |
| ODR | Not yet |

### D-25 Binding IRI space

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Needs review |
| Criticality | Critical |
| Needed by | Phase 0 Stage 0 (Stage 1 registers prefixes; Stage 5 uses the IRIs) |
| Owner | Standards governance team |
| Proposed decision | Provider binding modules and output variants have their own IRI space, `{base}bind/{provider}/{binding}/`. The IRI does not depend on the storage folder or on one sub-domain. |
| If rejected | Choose another IRI pattern that does not depend on the folder or on one sub-domain. |
| Written in | [Ontology 5.2](./ontology-design-spec.md#52-module-types); [Ontology 16.6](./ontology-design-spec.md#166-provider-binding-module-the-line-of-sight-to-data-providers); [Repository: semantic-model/federated/product-domains/](./repository-design-spec.md#semantic-modelfederatedproduct-domains) |
| Source | Peer review M5 |
| ODR | Not yet |

### D-26 Variant selection before the call plan

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Needs review |
| Criticality | Medium |
| Needed by | Phase 1 (runtime design update; output variants) |
| Owner | AI platform lead |
| Proposed decision | The runtime selects the output variant of each candidate tool before it plans the calls. It plans with the effective contract of the tool. |
| If rejected | Keep the version 3.0 order. Record that a selected tool can return no needed fact. |
| Written in | [Ontology 11.6](./ontology-design-spec.md#116-how-an-agent-builds-the-working-abox); [Ontology 11.7](./ontology-design-spec.md#117-tool-selection-decision-table); [Ontology 11.8](./ontology-design-spec.md#118-context-specific-response-shapes) |
| Source | Peer review M2 |
| ODR | Not yet |

### D-27 Concept-valued jurisdiction on rules

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Needs review |
| Criticality | Critical |
| Needed by | Phase 0 Stage 0 (Stage 3 builds CRV 1.2) |
| Owner | Standards governance team; compliance |
| Proposed decision | `crv:jurisdiction` takes a concept of the jurisdiction context scheme. The runtime selects rules by effective date and by the jurisdiction of the request context. |
| If rejected | Keep CRV 1.1 with a string value. The runtime cannot select rules by jurisdiction. |
| Written in | [Ontology 10.7](./ontology-design-spec.md#107-business-rule-metadata); [Ontology 19](./ontology-design-spec.md#19-what-the-enterprise-release-gives-agents); [Ontology Appendix A](./ontology-design-spec.md#appendix-a-common-rule-vocabulary-12-turtle) |
| Source | Peer review M8 |
| ODR | Not yet |

### D-28 Aggregation in formula inputs

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Needs review |
| Criticality | High |
| Needed by | Phase 0 Stage 3 (CRV 1.2 includes `crv:aggregation`) |
| Owner | Standards governance team; business rule owners |
| Proposed decision | A `crv:LinkedScope` or `crv:NeighborhoodScope` input that can have more than one value names an aggregation function (`crv:Sum`, `crv:Count`, `crv:Min`, `crv:Max`). Sum and count give 0 for no value; min and max give no value. Values with different units are not combined. Without an aggregation, more than one value is an error. |
| Rationale | Formulas such as a household net worth or a goal funded by several accounts need a sum over many values. Every operand scope of version 3.1 binds one value. |
| If rejected | Keep single-value inputs. Formulas over several accounts need a derived property that a tool provides. |
| Written in | [Ontology 10.5](./ontology-design-spec.md#105-inputs-operands-and-formulas); [Ontology 18.6](./ontology-design-spec.md#186-business-rules); [Ontology Appendix A](./ontology-design-spec.md#appendix-a-common-rule-vocabulary-12-turtle); [Governance 12.1](./governance-tooling-design-spec.md#121-check-catalog) |
| Source | Peer review of set 12022026-1302, Risk 1 |
| ODR | Not yet |

### D-29 Rule output dependency order

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Needs review |
| Criticality | Medium |
| Needed by | Phase 1 (rule executors, V-29) |
| Owner | Standards governance team; AI platform lead |
| Proposed decision | Rules that read the outputs of other rules (`crv:RuleOutputScope`) run in the order of these dependencies. The dependencies do not form a cycle; V-29 rejects a cycle. |
| Rationale | The worked example chains rules (the holding term reads the holding days). Version 3.1 did not define the order or reject a cycle. |
| If rejected | Forbid `crv:RuleOutputScope`. Each rule computes its own inputs. |
| Written in | [Ontology 10.5](./ontology-design-spec.md#105-inputs-operands-and-formulas); [Ontology 11.6](./ontology-design-spec.md#116-how-an-agent-builds-the-working-abox); [Governance 12.1](./governance-tooling-design-spec.md#121-check-catalog) |
| Source | Peer review of set 12022026-1302, Risk 1 |
| ODR | Not yet |

### D-30 OWL 2 profile split of modules

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Needs review |
| Criticality | High |
| Needed by | Phase 0 Stage 2 (closure builder and V-41); Stage 3 builds RTV 1.2 |
| Owner | Standards governance team; platform team |
| Proposed decision | Each module puts the property characteristics that are not in OWL 2 EL (inverse, symmetric, asymmetric, functional object, inverse functional, irreflexive) in a separate characteristics part, `{prefix}-characteristics.ttl`, with the same version. The main part of the core, the RTV, and each Entity Schema stays in OWL 2 EL. The fast profile and module-level V-13 use the EL closure (main parts). The full and RL profiles, V-14, integration V-13, the graph build, and the runtime use the full closure (main and characteristics parts). No module imports a characteristics part. RTV becomes version 1.2. |
| Rationale | An OWL 2 EL reasoner is complete only for OWL 2 EL. Without the split, the RTV characteristics put every Entity Schema outside OWL 2 EL, so the fast profile could not prove absence claims or consistency in pull requests. The runtime still gets the characteristics through the full closure. The cost: an inconsistency that a characteristic causes is found at integration level, not in the pull request. |
| If rejected | Keep the characteristics in the main parts. Module-level absence claims and V-13 then use the full profile for almost every module, inside P-20. |
| Written in | [Ontology 9.3](./ontology-design-spec.md#93-owl-2-profile-split); [Ontology 15.4](./ontology-design-spec.md#154-entity-schema-template); [Ontology 18.4](./ontology-design-spec.md#184-entity-schema-excerpts); [Ontology Appendix B](./ontology-design-spec.md#appendix-b-relationship-type-vocabulary-12-turtle); [Governance 12.1](./governance-tooling-design-spec.md#121-check-catalog); [Governance 12.2](./governance-tooling-design-spec.md#122-competency-questions); [Test 5](./test-design-spec.md#5-open-world-and-closed-world-rules); [Test 11](./test-design-spec.md#11-reasoning-profiles) |
| Source | Peer review of set 12022026-1302, DEF-01 (optional part, requested by the owner) |
| ODR | Not yet |

### D-31 Datatypes outside the OWL 2 datatype map

| Field | Value |
|---|---|
| Type | Design decision |
| Status | Needs review |
| Criticality | High |
| Needed by | Phase 0 Stage 2 (closure builder and V-42); Stage 3 builds CRV 1.2, which uses `xsd:date` |
| Owner | Standards governance team; platform team |
| Proposed decision | Data property ranges use the OWL 2 datatype map, plus an approved list of other datatypes (Ontology Table 13-1). The list has one entry: `xsd:date`. These datatypes are not used in datatype restrictions, data ranges, or class expressions. Before reasoning, the closure builder replaces their ranges with `rdfs:Literal` and their literals with `xsd:string` literals of the same lexical form, and changes the inferred literals back. Source files, loaded graphs, SHACL, SPARQL, and answers keep the original datatype. SHACL and V-40 check the literals. |
| Rationale | `xsd:date` is not in the OWL 2 datatype map. Some full reasoners reject it, and the OWL 2 profile validators report it, so V-13 and V-14 could fail on correct modules. Business dates are calendar dates; `xsd:dateTime` would add a time of day that the data does not have. The transformation is independent of the reasoner product. |
| If rejected | Use `xsd:dateTime` for all dates, with a convention for the time of day; or require a reasoner setting that ignores unsupported datatypes, which ties the design to a reasoner product. |
| Written in | [Ontology 13.2](./ontology-design-spec.md#132-logic-profile); [Governance 12.1](./governance-tooling-design-spec.md#121-check-catalog); [Governance 12.2](./governance-tooling-design-spec.md#122-competency-questions); [Governance F.7](./governance-tooling-design-spec.md#f7-reasoning-boundary); [Test 5](./test-design-spec.md#5-open-world-and-closed-world-rules) |
| Source | Found while the OWL 2 profile split was written (version 3.2) |
| ODR | Not yet |

---

## 5. Test design decisions

Decisions about how modules are tested.

### D-T1 Owners write competency questions

| Field | Value |
|---|---|
| Type | Test design decision |
| Status | Decided |
| Decision | Module owners write competency questions and expected answers. The platform generates starter tests from templates for repeated structure. |
| Rationale | Owners know the intended meaning. Generators remove repeated work. |
| Specified in | [Test 8](./test-design-spec.md#8-test-responsibilities-by-module); [Test 16](./test-design-spec.md#16-generated-starter-tests) |
| Source | Original design (confirmed in version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-T2 Sub-domains re-run inherited parent tests

| Field | Value |
|---|---|
| Type | Test design decision |
| Status | Decided |
| Decision | A sub-domain re-runs every inheritable test of its parents (Section 9). |
| Rationale | It protects the canonical meaning from a specialization. |
| Specified in | [Test 9](./test-design-spec.md#9-inherited-tests) |
| Source | Original design (confirmed in version 3.0) |
| ODR | To file at Phase 0 Stage 1 |

### D-T3 Reasoning profile for pull requests

| Field | Value |
|---|---|
| Type | Test design decision |
| Status | Needs review |
| Criticality | High |
| Needed by | Phase 0 Stage 2 (V-13 and the test runner) |
| Owner | Platform team; standards governance team |
| Current decision | Pull request checks use the fast reasoning profile. Full reasoning runs in the integration build (confirmed in version 3.0). |
| Proposed decision | Pull request checks use the fast reasoning profile on the EL closure (D-30), by the kind of claim. A positive claim that the fast profile proves passes; a positive claim that fails runs again with the full profile on the full closure when the full closure has more axioms. An absence claim uses the fast profile when the EL closure is in OWL 2 EL, and the full profile otherwise; at integration level every absence claim runs again on the full closure. Module-level V-13 follows the same rule. Full reasoning of all modules together runs in the integration build. |
| Rationale | Pull requests stay fast. A fast reasoner is complete only inside OWL 2 EL, but it never derives a false fact from the axioms that it uses. The standards layer, the TLV, and many domain modules use OWL 2 RL characteristics (peer review of set 12022026-1302, DEF-01). The profile split (D-30) keeps most EL closures in OWL 2 EL. |
| If rejected | Keep the version 3.0 rule. Record that a fast-profile pass outside OWL 2 EL does not prove consistency. |
| Written in | [Test 10](./test-design-spec.md#10-execution-levels); [Test 11](./test-design-spec.md#11-reasoning-profiles); [Governance 12.2](./governance-tooling-design-spec.md#122-competency-questions) |
| Source | Original design; amendment from peer review M7; revised after the peer review of set 12022026-1302 (DEF-01, DEF-02) |
| ODR | Not yet |

### D-T4 One enterprise test runner

| Field | Value |
|---|---|
| Type | Test design decision |
| Status | Needs review |
| Criticality | High |
| Needed by | Phase 0 Stage 2 (WP-G14) |
| Owner | Platform team |
| Proposed decision | One enterprise test runner reads the test manifests and calls the toolkit tools. |
| Rationale | One format and one report. |
| If rejected | Define the test tools per module type. |
| Written in | [Test 17](./test-design-spec.md#17-test-runner-design) |
| Source | Proposed in version 3.0. No question confirmed it. |
| ODR | Not yet |

### D-T5 Coverage thresholds are parameters

| Field | Value |
|---|---|
| Type | Test design decision |
| Status | Needs review |
| Criticality | Medium |
| Needed by | Phase 1 (V-33 coverage gate) |
| Owner | Council |
| Proposed decision | Coverage thresholds are governance parameters (P-19). |
| Rationale | The council sets targets after a baseline period. |
| If rejected | Write the thresholds into the Test Design Specification. |
| Written in | [Test 14](./test-design-spec.md#14-coverage-and-quality-gates) |
| Source | Proposed in version 3.0. No question confirmed it. |
| ODR | Not yet |

---

## 6. Questions

Questions for owners. A decided question has a final answer and a link to the section that specifies it. Q21 to Q25 were unnumbered open items in version 3.0.

### Q1 Relaxation of canonical rules

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | May a sub-domain relax a canonical rule, or only add stricter rules? |
| Decision | Stricter only. Relaxation only through a council-approved `crv:overrides`. |
| Rationale | Rule conflicts and regulatory risk |
| Specified in | [Ontology 16.2](./ontology-design-spec.md#162-extension-contract); [Governance 5](./governance-tooling-design-spec.md#5-decision-rights) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q2 Approval of rule instance changes

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Who approves rule instance changes? |
| Decision | Rule owner approves; domain steward reviews CRV conformance; domain owner approves only new rule types. |
| Rationale | Speed versus control |
| Specified in | [Governance 5](./governance-tooling-design-spec.md#5-decision-rights) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q3 Rule changes that need compliance approval

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Which rule changes need compliance approval? |
| Decision | Rules whose authority is a regulation, and all policy rules. |
| Rationale | Rule review workflow |
| Specified in | [Governance 7.2](./governance-tooling-design-spec.md#72-release-criteria) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q4 Lens taxonomies of version 1

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Which lens taxonomies are in scope for version 1, and in which tools are they kept? |
| Decision | The user intent / journey task taxonomy (verbs) and the data-concept taxonomy (nouns). Other taxonomies join later through the hub. |
| Rationale | Adapters to build first |
| Specified in | [Ontology 14.1](./ontology-design-spec.md#141-purpose) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q5 Formula language

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Is the FEEL subset the only formula language, or may derivation rules link to code? |
| Decision | FEEL subset by default; linked code for complex derivations with test vectors. Also decided by Q-O5: the enterprise expression language is a FEEL subset plus the enterprise function library. |
| Rationale | Generators and rule review |
| Specified in | [Ontology 10.5](./ontology-design-spec.md#105-inputs-operands-and-formulas) |
| Also decided by | Q-O5 |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q6 Authoring tools for rule owners

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Which authoring tools do business rule owners use? |
| Decision | Forms for parameters and effective dates; DMN modeler for linked decision models. |
| Rationale | Adoption |
| Specified in | [Governance 17](./governance-tooling-design-spec.md#17-platform-components) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q7 Security policy code as linked policy rules

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Is security's access policy code in the rule catalog as linked policy rules? |
| Decision | Yes, with metadata and tests in the catalog; code owned by security. |
| Rationale | Ownership boundary |
| Specified in | [Governance 20.1](./governance-tooling-design-spec.md#201-enterprise-integrations); [Ontology 10.3](./ontology-design-spec.md#103-business-rule-kinds) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q8 Release cadence and lanes

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Which release-train cadence, and do rule effective dates need a faster lane? |
| Decision | Cadence decided by the council (P-01); effective-date lane inside the train; hotfix lane. |
| Rationale | Business agility |
| Specified in | [Governance 9.1](./governance-tooling-design-spec.md#91-streams) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q9 Domain list and canonical ontologies

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Confirm the domain list, canonical ontologies, partition overlay decisions, and domain owners. |
| Decision | Ontology Design Specification Table 15-2. |
| Rationale | Ownership is hard to move later |
| Specified in | [Ontology 15.2](./ontology-design-spec.md#152-candidate-domain-register) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q10 Repository model

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Polyrepository per domain, or monorepository with code owners? |
| Decision | Monorepository with code owners, as in the Repository Design Specification. One repository holds the governance tools and the semantic model. Folder-level code owners and path-based pipeline rules give each owner control. Split a folder into its own repository only when it needs separate access control. |
| Rationale | Access control and pipeline independence |
| Specified in | [Governance 18.1](./governance-tooling-design-spec.md#181-repositories); [Repository: Repository layout](./repository-design-spec.md#repository-layout) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q11 Registry product

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Registry: extend the enterprise data catalog, or a dedicated registry? |
| Decision | Dedicated registry, synchronized with the data catalog. |
| Rationale | Build effort |
| Specified in | [Governance 19.1](./governance-tooling-design-spec.md#191-overview) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q12 Repositories for sub-domains

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Do sub-domains get their own repositories? |
| Decision | In the primary domain's repository unless access control needs a separate one. |
| Rationale | Ownership and access |
| Specified in | [Governance 18.1](./governance-tooling-design-spec.md#181-repositories) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q13 Sources that serve a whole canonical scope

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Does a source that serves the whole canonical scope bind through a provider-aligned sub-domain? |
| Decision | Yes, so the line-of-sight rule has no exceptions. |
| Rationale | Canonical stays provider-neutral |
| Specified in | [Ontology 16.1](./ontology-design-spec.md#161-kinds) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q15 Owner of tool registry links

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Which team owns the link between tool descriptors and the API catalog and MCP server registry? |
| Decision | The product or provider owner owns the link between a tool descriptor and the API catalog and MCP server registry. The AI platform team owns the registries and the automated link checks. Security reviews new authorization scopes. |
| Rationale | Endpoint validity checks |
| Specified in | [Governance 20.1](./governance-tooling-design-spec.md#201-enterprise-integrations) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q16 Source of truth for metric definitions

| Field | Value |
|---|---|
| Type | Question |
| Status | Needs review |
| Criticality | Medium |
| Needed by | Phase 1 (first derivation rules used as metrics) |
| Owner | Data governance; council |
| Question | Where are metric definitions (measures, dimensions, and their formulas) kept: as derivation rules in the rule catalogs, in a semantic-layer metric format such as the Open Semantic Interchange (OSI) specification, or both with a crosswalk? |
| Proposed decision | Derivation rules are the source of truth. Export to an interchange format when a consumer needs it. |
| Rationale | Two sources of truth for one metric give different answers |
| Written in | [Ontology 10.5](./ontology-design-spec.md#105-inputs-operands-and-formulas) |
| Source | Peer review m18 |
| ODR | Not yet |

### Q17 Owner of the use-case register

| Field | Value |
|---|---|
| Type | Question |
| Status | Needs review |
| Criticality | Medium |
| Needed by | Phase 1 (first canonical module, REQ-UC-2) |
| Owner | Council |
| Question | Who owns the use-case register and the maturity self-assessment (Section 20.5)? |
| Proposed decision | The council secretariat, with each business owner for its entries. |
| Rationale | No owner means no use-case discipline |
| Written in | [Governance 20.5](./governance-tooling-design-spec.md#205-use-case-register-and-maturity-self-assessment) |
| Source | Peer review m19 |
| ODR | Not yet |

### Q18 Lineage for risk and regulatory reporting

| Field | Value |
|---|---|
| Type | Question |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 (runtime audit record) |
| Owner | Business owners; compliance |
| Question | Will answers of the runtime platform feed risk or regulatory reporting? |
| Rationale | When yes, REQ-LIN-1 applies and the runtime audit record needs more fields |
| Used in | [Governance 20.6](./governance-tooling-design-spec.md#206-lineage-evidence-for-risk-and-regulatory-reporting) |
| Source | Peer review m20 |
| ODR | Not yet |

### Q19 Reasoner for the fast profile

| Field | Value |
|---|---|
| Type | Question |
| Status | Needs review |
| Criticality | High |
| Needed by | Phase 0 Stage 2 (WP-G2 selects the tools) |
| Owner | Platform team |
| Question | Which reasoner gives the fast profile: an OWL 2 EL reasoner only, or a reasoner that covers OWL 2 EL and OWL 2 RL together? |
| Proposed decision | An OWL 2 EL reasoner with the profile test of Section 12.2, used by the kind of claim (D-T3). Evaluate a combined EL and RL reasoner in WP-G2. |
| Rationale | The profile split (D-30) keeps most EL closures in OWL 2 EL. A module whose main part stays outside OWL 2 EL uses the slower full profile for absence claims. A combined EL and RL reasoner would cover more of them. |
| Written in | [Test 11](./test-design-spec.md#11-reasoning-profiles); [Governance 12.2](./governance-tooling-design-spec.md#122-competency-questions) |
| Source | Peer review M7 |
| ODR | Not yet |

### Q-O3 New RTV relationship types

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Are the new RTV types accepted (`rt:appliesWithin`, `rt:isContextFor`, `rt:hasRelationshipWith`, `rt:supports`, `rt:hasParty`)? |
| Decision | Yes. |
| Rationale | Needed by the worked example |
| Specified in | [Ontology Appendix B](./ontology-design-spec.md#appendix-b-relationship-type-vocabulary-12-turtle) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q-O4 Core IRIs or FIBO IRIs in domains

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Do domains use core IRIs (REQ-FIBO-3), or FIBO IRIs directly? |
| Decision | Core IRIs. FIBO through ADOPT and ALIGN. |
| Rationale | Insulation from FIBO changes versus direct interoperability |
| Specified in | [Ontology 8.1](./ontology-design-spec.md#81-three-modes-of-use) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q-O6 Instance IRI policy model

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Is the instance IRI policy central, or does each provider define its own with a crosswalk? |
| Decision | Central policy (PH-10) |
| Rationale | Facts from different tools must join |
| Specified in | [Ontology 11.4](./ontology-design-spec.md#114-requirements) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q-O8 Monetary attributes

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Are monetary attributes decimal literals with `ent:unit`, or monetary amount nodes? |
| Decision | Decimal literals with `ent:unit`; amount nodes only for multi-currency subjects. |
| Rationale | Formulas need literals |
| Specified in | [Ontology 7.2](./ontology-design-spec.md#72-core-areas) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q-O9 Place of answer templates

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Do answer templates belong in the ontology, or in the runtime? |
| Decision | In the ontology for deterministic answers; the runtime fills them with evidence references. |
| Rationale | Ownership of answer wording |
| Specified in | [Ontology 10.8](./ontology-design-spec.md#108-presentation-properties) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q-O11 Response when the context is unknown

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | What does the runtime do when the request has no context, or no context-specific variant matches (REQ-CTX-8)? |
| Decision | Use the default variant. The data provider reviews it as the fail-safe response. |
| Rationale | The default variant is the response for a caller whose context is not known |
| Specified in | [Ontology 11.8](./ontology-design-spec.md#118-context-specific-response-shapes) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q-O12 Jurisdiction scheme and ISO 3166

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Does the jurisdiction scheme reuse ISO 3166 as its concepts, or does the jurisdiction owner keep its own scheme with mappings to ISO 3166? |
| Decision | Own scheme with reviewed mappings to ISO 3166, because a jurisdiction can be a regulatory region that is not a country. |
| Rationale | Jurisdictions of rules are not always countries |
| Specified in | [Ontology 14.2](./ontology-design-spec.md#142-taxonomy-roles) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q-O13 Approval of output variants

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Who approves an output variant (D-16)? |
| Decision | The data provider approves. The data classification owner also reviews a variant that gives a property with a client-confidential classification. The domain steward is informed. |
| Rationale | A variant decides what a context receives |
| Specified in | [Governance 5](./governance-tooling-design-spec.md#5-decision-rights) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q-O14 Product-domain view format

| Field | Value |
|---|---|
| Type | Question |
| Status | Needs review |
| Criticality | Medium |
| Needed by | Phase 1 (first product-domain view) |
| Owner | Product owners; standards governance team |
| Question | Is the product-domain view module of Section 16.7 (manifest plus optional `view.ttl` with `nav:includesTerm` and `nav:includesScope`) accepted? |
| Proposed decision | Yes. |
| Rationale | V-02 cannot check a view without a format |
| Written in | [Ontology 16.7](./ontology-design-spec.md#167-product-domain-view-module) |
| Source | Peer review M6 |
| ODR | Not yet |

### Q-O15 Digest input of a tool definition

| Field | Value |
|---|---|
| Type | Question |
| Status | Needs review |
| Criticality | High |
| Needed by | Phase 0 Stage 2 (V-26) |
| Owner | AI platform team |
| Question | Which digest input is canonical for an MCP tool definition (D-21)? |
| Proposed decision | The tool name, description, and input schema, serialized as canonical JSON (RFC 8785), hashed with SHA-256. |
| Rationale | Two runtimes must compute the same digest |
| Written in | [Ontology 11.3](./ontology-design-spec.md#113-properties) |
| Source | Peer review M11 |
| ODR | Not yet |

### Q-T1 Format of table results

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Which result format for table results: CSV or SPARQL Results XML/JSON? |
| Decision | CSV, because reviewers read it in a diff. |
| Rationale | Affects: Expected files |
| Specified in | [Test 7](./test-design-spec.md#7-expected-results) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q-T2 Reasoner products

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Which reasoner products fill the fast and full profiles? |
| Decision | The platform team selects, with the same products as V-13 and V-14. |
| Rationale | Affects: Toolkit image |
| Specified in | [Test 11](./test-design-spec.md#11-reasoning-profiles) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q-T3 Masked real values in recorded responses

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Is a recorded provider response allowed to contain masked real values? |
| Decision | Synthetic values only. Masked real values need a data-protection decision. |
| Rationale | Affects: Provider tests |
| Specified in | [Test 12](./test-design-spec.md#12-test-data) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q-T4 When the mutation check runs

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | When does the restriction mutation check run? |
| Decision | On a schedule, on the integration build, advisory only. |
| Rationale | Affects: Run time |
| Specified in | [Test 14](./test-design-spec.md#14-coverage-and-quality-gates) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q-T5 Generator unit tests

| Field | Value |
|---|---|
| Type | Question |
| Status | Decided |
| Question | Does the test runner also run the unit tests of generators? |
| Decision | No. The generators have their own software tests (V-11 checks their output). |
| Rationale | Affects: Scope |
| Specified in | [Test 1](./test-design-spec.md#1-purpose-and-scope) |
| Source | Owner answer, version 3.0 |
| ODR | To file at Phase 0 Stage 1 |

### Q21 Source-control, identity, and CI services

| Field | Value |
|---|---|
| Type | Question |
| Status | Open |
| Criticality | Critical |
| Needed by | Phase 0 Stage 0 (Stage 1 creates the repository) |
| Owner | Platform owners |
| Question | Which approved source-control, identity, and CI services does the repository use? |
| Used in | [Build Phase 0: Stage 0: Review and decisions](./build-phase-0.md#stage-0-review-and-decisions); [Repository: Open decisions](./repository-design-spec.md#open-decisions) |
| Source | Repository Design Specification, Build Phase 0, and Governance 24.1 (unnumbered open items in version 3.0) |
| ODR | Not yet |

### Q22 Build and release locations

| Field | Value |
|---|---|
| Type | Question |
| Status | Open |
| Criticality | High |
| Needed by | Phase 0 Stage 2 (build outputs); Phase 1 (releases) |
| Owner | Platform owners |
| Question | Where do the pipeline build outputs and the signed enterprise releases go? |
| Used in | [Repository: Open decisions](./repository-design-spec.md#open-decisions) |
| Source | Repository Design Specification, Build Phase 0, and Governance 24.1 (unnumbered open items in version 3.0) |
| ODR | Not yet |

### Q23 Access-control groups for code owners

| Field | Value |
|---|---|
| Type | Question |
| Status | Open |
| Criticality | High |
| Needed by | Phase 0 Stage 1 |
| Owner | Platform owners; domain owners |
| Question | Which identity groups map to the folder-level code owners of the repository? |
| Used in | [Repository: Open decisions](./repository-design-spec.md#open-decisions) |
| Source | Repository Design Specification, Build Phase 0, and Governance 24.1 (unnumbered open items in version 3.0) |
| ODR | Not yet |

### Q24 First domain

| Field | Value |
|---|---|
| Type | Question |
| Status | Open |
| Criticality | Critical |
| Needed by | Phase 0 Stage 0 |
| Owner | Council; domain owners |
| Question | Which domain comes first, and which sources give its first lens taxonomies? |
| Used in | [Build Phase 0: Stage 0: Review and decisions](./build-phase-0.md#stage-0-review-and-decisions) |
| Source | Repository Design Specification, Build Phase 0, and Governance 24.1 (unnumbered open items in version 3.0) |
| ODR | Not yet |

### Q25 Governance metadata model requirements

| Field | Value |
|---|---|
| Type | Question |
| Status | Open |
| Criticality | High |
| Needed by | Phase 0 Stage 1 (WP-G1 registry) |
| Owner | Standards governance team |
| Question | Are REQ-GM-1 to REQ-GM-3 of the governance metadata model accepted? |
| Used in | [Governance 19.2](./governance-tooling-design-spec.md#192-model-and-key-queries) |
| Source | Repository Design Specification, Build Phase 0, and Governance 24.1 (unnumbered open items in version 3.0) |
| ODR | Not yet |

### Q26 Merge of facts across sub-domains

| Field | Value |
|---|---|
| Type | Question |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 (first question at canonical scope over more than one sub-domain) |
| Owner | Domain owners; AI platform lead |
| Question | A question at canonical scope covers every sub-domain that specializes the grounded terms. How do the facts of several sub-domains merge when they describe one shared entity, such as a household or a person? |
| Guidance | System-of-record claims have a sub-domain scope (REQ-LOS-3), so they do not decide this case. Options: a canonical-scope system-of-record claim that the primary domain owner approves; record each conflicting value as an ambiguity, as REQ-FRM-6 does. Also decide whether `core:asOfDate` comes from the request as-of time instead of from tool output, so that it cannot have several values. |
| Used in | [Ontology 11.6](./ontology-design-spec.md#116-how-an-agent-builds-the-working-abox); [Ontology 16.6](./ontology-design-spec.md#166-provider-binding-module-the-line-of-sight-to-data-providers) |
| Source | Peer review of set 12022026-1302, Risk 3 |
| ODR | Not yet |

---

## 7. Parameters

Values that the framework needs to operate, for example cadences and thresholds. The specifications do not set or commit them.

### P-01 Enterprise release cadence

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 (first enterprise release) |
| Owner | Council |
| Question | Enterprise release cadence. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance 9.1](./governance-tooling-design-spec.md#91-streams) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-02 Release cut-off point

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council |
| Question | Release cut-off point in each cycle. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance 9.2](./governance-tooling-design-spec.md#92-enterprise-release-train) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-03 Council meeting cadence

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | High |
| Needed by | Phase 0 (council charter) |
| Owner | Council charter |
| Question | Council meeting cadence. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance 4](./governance-tooling-design-spec.md#4-roles); [Governance 14.3](./governance-tooling-design-spec.md#143-forums) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-04 Forum cadences

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council |
| Question | Cadence of domain triage, rule and hint review, provider binding review, and the cross-domain working session. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance 14.3](./governance-tooling-design-spec.md#143-forums) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-05 Expedited review response time

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council |
| Question | Response time for expedited reviews. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance 14.3](./governance-tooling-design-spec.md#143-forums) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-06 Finding response times

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Low |
| Needed by | Phase 2 (detector) |
| Owner | Council |
| Question | Acknowledge and resolve times for each finding severity. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance 14.2](./governance-tooling-design-spec.md#142-routing-and-response-times) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-07 Publication objection window

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council |
| Question | Objection window when a canonical term is published. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance 5](./governance-tooling-design-spec.md#5-decision-rights) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-08 Minimum Provisional period

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council |
| Question | Minimum Provisional period before Release. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance 7.2](./governance-tooling-design-spec.md#72-release-criteria) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-09 Minimum deprecation period

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council |
| Question | Minimum deprecation period before retirement. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance 8.3](./governance-tooling-design-spec.md#83-deprecation) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-10 Minimum test cases per rule type

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 (first rule types) |
| Owner | Standards governance team |
| Question | Minimum number of test cases per business rule type. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Ontology 15.3](./ontology-design-spec.md#153-two-partitions) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-11 AI detector review

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Low |
| Needed by | Phase 3 (AI-assisted detection) |
| Owner | Platform team, approved by the council |
| Question | Review cadence and acceptance threshold for AI-assisted detectors. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance 13.5](./governance-tooling-design-spec.md#135-use-of-ai-in-detection); [Governance 23.1](./governance-tooling-design-spec.md#231-metrics) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-12 Standards review cadence

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Council |
| Question | Standards review cadence. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance 14.3](./governance-tooling-design-spec.md#143-forums) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-13 Metric targets

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1, after a baseline |
| Owner | Council, after a baseline period |
| Question | Metric targets not enforced by checks. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance 23.1](./governance-tooling-design-spec.md#231-metrics) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-14 Phase durations

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Before each phase plan |
| Owner | Program leadership |
| Question | Phase durations. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance 23.2](./governance-tooling-design-spec.md#232-roadmap) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-15 Taxonomy refresh cadences

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 (scheduled refresh) |
| Owner | Taxonomy owner |
| Question | Refresh cadence of each source taxonomy. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance 9.1](./governance-tooling-design-spec.md#91-streams) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-16 Maximum expansion rounds

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 (runtime) |
| Owner | AI platform lead, approved by the council |
| Question | Maximum number of expansion rounds when an agent builds the working ABox. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Ontology 11.6](./ontology-design-spec.md#116-how-an-agent-builds-the-working-abox) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-17 Triple store

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 (WP-G13) |
| Owner | Platform lead, approved by the council |
| Question | Triple store product and version for the integration graph and the release graph. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance Appendix F](./governance-tooling-design-spec.md#appendix-f-semantic-model-build-and-load-design) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-18 Taxonomy-to-ontology mapping predicate

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 (data-concept mappings) |
| Owner | Ontology lead, approved by the council |
| Question | Predicate that links a taxonomy concept to an OWL class or property in a mapping record. |
| Guidance | Choose from the SSSOM recommended predicates when the meaning fits (for example `rdfs:seeAlso`), or define an enterprise annotation property. Never `oboInOwl:hasDbXref`. |
| Used in | [Ontology 14.4](./ontology-design-spec.md#144-crosswalks-and-ontology-mappings) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-19 Test coverage thresholds

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 (V-33) |
| Owner | Council, after a baseline period |
| Question | Test coverage thresholds for V-33 and the severity of uncovered terms. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Test 14](./test-design-spec.md#14-coverage-and-quality-gates) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-20 Test time budgets

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | High |
| Needed by | Phase 0 Stage 2 |
| Owner | Platform lead |
| Question | Time budget and timeout of each test level. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Test 10](./test-design-spec.md#10-execution-levels) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-21 Context combination limit

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 (output variants) |
| Owner | Platform lead |
| Question | Maximum number of request-context combinations that V-37 enumerates for one tool. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance 12.5](./governance-tooling-design-spec.md#125-checks-for-context-schemes-and-output-variants) |
| Source | Parameter register, Governance 24.2 (version 3.0) |
| ODR | Not yet |

### P-22 OBQC rule thresholds

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 (runtime) |
| Owner | AI platform lead, approved by the council, after a baseline period |
| Question | Catch-rate and false-alarm-rate thresholds that an OBQC rule must meet before it blocks a query, and the size of the recorded question set. |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Governance 25.1](./governance-tooling-design-spec.md#251-runtime-design-pd-v22) |
| Source | Peer review M13 |
| ODR | Not yet |

### P-23 Intent selection threshold

| Field | Value |
|---|---|
| Type | Parameter |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 (runtime) |
| Owner | AI platform lead, approved by the council, after a baseline period |
| Question | Score threshold and margin for the selection of one intent candidate (Ontology Design Specification REQ-TAX-20). |
| Guidance | The owner decides the value, records it in an ODR, and adds it to the governance configuration. No value is proposed in the specifications. |
| Used in | [Ontology 14.7](./ontology-design-spec.md#147-intent-navigation-profiles) |
| Source | Peer review M9 |
| ODR | Not yet |

---

## 8. Placeholders

Values that the templates and examples mark with `{{PH-nn}}`. Do not replace a placeholder with an invented value.

### PH-01 Enterprise base IRI

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | Critical |
| Needed by | Phase 0 Stage 0 |
| Owner | Standards governance team |
| Guidance | Choose a stable HTTP IRI base under enterprise control. Do not use a host name of a system. Record it in an Ontology Decision Record. |
| Used in | [Ontology 5.1](./ontology-design-spec.md#51-base-iri) |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-02 Pinned FIBO Production release and OMG Commons version

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | High |
| Needed by | Phase 0 Stage 3 (WP-O3) |
| Owner | Standards governance team |
| Guidance | Select the release. Record the release identifier in the extraction module manifests. |
| Used in | [Ontology 8.1](./ontology-design-spec.md#81-three-modes-of-use) |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-03 Verified FIBO and Commons IRIs

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | High |
| Needed by | Phase 0 Stage 3 (WP-O3) |
| Owner | Standards governance team |
| Guidance | For each row of Table 8-2 and Table 7-1, confirm the IRI and its maturity in the pinned release. Replace or remove rows that do not exist or are not Release maturity. |
| Used in | [Ontology 7.2](./ontology-design-spec.md#72-core-areas) |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-04 Partitioning taxonomy source

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | Critical |
| Needed by | Phase 0 Stage 0 |
| Owner | Taxonomy owner of the subject-area taxonomy |
| Guidance | Register the source, its format, and its current version in the taxonomy hub. |
| Used in | [Ontology 14.2](./ontology-design-spec.md#142-taxonomy-roles) |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-05 Domain list and domain owners

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Enterprise Ontology Council |
| Guidance | Confirm each row of Table 15-2 and name one accountable owner per domain. |
| Used in | [Ontology 15.2](./ontology-design-spec.md#152-candidate-domain-register) |
| Notes | Related decided question: Q9 accepted the proposed domain list of Ontology Table 15-2. The owner names stay open here. |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-06 Canonical ontologies per domain

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Domain owner, council approves |
| Guidance | Confirm the prefixes and the level-2 nodes that each canonical ontology covers. |
| Used in | [Ontology 15.2](./ontology-design-spec.md#152-candidate-domain-register) |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-07 Sub-domains per domain

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Primary domain owner |
| Guidance | List the sub-domains, their kind, their parents, and their stewards. Start with the sub-domains that have data providers. |
| Used in | [Ontology 16.1](./ontology-design-spec.md#161-kinds) |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-08 Core class definitions

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | High |
| Needed by | Phase 0 Stage 3 (else the core classes stay Provisional) |
| Owner | Standards governance team |
| Guidance | Write a genus-and-difference definition for each core class. Confirm REQ-CORE-3. |
| Used in | [Ontology 7.2](./ontology-design-spec.md#72-core-areas) |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-09 Enterprise function library

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 (WP-G5) |
| Owner | Standards governance team |
| Guidance | List the functions that formulas may use (for example `days_between`, `years_between`, `add_months`). Give each a definition in FEEL and test vectors. |
| Used in | [Ontology 10.5](./ontology-design-spec.md#105-inputs-operands-and-formulas) |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-10 Instance IRI policy

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | Critical |
| Needed by | Phase 0 Stage 0 (V-40 on the fixture) |
| Owner | Standards governance team, with data providers |
| Guidance | Define how payload mappings mint instance IRIs from source keys, so that facts from different tools join (REQ-TLV-5). Sources such as planning, CRM, custody, and workplace systems seldom share a natural key. Decide where the shared enterprise identifier comes from. One pattern is an identity resolution tool that returns the enterprise identifier for a source key; other tools take it as a `tlv:PriorToolOutput` input. |
| Used in | [Ontology 5.2](./ontology-design-spec.md#52-module-types); [Ontology 11.4](./ontology-design-spec.md#114-requirements) |
| Notes | Related decided question: Q-O6 (one central policy). |
| Source | Placeholder register, Ontology 20 (version 3.0); guidance extended after the peer review of set 12022026-1302 (Risk 2) |
| ODR | Not yet |

### PH-11 Authorization scope names

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 (first real tool) |
| Owner | Security team |
| Guidance | Define the scope names that tool descriptors use and that on-behalf-of tokens carry. |
| Used in | [Ontology 11.3](./ontology-design-spec.md#113-properties) |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-12 Reference scheme content

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Reference data owners |
| Guidance | Supply the concepts of each reference scheme (tax treatment, engagement model, registration type, filing status, goal health, holding term, and others). |
| Used in | [Ontology 14.2](./ontology-design-spec.md#142-taxonomy-roles) |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-13 Supported languages

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Standards governance team |
| Guidance | List the languages for labels and retrieval cues. |
| Used in | [Ontology 12.2](./ontology-design-spec.md#122-required-annotations) |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-14 MCP server registry

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 (first real tool) |
| Owner | AI platform team |
| Guidance | Define where MCP servers are registered and how a tool descriptor refers to one. |
| Used in | [Ontology 11.3](./ontology-design-spec.md#113-properties) |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-15 Payload mapping language

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | Critical |
| Needed by | Phase 0 Stage 0 (V-40 on the fixture) |
| Owner | Standards governance team, with data providers |
| Guidance | Choose the mapping language (for example RML) and its version. |
| Used in | [Ontology 11.3](./ontology-design-spec.md#113-properties) |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-16 Product-domain views and owners

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Product or service owners, with domain owners |
| Guidance | Register each product or service view and its published canonical and sub-domain modules. Do not create a new ontology ownership area. |
| Used in | [Ontology 20](./ontology-design-spec.md#20-placeholders) |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-17 Intent, capability, journey, and data-concept scheme sources and owners

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | High |
| Needed by | Phase 0 Stage 4 |
| Owner | Taxonomy owners, with product and domain owners |
| Guidance | Register each approved scheme, its source, format, version, owner, and intended use. Keep source ownership when the hub ingests the scheme. |
| Used in | [Ontology 20](./ontology-design-spec.md#20-placeholders) |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-18 Approved data catalog, enterprise data model metadata source, and DCAT exchange profile

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 |
| Owner | Data governance and platform owners |
| Guidance | Identify the catalog and the data model metadata interface, the model-element identifiers, and the links to data concepts and provider bindings. |
| Used in | [Ontology 20](./ontology-design-spec.md#20-placeholders) |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

### PH-19 Context scheme sources and owners (segment, channel, jurisdiction)

| Field | Value |
|---|---|
| Type | Placeholder |
| Status | Open |
| Criticality | Medium |
| Needed by | Phase 1 (context schemes) |
| Owner | Client segmentation owner, channel owner, and jurisdiction (legal or compliance) owner, with taxonomy owners |
| Guidance | Register each context scheme, its source, format, version, owner, and the source-system codes that it maps to. Do not invent concepts or definitions. |
| Used in | [Ontology 14.9](./ontology-design-spec.md#149-request-context-schemes) |
| Notes | Related decided question: Q-O12 (own jurisdiction scheme with mappings to ISO 3166). |
| Source | Placeholder register, Ontology 20 (version 3.0) |
| ODR | Not yet |

---

## 9. Merged, renumbered, and removed identifiers

**Merged questions.** These questions asked for the same decision as another record. The other record holds the question and the answer.

| Retired ID | Merged into | Reason |
|---|---|---|
| Q-O1 | [D-10](#d-10-tool-vocabulary-in-the-standards-layer) | The answer confirmed D-10. |
| Q-O2 | [D-11](#d-11-business-rules-and-reasoning-hints) | The answer confirmed D-11 and set the approval of always-applied hints. |
| Q-O5 | [Q5](#q5-formula-language) | Both questions decided the formula language. |
| Q-O7 | [D-13](#d-13-working-abox-for-each-question) | The answer confirmed D-13 and set what is kept after the answer. |
| Q-O10 | [D-14](#d-14-product-domain-views-and-binding-storage) | The answer confirmed D-14. |
| Q14 | [D-14](#d-14-product-domain-views-and-binding-storage) | Same question as Q-O10, in the governance specification. |
| Q-O16 | D-21, D-23 to D-27 | The question asked to accept these decisions. Their status now tracks the acceptance. |
| Q20 | [D-22](#d-22-obqc-is-a-secondary-control) | The question asked to accept D-22. Its status now tracks the acceptance. |

**Renumbered decisions.** In version 3.0, the Ontology Design Specification and the Governance and Tooling Specification both used D-14 to D-16 for different decisions. The ontology numbers did not change.

| Version 3.0 (governance) | Now |
|---|---|
| D-14 | D-18 |
| D-15 | D-19 |
| D-16 | D-20 |

**Duplicates removed.** These records were in more than one specification. This register keeps one record. Where the texts differed, the record keeps the complete text and says so in "Notes".

| ID | Was in |
|---|---|
| D-05, D-06, D-08, D-09 | Ontology Section 3 and Governance Section 3 |
| P-10, P-19, P-20 | Governance Section 24.2 and Test Section 20 |

---

## 10. Change history

| Version | Change |
|---|---|
| 3.1 (set 12022026-1302) | First register. Built from the decision tables of the specifications of set 12022026-0900 and the peer-review corrections. |
| 3.1 (in-place change of set 12022026-1302) | All decisions, questions, parameters, and placeholders moved from the specifications into this register. Duplicates removed and merged. Added criticality, needed by, owner, and section links for every record. Added Q21 to Q25 for open items that had no number. D-19, D-T3, D-T4, and D-T5 changed to Needs review: no owner answer confirmed them, or version 3.1 proposes a change. |
| 3.2 | Changes from the peer review of set 12022026-1302. New records D-28, D-29, and Q26. D-T3 and Q19 revised: the fast reasoning profile is used by the kind of claim. PH-10 guidance extended with the identity resolution pattern. |
| 3.2 (in-place change) | OWL 2 profile split: new record D-30. D-T3 and Q19 revised to use the EL closure. |
| 3.2 (in-place change) | Datatype policy: new record D-31 (`xsd:date` outside the OWL 2 datatype map). |
