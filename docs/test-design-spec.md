# Ontology Test Design Specification

## How each module of the enterprise ontology proves its meaning, rules, and bindings with executable tests

This document defines how the enterprise ontology is tested. Every module (standards, canonical, sub-domain, product-domain view, intent profile, taxonomy, and provider binding) owns executable tests. A test runs a SPARQL query, an OWL reasoning query, a SHACL shape, or a rule executable. It compares the result with an expected result that is stored in the repository.

This document extends these specifications:

- [Governance and Tooling Design Specification](./governance-tooling-design-spec.md) (checks V-10, V-17, V-31, and Section 12)
- [Ontology Design Specification](./ontology-design-spec.md) (competency questions, rule test cases, and the reference fixture)
- [Repository Design Specification](./repository-design-spec.md) (the `tests/` folders)

Read the [Glossary](./glossary.md) for the terms and acronyms that this document uses. This document follows ASD-STE100 Simplified Technical English. It is a design only. Do not build the test tools until the owners have reviewed this document.

**Version 4.0.** The framework is domain-neutral (Ontology Design Specification Section 8). The test design does not change. The examples in this document use financial-services terms (joint accounts, households). They show the test mechanisms, which work the same in any industry. The reference fixture of the template is domain-neutral (Ontology Design Specification Section 18).

**Version 3.2.** This version changes the reasoning profile rules of Section 11 (the fast profile is used by the kind of claim, on the EL closure of the OWL 2 profile split), the closure graph of Section 5, REQ-TEST-17, and the manifest example of Appendix A. These changes come from the peer review of set 12022026-1302.

**Version 3.1.** This version includes the corrections of the peer review of set 12022026-0900: the OWL 2 EL profile rule for the fast profile (Section 11), the test namespace for fixtures (Section 12), N-Triples term syntax in table results (Section 7), and tests for response-shape isolation and tool definition digests (Section 8). The decision register (`decisions.md`) is the authoritative list of decisions.

## Table of contents

- [How to use this document](#how-to-use-this-document)
- [Part A – Purpose and decisions](#part-a--purpose-and-decisions)
  - [1. Purpose and scope](#1-purpose-and-scope)
  - [2. Principles](#2-principles)
  - [3. Decisions](#3-decisions)
- [Part B – Test model](#part-b--test-model)
  - [4. Test kinds](#4-test-kinds)
  - [5. Open-world and closed-world rules](#5-open-world-and-closed-world-rules)
  - [6. Test files and manifest](#6-test-files-and-manifest)
  - [7. Expected results](#7-expected-results)
- [Part C – What each module tests](#part-c--what-each-module-tests)
  - [8. Test responsibilities by module](#8-test-responsibilities-by-module)
  - [9. Inherited tests](#9-inherited-tests)
- [Part D – Execution](#part-d--execution)
  - [10. Execution levels](#10-execution-levels)
  - [11. Reasoning profiles](#11-reasoning-profiles)
  - [12. Test data](#12-test-data)
  - [13. Reports](#13-reports)
- [Part E – Quality gates and change control](#part-e--quality-gates-and-change-control)
  - [14. Coverage and quality gates](#14-coverage-and-quality-gates)
  - [15. Change control for tests](#15-change-control-for-tests)
  - [16. Generated starter tests](#16-generated-starter-tests)
- [Part F – Implementation guide](#part-f--implementation-guide)
  - [17. Test runner design](#17-test-runner-design)
  - [18. Tests of the test framework](#18-tests-of-the-test-framework)
  - [19. Work package WP-G14](#19-work-package-wp-g14)
  - [20. Open questions and parameters](#20-open-questions-and-parameters)
  - [21. References](#21-references)
- [Appendix A. Test manifest template](#appendix-a-test-manifest-template)
- [Appendix B. Example tests](#appendix-b-example-tests)

---

### How to use this document

This document has two readers: the owners of ontology modules, who write tests, and AI coding agents that build the test tools.

**Conventions**

| Convention | Meaning |
|---|---|
| SHALL, SHOULD, MAY | Mandatory, recommended, optional |
| `REQ-TEST-n` | A requirement with a stable identifier |
| `TC-{prefix}-{kind}-{nnn}` | A test case identifier. `{prefix}` is the module prefix. `{kind}` is a test kind of Section 4. |
| `V-nn` | A validation check of the Governance and Tooling Design Specification |
| `P-nn` | A governance parameter. The named owner decides the value. This document does not set it. |
| `WP-G14` | The work package that builds the test framework (Section 19) |

**How a module owner uses this document**

1. Read Section 4 to choose the test kind for each statement that you want to prove.
2. Read Section 8 to learn which tests your module level SHALL have.
3. Write tests in the format of Section 6. Keep expected results in the repository (Section 7).
4. Run `onto-test run` locally before you open a pull request (Section 17).

**How an implementing agent uses this document**

1. Build the runner and the checks in the order of Section 19.
2. Do not invent values for parameters. When a tool needs a value that is not decided, it fails closed and reports the missing parameter (Governance and Tooling Design Specification, REQ-CFG-3).

---

# Part A – Purpose and decisions

## 1. Purpose and scope

An ontology module makes claims: a term has a meaning, a class is a subclass of another class, a rule gives a result, a tool provides a property. A test turns one claim into an executable check with an expected result. The tests protect the meaning when people change a module, an import, or a tool.

**In scope**

- The test kinds and the rules to write them.
- The test files, the test manifest, and the expected-result formats.
- The tests that each module level owns, and the tests that a module inherits from its parents.
- The execution levels, the reasoning profiles, and the test data.
- Coverage gates, change control for tests, and generated starter tests.
- The design of the test runner and the tests of the test framework.

**Out of scope**

- Unit tests of the governance tool code in `source/`. Normal software testing covers them.
- Performance tests and load tests of the runtime platform.
- Evaluation of agent answers. The runtime design covers it.
- Test of live provider systems. Tests use recorded samples only (REQ-TEST-9).

**Relation to existing checks**

| Existing check | Relation to this document |
|---|---|
| V-08, V-09 | Shape tests of Section 4 prove rule templates with valid and invalid samples. |
| V-10 | Rule tests of Section 4 are the tests that V-10 runs. |
| V-13, V-14 | Consistency and projection tests run these reasoners at the levels of Section 11. |
| V-17 | Competency questions are one test kind. This document gives them the common format. |
| V-31 | Route tests are one test kind. |
| V-32 to V-35 | New checks of Section 14. They check the tests. |

## 2. Principles

1. **Every claim has a test.** A published term, rule type, hint type, tool descriptor, mapping, and profile has at least one test that uses it.
2. **Owners write the tests for meaning.** The owner of a module writes the competency questions and the expected answers. A tool cannot know the intended meaning.
3. **Tools write the structure.** Generators create starter tests for repeated structure, such as shapes and rule skeletons (Section 16).
4. **Test the negative case.** A test suite that only checks expected answers cannot find a model that accepts too much.
5. **One format.** All modules use one test format, so that one runner and one report serve all levels.
6. **Expected results are source.** They are files in the repository. A change to an expected result is a reviewed change.
7. **Tests are deterministic.** The same input gives the same result. A test that is sometimes wrong is not allowed.
8. **Synthetic data only.** Tests never use client data.
9. **Fast first, deep later.** Pull requests run fast tests. The integration build runs the deep reasoning tests.

## 3. Decisions

The [decision register](./decisions.md) holds the test design decisions D-T1 to D-T5, with status, criticality, owner, rationale, and the section that specifies each one. This document does not keep a copy.

---

# Part B – Test model

## 4. Test kinds

Each test has one kind. The kind sets the method and the pass condition.

**Table 4-1. Test kinds**

| Kind | Code | What it proves | Method | Pass condition |
|---|---|---|---|---|
| Competency question | `cq` | The ontology can answer a business question | SPARQL SELECT or ASK on the test data, with the reasoning profile that the test names | The result equals the expected result |
| Empty-result query | `cq-empty` | The ontology does not give a wrong answer | SPARQL SELECT or ASK | The result is empty (or ASK is false) |
| Violation query | `verify` | The data has no violation of a stated rule | A SPARQL SELECT that matches violations, in the style of ROBOT `verify` | The result is empty |
| Entailment | `entail` | A fact follows from the axioms | SPARQL on the closure graph (Section 5) | Each expected triple or answer is present |
| Non-entailment | `not-entail` | A wrong fact does not follow | SPARQL on the closure graph | Each unwanted triple or answer is absent |
| Consistency | `consistency` | The module is consistent, or a bad sample is not | Reasoner | Consistent, with no unsatisfiable class. For a negative sample: inconsistent, with the expected explanation |
| Shape | `shape` | Data meets a constraint | SHACL on a valid sample and an invalid sample | The valid sample conforms. The invalid sample gives exactly the expected violations. |
| Rule | `rule` | A rule executable gives the expected outputs | The rule executable (SHACL, DMN, formula contract, transition table) on named inputs | Outputs equal the expected outputs |
| Route | `route` | The retrieval route finds the right hint, property, or tool | The retrieval test runner (V-31) on a test question | The expected items are retrieved and the others are not |
| Profile | `profile` | An intent resolves to the right resources | The query pack on the profile graph | The expected view, terms, scopes, tools, and rules are returned (REQ-TAX-15) |
| Mapping | `mapping` | A payload mapping turns a recorded response into the expected triples | The mapping processor on a recorded sample | The triples equal the expected triples |
| Tool | `tool` | Tool inputs resolve in the right order; the right output variant is selected; a changed tool definition is not called | Tool index, dependency analysis, variant selection rules, and digest compare | The expected call order, the expected variant, no input cycle, and no call when the digest differs |
| Taxonomy | `taxonomy` | A scheme is sound | SKOS checks and SPARQL | No cycle, no orphan, every concept labeled, each mapping target exists |

**REQ-TEST-1.** Every test SHALL have exactly one kind from Table 4-1.

**REQ-TEST-2.** A test SHALL state the claim that it proves and the requirement or business question that it comes from.

## 5. Open-world and closed-world rules

OWL uses the open-world assumption: a fact that is missing is unknown, not false. SPARQL queries on asserted triples use closed-world logic. This difference causes wrong tests. The rules below prevent it.

**The closure graph.** For tests that need inference, the runner builds a **closure graph**. The closure graph is the union of the test data, the module and its imports, and the triples that the named reasoner infers. A test names its reasoning profile (Section 11). The runner caches the closure graph by input hash.

The closure graph depends on the profile (Ontology Design Specification Section 9.3, REQ-PROF-5). The `fast` profile uses the **EL closure**: the main parts of the module and its imports. The `full` and `rl` profiles use the **full closure**: the main parts and the characteristics parts. The runner gives each reasoner the input of Ontology Design Specification REQ-DT-3: an `xsd:date` range becomes `rdfs:Literal`, and an `xsd:date` literal becomes an `xsd:string` literal with the same lexical form. The runner changes such literals in the inferred triples back to `xsd:date`, so that SPARQL queries and expected results use the original datatypes.

| Need | Use | Reason |
|---|---|---|
| Structure of asserted axioms or data | SPARQL on asserted triples (`reasoning: none`) | No inference is needed |
| A subclass, type, or property fact that follows from axioms | `entail` on the closure graph | The reasoner makes the fact explicit |
| A fact that must not follow | `not-entail` on the closure graph | Protects against an axiom that is too broad |
| A required property or value in data | `shape` (SHACL) | SHACL is closed-world and is designed for it |
| A logical contradiction | `consistency` | Only a reasoner can find it |

**REQ-TEST-3.** A test that depends on a missing fact (`FILTER NOT EXISTS`, `cq-empty`, or `not-entail`) SHALL use a test data set that the test declares as **complete** (`data_closed: true`). The result is valid for that data set only.

**REQ-TEST-4.** A test SHALL NOT use a query on asserted triples to prove an inferred fact. It SHALL use the closure graph.

**REQ-TEST-5.** A test that uses a taxonomy SHALL NOT use `skos:broader` as a subclass link. It SHALL use property paths on the taxonomy graph (Governance and Tooling Design Specification, Appendix F, Section F.7).

## 6. Test files and manifest

Each module has a `tests/` folder at its root. The manifest lists the tests. The files are plain text.

```text
{module}/tests/
  manifest.yaml                one entry for each test (Appendix A)
  data/                        synthetic test data sets
    {dataset}.ttl
  cq/                          competency questions
    {name}.rq
    {name}.expected.csv
  verify/                      violation queries
    {name}.rq
  entail/                      entailment and non-entailment tests
    {name}.rq
    {name}.expected.csv
  consistency/
    {name}.ttl                 sample
    {name}.expected.yaml       outcome and expected explanation
  shapes/
    {shape}/
      valid.ttl
      invalid.ttl
      invalid.expected.ttl     the expected SHACL validation report
  rules/
    {rule}/
      inputs.ttl
      expected.ttl
  routes/
    {name}.yaml                question, expected and unwanted items
  samples/                     recorded provider responses (provider bindings only)
    {tool}/{case}.json
    {tool}/{case}.expected.ttl
  generated/                   starter tests from generators (Section 16)
```

**Test identifier.** `TC-{prefix}-{kind}-{nnn}`. Example: `TC-fin-cq-007`. `{prefix}` is the module prefix that the registry allocates. The number never changes and is not reused. A retired test keeps its number.

**Manifest entry fields**

| Field | Required | Meaning |
|---|---|---|
| `id` | Yes | Test identifier |
| `kind` | Yes | Kind code from Table 4-1 |
| `claim` | Yes | One sentence in plain language. Example: "A joint account has at least two account holders." |
| `source` | Yes | Requirement, rule, or business question that the test comes from |
| `module` | Yes | Module IRI and version under test |
| `level` | Yes | Lowest level that runs the test: `module`, `integration`, or `release` |
| `reasoning` | Yes | `none`, `fast`, `full`, or `rl` (Section 11) |
| `data` | Yes, if data is used | List of data files. A closed set has `data_closed: true`. |
| `query` / `shape` / `inputs` | By kind | The file that holds the test logic |
| `expected` | Yes | The expected-result file |
| `compare` | For queries | `set`, `ordered`, `boolean`, or `count` |
| `inheritable` | Yes | `true` when a sub-domain SHALL re-run the test (Section 9) |
| `severity` | Yes | `blocking` or `advisory` |
| `owner` | Yes | The owner group in the registry |
| `status` | Yes | `active`, `starter`, `quarantined`, or `retired` |
| `tags` | No | Free labels, for example `regulatory` or `rule-hint` |

**REQ-TEST-6.** Every test file SHALL be listed in the manifest. The runner SHALL fail when a file in `tests/` has no manifest entry or when a manifest entry has no file.

**REQ-TEST-7.** A test with `status: starter` SHALL NOT be `blocking` until its owner has filled and approved the expected result (Section 16).

**REQ-TEST-8.** A `quarantined` test SHALL have an owner, a reason, and an expiry date. An expired quarantine SHALL fail the build. The platform shows the count of quarantined tests on the documentation portal.

## 7. Expected results

An expected result is a file next to the test. It is source, and it has an owner.

| Form | Used for | Format |
|---|---|---|
| Table | `cq`, `entail`, `not-entail` with SELECT | CSV with a header row. Each cell is one RDF term in N-Triples syntax: an IRI in angle brackets, a literal in double quotes with its datatype IRI or language tag. Prefixed names are not allowed. |
| Boolean | ASK queries | A file that contains `true` or `false` |
| Graph | `rule`, `mapping`, `shape` reports | Turtle |
| Outcome | `consistency` | YAML: `outcome: consistent` or `inconsistent`, and the expected explanation axioms |

**Comparison rules**

1. The runner sorts rows before it compares them, unless `compare: ordered`.
2. Blank node labels do not matter. A query SHOULD return IRIs or literals. If a blank node is needed, the test SHALL skolemize it or compare the graph by isomorphism.
3. Numbers compare by value and datatype. A tolerance is allowed only when the test sets it. The tolerance value SHALL be in the test file, not in the runner.
4. The expected result for `cq-empty`, `verify`, and `not-entail` is an empty table.

**REQ-TEST-9.** A test of a provider binding SHALL use recorded sample responses. It SHALL NOT call a live provider system, tool, or API.

**REQ-TEST-10.** The runner SHALL print a readable difference when a result differs: missing rows, extra rows, and, for a graph, missing and extra triples.

## Part B summary

```mermaid
flowchart LR
  M["Module<br/>(ontology, rules,<br/>binding, profile)"] --> T["tests/manifest.yaml"]
  T --> Q["Query, shape,<br/>or rule inputs"]
  T --> D["Synthetic data"]
  T --> E["Expected result"]
  Q --> R["Runner"]
  D --> R
  M --> R
  R --> C["Closure graph<br/>(only if reasoning is not none)"]
  C --> X["Actual result"]
  R --> X
  X --> CMP{"Compare"}
  E --> CMP
  CMP -->|equal| PASS["Pass"]
  CMP -->|different| FAIL["Fail with a readable difference"]
```

---

# Part C – What each module tests

## 8. Test responsibilities by module

Each module level has a minimum test set. The numbers of tests are not set here. The owners decide them, and the coverage gates of Section 14 check them.

**Table 8-1. Minimum tests by module level**

| Module level | Owner | The module SHALL have |
|---|---|---|
| Standards layer (core, RTV, CRV, TLV, `ent`, `nav`) | Standards governance team | `consistency`. `shape` tests with valid and invalid samples for every template and meta-shape. `entail` tests for the property hierarchy of the RTV. `route` and `tool` tests for the TLV on the fixture. |
| Canonical Entity Schema | Domain owner | `cq` for the published terms. `entail` for the main class and property facts. `not-entail` for the main restrictions. `consistency`. At least one negative sample for each cardinality or disjointness axiom. Only synthetic data. No source system. |
| Canonical Rule Schema and rule catalog | Domain owner and business rule owners | `shape` for each rule template. `rule` for each business rule instance, with the test cases that P-10 requires. `route` for each hint instance. |
| Sub-domain Entity Schema | Sub-domain steward | All inheritable parent tests (Section 9). `cq` for each specialized term. `entail` that the specialization is a subclass of its parent. `consistency` with the parent closure. |
| Sub-domain Rule Schema and catalog | Sub-domain steward | The same as the canonical rule tests, plus an override test for each `crv:overrides` with the council reference. |
| Product-domain view | Product or service owner | `cq` that each referenced term is published and in scope. `verify` that the view adds no axiom to a canonical term. |
| Intent navigation profile | Product or service owner | `profile` tests (REQ-TAX-15). Competency questions from the customer side: for one intent, the expected view, terms, scopes, tools, and rules. |
| Provider binding | Data provider, with the product or service owner | `mapping` on recorded sample responses. `shape` with the provider profile on mapped output. `tool` for input order and cycles. `verify` for system-of-record precedence and line of sight. Negative samples: an error response and a response that has a missing field. |
| Taxonomy scheme and mapping set | Taxonomy owner and mapping author | `taxonomy` tests. `verify` that mapping targets exist and that no mapping uses an identity predicate. |
| Process model | Process owner | `verify` that each task that implements an intent links to an existing intent concept. |

**Tests of output variants.** An output variant (Ontology Design Specification Section 11.8) uses the existing test kinds. Do not add a new kind. The data provider writes these tests in `response-shapes/{variant}/tests/`:

- A `shape` test with a conforming sample response. Expected result: `conforms`.
- A `shape` negative test with a response that has a property that the variant does not allow. Expected result: the shape reports a violation. For a runtime that drops such triples, a `tool` test checks that the triple is absent and that a finding is recorded.
- A `tool` selection test. The input is a request context (for example one segment concept and one channel concept). The expected result is the name of the selected variant. Add one test for a broader concept that falls back to a more general variant.
- A `tool` default test. The input has no context, or a context with no matching variant. The expected result is the default variant.

- A `shape` isolation test. Run the constraint-shape bundle and the provider profile on a response that conforms to the narrowest variant of the tool. Expected result: `conforms`. The test proves that no response shape is in the bundle (Ontology Design Specification REQ-CTX-14).

V-33 counts a variant as covered only when these tests exist. V-35 requires the negative test. V-37 finds ties between variants. A selection test does not replace V-37.

**Tests of tool definitions.** The data provider writes a `tool` digest test for each tool. The input is a recorded tool definition with one changed description. The expected result is: no call, a context gap, and a finding (Ontology Design Specification REQ-TLV-10).

**REQ-TEST-32.** Each output variant SHALL have a conforming-response test and a negative test.

**REQ-TEST-33.** Each tool that has variants SHALL have a selection test for each variant and a default-variant test.

**REQ-TEST-34.** A test of a variant SHALL NOT use entitlement data or prove an access decision (Ontology Design Specification Section 11.9).

**REQ-TEST-35.** Each tool that has variants SHALL have a `shape` isolation test.

**REQ-TEST-36.** Each tool descriptor SHALL have a `tool` digest test.

**Example: a canonical competency question**

The business question is: "Which accounts have more than one account holder?" The test has a SPARQL query, the data set `household.ttl`, and the file `cq/joint-accounts.expected.csv`. The negative test `cq-empty` uses a data set with one holder for each account. Its result SHALL be empty.

**REQ-TEST-11.** Each module SHALL have a test for each of its published terms, rule types, hint types, tool descriptors, mappings, and profiles. A term can be covered by a test that uses it in a query pattern (Section 14).

**REQ-TEST-12.** A canonical module SHALL NOT use a source system or a provider tool in its tests.

## 9. Inherited tests

A sub-domain specializes a canonical ontology. The specialization SHALL keep the canonical meaning (the extension contract, V-12). Tests enforce this rule.

**How inheritance works**

1. A parent test with `inheritable: true` is part of the contract of that parent.
2. The sub-domain manifest lists its parents. The registry supplies the parent versions.
3. At the module level, the runner collects the inheritable tests of each parent. It runs them against the **sub-domain closure**: the sub-domain, its parents, and the standards layer.
4. The runner also takes the parent's test data. The test data of the sub-domain can add facts. It SHALL NOT remove a parent fact.
5. A depth-2 sub-domain inherits the tests of its whole parent chain and its secondary parents.

```mermaid
flowchart TB
  STD["Standards layer tests"] --> CAN
  CAN["Canonical module<br/>inheritable tests"] --> SUB1["Sub-domain A<br/>runs canonical tests<br/>and adds its own"]
  CAN --> SUB2["Sub-domain B<br/>runs canonical tests<br/>and adds its own"]
  SUB1 --> SUB3["Sub-domain A.1<br/>runs canonical and A tests<br/>and adds its own"]
  SUB1 --> PB["Provider binding<br/>(bound to Sub-domain A)<br/>runs scope tests"]
  SUB2 --> PV["Product-domain view<br/>and intent profile<br/>(composes A and B)"]
  SUB1 --> PV
```

**Which tests are inheritable.** The author of a test sets `inheritable`. The defaults are in the table.

| Kind | Default |
|---|---|
| `cq`, `cq-empty`, `entail`, `not-entail`, `consistency` | `true` |
| `shape` for a canonical constraint | `true` |
| `verify` | `true` when the query uses only canonical terms |
| `rule`, `route`, `mapping`, `profile`, `tool`, `taxonomy` | `false` |

**When an inherited test fails.** The sub-domain owner has these options:

1. Fix the sub-domain. This is the normal option.
2. Ask the parent owner to change the parent test, because the canonical meaning must change. This is a canonical change with its own review.
3. Ask the council for a recorded exception (an ODR of kind Exception). The exception SHALL name the test, the reason, and a review date. It is the same route as a rule override (Governance and Tooling Design Specification, Q1).

A sub-domain owner SHALL NOT delete or change an inherited test.

**REQ-TEST-13.** The module pipeline SHALL run every inheritable test of every parent against the sub-domain closure.

**REQ-TEST-14.** A failure of an inherited test SHALL block the sub-domain pull request. Only a council ODR of kind Exception SHALL allow it. The ODR SHALL have a review date.

**REQ-TEST-15.** When a parent adds or changes an inheritable test, the integration pipeline SHALL run it against every registered sub-domain. A failure SHALL raise a work item for the sub-domain owner, with the parent owner informed.

---

# Part D – Execution

## 10. Execution levels

The pipeline runs tests at three levels. A test runs at its declared level and at every higher level.

**Table 10-1. Execution levels**

| Level | When | Scope | Reasoning | Purpose |
|---|---|---|---|---|
| Module | Each pull request | Changed module and its imports. Inheritable tests of parents for a changed sub-domain. | `none` and `fast`. `full` under the conditions of Section 11 | Fast feedback to the author |
| Integration | Each integration build | All candidate modules merged | `none`, `fast`, `full`, and `rl` | Find cross-module effects |
| Release | At the release cut-off, and after the graph load | The release graph set | All, plus the query pack | Prove the release |

```mermaid
sequenceDiagram
  autonumber
  actor A as Author
  participant MP as Module pipeline
  participant RN as Test runner
  participant TK as Toolkit tools
  participant IP as Integration pipeline
  participant GL as Graph loader

  A->>MP: Pull request
  MP->>RN: Run tests, level module
  RN->>TK: Fast reasoner, SPARQL, SHACL, executables
  TK-->>RN: Actual results
  RN-->>MP: Report with differences
  MP-->>A: Pass or fail with differences
  A->>IP: Merge after owner approval
  IP->>RN: Run tests, level integration (merged graph, full reasoner)
  RN->>TK: Full reasoner, OWL 2 RL projection
  RN-->>IP: Report, including inherited tests of every sub-domain
  IP->>GL: Release candidate set
  GL->>RN: Run tests, level release (query pack on the loaded graph)
  RN-->>GL: Report
```

**REQ-TEST-16.** A blocking test failure at any level SHALL stop the pipeline at that level. An advisory failure SHALL create a work item for the owner.

**REQ-TEST-17.** The module level SHALL NOT run tests with `reasoning: rl`. Those tests SHALL run at the integration level. The module level SHALL run `reasoning: full` only under the conditions of Section 11, inside the time budget of P-20.

**Time budgets.** Each level has a time budget that the platform lead sets (P-20). A test that exceeds its timeout SHALL fail, not hang. Until P-20 is decided, the levels have no time budget of their own, and the time limit of the job that runs the pipeline applies, if any (REQ-CFG-5).

## 11. Reasoning profiles

| Profile | Value of `reasoning` | Reasoner | Used at | Use for |
|---|---|---|---|---|
| None | `none` | No reasoner | All levels | Structure tests and tests on asserted data |
| Fast | `fast` | A fast reasoner for the OWL 2 EL profile (an ELK-class reasoner) | Module level and above | Class hierarchy, type inference, quick consistency |
| Full | `full` | A complete OWL 2 DL reasoner with explanations | Integration level and above. Module level under the rules below. | Consistency, unsatisfiable classes, full entailment, disjointness |
| RL | `rl` | The OWL 2 RL runtime projection and its rule engine | Integration level and above | Behavior that the runtime sees (V-14) |

The table fixes the behavior. The template uses ELK for the fast profile, HermiT for the full profile, and `owlrl` for the RL profile (Governance and Tooling Design Specification Table 25-2, D-43). An enterprise can replace a reasoner only through an override with an ODR (Q-T2).

**Rules**

1. The fast profile uses an OWL 2 EL reasoner. It is complete only when the EL closure is in OWL 2 EL. Outside OWL 2 EL it ignores the axioms that it does not support. It never derives a false fact from the axioms that it uses. So a fact that it finds is a correct entailment, but a fact that it does not find is not proof of absence.
2. Before the runner runs a `fast` test, it SHALL test whether the EL closure is in OWL 2 EL, and record the result. The test leaves out data property ranges and literal datatypes (Ontology Design Specification REQ-PROF-1).
3. **Positive claims** (`cq`, `entail`): a `fast` test that passes gives `pass`. When it fails, and the full closure has axioms that the EL reasoner did not use (characteristics parts, or main parts outside OWL 2 EL), the runner SHALL run the test again with the full profile on the full closure. The full result is the result of the test. The report records both runs.
4. **Absence claims** (`not-entail`, `cq-empty`, `verify` with a reasoner, and `consistency` that expects `consistent`): when the EL closure is in OWL 2 EL, `fast` is allowed at module level. It proves the claim for the EL closure. When the EL closure is outside OWL 2 EL, the test SHALL use the full profile. A `fast` absence test on an EL closure outside OWL 2 EL gives `error`. At integration level, the runner SHALL run every absence test again with the full profile on the full closure, so that a characteristic cannot hide a wrong result.
5. The runner SHALL record the profile and the reasoner version in the report.
6. V-13 at the module level SHALL use the fast profile on the EL closure when the EL closure is in OWL 2 EL, and the full profile on the full closure when it is not. Consistency is an absence claim (rule 4). V-13 at the enterprise level SHALL use the full profile. The time budget of a module-level full run is P-20.
7. A test of the runtime behavior SHALL use `rl`. A `full` result does not prove the `rl` result.
8. The OWL 2 profile split keeps the main parts of the core, the RTV, and most Entity Schemas in OWL 2 EL (Ontology Design Specification Section 9.3). The fast profile is then complete for the EL closure of most modules. The platform team MAY also select one reasoner that covers OWL 2 EL and OWL 2 RL for the fast profile (Q19). The rules above do not change.

## 12. Test data

**REQ-TEST-18.** All test data SHALL be synthetic. It SHALL NOT include client data, account numbers, names of real persons, or secrets. The pattern scan of check GL-15 scans test data in the module pipeline and in the graph load.

**Data organization**

| Data set | Owner | Content |
|---|---|---|
| Fixture data | Platform team | The reference fixture of the template (Ontology Design Specification Section 18): parties and service agreements. A domain pack adds its own fixture, for example the financial-services household with accounts and holdings. Shared by all modules. Its modules have `test_only: true` and IRIs in the reserved test namespace (D-23). |
| Module data | Module owner | Small data sets that add facts for the tests of one module |
| Negative data | Module owner | Samples that SHALL fail a shape or give an inconsistency |
| Recorded responses | Data provider | Sample responses of a provider tool, with synthetic values only (Q-T3). Check V-40 uses them. |
| Recorded tool definitions | Data provider | The MCP `tools/list` entry or the OpenAPI operation of each tool. Check V-26 and the `tool` digest test use them. |

**Rules**

1. Data sets are small. A test names the data sets that it needs.
2. A module may import fixture data. It SHALL NOT change it. It adds facts in its own data set.
3. A sub-domain test can add facts. It SHALL NOT remove facts that an inherited test needs (Section 9).
4. Test data uses IRIs in the reserved test namespace `{base}test/` (Ontology Design Specification REQ-NS-5). It does not use production instance IRIs (placeholder PH-10). Check V-39 keeps test IRIs out of releases.
5. The runner hashes every data set. The report lists the hashes.

## 13. Reports

The runner writes machine-readable and readable reports to `build/test-reports/`.

| Output | Format | Used by |
|---|---|---|
| Result list | JSON, one record for each test | The documentation portal, the registry |
| Continuous integration report | JUnit XML | The pipeline |
| Summary | Markdown, added to the pull request as a comment | Authors and reviewers |
| Coverage report | JSON and Markdown | Governance reviews |

**A result record has these fields:** test ID, module and version, kind, level, status (`pass`, `fail`, `error`, `skipped`, `quarantined`), duration, reasoning profile and reasoner version, data hashes, runner version, toolkit image version, and the difference for a failed test.

**REQ-TEST-19.** An `error` (the test could not run) SHALL be reported differently from a `fail` (the result differs). Both SHALL block when the test is blocking.

**REQ-TEST-20.** The registry SHALL store the latest result of each blocking test for each module version. The documentation portal SHALL show it on the page of each module and term.

Test results are governance metadata. They stay in the registry. They do not load into the knowledge graph.

---

# Part E – Quality gates and change control

## 14. Coverage and quality gates

**New checks**

| ID | Check | Scope | Method | Severity | Blocks release |
|---|---|---|---|---|---|
| V-32 | Test manifest valid: every entry has the required fields, every file is listed, no placeholder (`{{`) remains in an active test | Module | Manifest schema and file scan | High | Yes |
| V-33 | Test coverage: each published term, rule type, hint type, tool descriptor, mapping, and profile is used by at least one passing test. The ratio meets P-19. | Module and enterprise | IRI scan of passing test queries, shapes, and data | High | Yes |
| V-34 | Inherited tests pass: every inheritable parent test passes against each sub-domain closure | Module and enterprise | Test runner (Section 9) | High | Yes |
| V-35 | Negative-test presence: each cardinality, disjointness, constraint rule, rule type, and tool descriptor has a negative test (`shape` invalid sample, `cq-empty`, `not-entail`, negative `consistency`, error-response `mapping`) | Module | Axiom and descriptor scan against the manifest | Medium | No |

V-17 (competency questions), V-10 (rule tests), and V-31 (route tests) keep their meaning. They now use the format of this document.

**Coverage rules**

1. A term is **covered** when its IRI appears in the query pattern, shape target, or inputs of a test that passed in the latest run, at the module level or above.
2. Coverage is counted for the published terms of the module only, not for imported terms.
3. The coverage ratio, the list of uncovered terms, and the trend go in the coverage report.
4. The thresholds are parameter P-19. The council sets them after a baseline period. This document sets no number.

**REQ-TEST-21.** A module SHALL NOT reach Release maturity when V-32, V-33, or V-34 fails (Governance and Tooling Design Specification, V-24).

**REQ-TEST-22.** Each competency question SHALL link to a business question or a requirement (`source`). A failing test SHALL show its `claim` and `source` in the report, so that the owner sees what the test protects.

**Optional: restriction mutation check (advisory).** The runner MAY remove one axiom at a time from a copy of a module and run the tests. If no test fails, the axiom has no effective test. This check is slow and advisory. Run it on a schedule, not on each pull request. It is a later improvement and not part of WP-G14.

## 15. Change control for tests

Tests protect meaning, so a change to a test needs the same care as a change to the module.

| Change | Rule |
|---|---|
| Add a test | The module owner approves. The new test passes on the current module. |
| Change a query or a data set | The module owner approves. The report lists the changed hashes. |
| Change an expected result | The module owner approves. The pull request shows the difference as a comment (REQ-TEST-23). The change SHALL include a reason. |
| Retire a test | The module owner approves and records the reason. The ID stays reserved. |
| Remove a test | Not allowed. Retire it (`status: retired`). |
| Change an inherited test in a sub-domain | Not allowed (Section 9). |
| Quarantine a test | The owner records the reason and an expiry date (REQ-TEST-8). |

**REQ-TEST-23.** A pull request that changes an expected result SHALL have the owner of the module as an approver. The pipeline SHALL show the old and new expected results in the pull request. Generated CODEOWNERS rules SHALL cover `tests/**`.

**REQ-TEST-24.** The author of a failing change SHALL NOT approve a change to the failing test. A second approver from the module owner group is required.

**REQ-TEST-25.** The semantic diff of Section 12.3 of the Governance and Tooling Design Specification SHALL list the tests that a change affects, so that reviewers see which tests protect the changed terms.

## 16. Generated starter tests

Generators create starter tests for repeated structure. They save time. They do not know the intended meaning, so owners complete them.

| Source | Starter test | What the owner adds |
|---|---|---|
| A CRV rule type | `shape` with a valid and an invalid sample from the template | Realistic values for the sample |
| A business rule instance | `rule` skeleton with the inputs of the operand scopes | Inputs and expected outputs for the test cases (P-10) |
| A hint instance | `route` skeleton with the cues | Test questions and unwanted items |
| A tool descriptor | `tool` test for input order and `mapping` skeleton | Recorded sample responses and expected triples |
| A cardinality or disjointness axiom | `consistency` negative sample skeleton | A concrete violating sample |
| A published term | `cq` skeleton that lists the term | A business question and the expected answer |
| A SKOS scheme | `taxonomy` tests | None. Complete as generated. |

**Rules**

**REQ-TEST-26.** Generated starter tests SHALL go to `tests/generated/`, with `status: starter` and placeholders (`{{expected}}`) where the owner must give values.

**REQ-TEST-27.** The owner SHALL move a starter test to `tests/` and set `status: active`, or delete it from `generated/`. V-32 fails when an active test has a placeholder.

**REQ-TEST-28.** Generators SHALL be deterministic and versioned like other generators (Governance and Tooling Design Specification, V-11). A generator SHALL NOT overwrite a test that an owner has edited.

---

# Part F – Implementation guide

## 17. Test runner design

The enterprise test runner is the program `onto-test`. It reads the manifests and calls the toolkit tools. It runs in the toolkit image (Governance and Tooling Design Specification, Section 11).

```mermaid
flowchart LR
  subgraph IN["Inputs"]
    MF["Manifests"]
    MOD["Module and imports<br/>(from registry)"]
    DAT["Test data"]
  end
  subgraph RUN["onto-test"]
    DISC["Discover tests<br/>and parent tests"]
    PLAN["Plan: level,<br/>reasoning profile"]
    CG["Build closure graph<br/>(cached by hash)"]
    EXE["Execute by kind"]
    CMP["Compare<br/>with expected"]
    REP["Write reports"]
  end
  subgraph TK["Toolkit tools"]
    SQ["SPARQL engine"]
    RS["Reasoners<br/>(fast, full, RL)"]
    SH["SHACL engine"]
    GN["Rule executables,<br/>mapping processor,<br/>retrieval runner"]
  end
  IN --> DISC --> PLAN --> CG --> EXE --> CMP --> REP
  EXE --- SQ
  EXE --- RS
  EXE --- SH
  EXE --- GN
  REP --> OUT["JUnit, JSON, Markdown,<br/>coverage report"]
  REP --> REG[("Registry")]
```

**Components**

| Component | Function |
|---|---|
| Discovery | Reads manifests. Adds inherited parent tests for sub-domains. Checks that files and entries match (REQ-TEST-6). |
| Planner | Selects tests by level. Groups tests by reasoning profile and data set so that each closure graph is built once. |
| Closure builder | Merges the module, imports, and data. Runs the reasoner. Caches the result by the hash of the inputs, the profile, and the reasoner version. |
| Executors | One for each kind of Table 4-1. Each calls the toolkit tool and returns an actual result. |
| Comparer | Applies the comparison rules of Section 7. Makes the readable difference. |
| Reporter | Writes the reports of Section 13. Sends results to the registry. |
| Coverage analyzer | Scans test queries, shapes, and inputs for IRIs. Computes V-33. |
| Scaffolder | Writes starter tests (Section 16). |

**Command-line interface**

| Command | Function |
|---|---|
| `onto-test run --module {path} --level module\|integration\|release [--kind {kind}] [--id {id}]` | Run tests |
| `onto-test list --module {path}` | List tests with status and level |
| `onto-test coverage --module {path}` | Show covered and uncovered terms |
| `onto-test accept --id {id}` | Write the actual result as the new expected result for review. It does not approve it. |
| `onto-test scaffold --module {path}` | Generate starter tests |
| `onto-test explain --id {id}` | For a `consistency` or failed `entail` test, show the reasoner explanation |

**Code location.** The runner library goes in `source/libs/testing/`. The command-line program goes in `source/apps/cli/onto-test/`. Test data for the framework goes in `source/tests/fixtures/` and the worked example in `source/examples/worked-example/`.

**REQ-TEST-29.** The runner SHALL be deterministic. The same input and the same tool versions SHALL give the same result.

**REQ-TEST-30.** The runner SHALL run locally and in the pipeline with the same pinned toolkit image (REQ-TK-1).

**REQ-TEST-31.** `onto-test accept` SHALL NOT change a manifest status or approve a change. It writes a file for review only.

**Failure handling**

| Failure | Action |
|---|---|
| Undecided parameter P-19 | Stop. Report the missing parameter (REQ-CFG-3). |
| Undecided parameter P-20 | Run without a time budget of the level. The time limit of the job that runs the pipeline applies, if any. Report that the budget is undecided (Governance and Tooling Specification REQ-CFG-5). |
| Parse error in a test file | Mark the test `error`. Report the file and line. |
| Reasoner timeout | Mark the test `error` with the timeout. Do not mark it `pass`. |
| Reasoner out of its profile | Mark the test `error` and ask the author to use `reasoning: full`. |
| Missing expected file | `error` |
| Toolkit tool unavailable | Stop the run. Do not report the tests as passed. |

## 18. Tests of the test framework

The test framework needs tests, so that a bug in the runner does not hide a bug in an ontology.

| # | Test | Expected result |
|---|---|---|
| T-TF-1 | Run a competency question on the fixture with the right expected result | `pass` |
| T-TF-2 | Change one row of the expected result | `fail` with a difference that shows the row |
| T-TF-3 | Run the same suite twice | The same results and the same hashes (REQ-TEST-29) |
| T-TF-4 | `entail` test with `reasoning: fast` on a closure outside OWL 2 EL, for a fact that only the full reasoner finds | The runner runs the test again with the full profile. Result `pass`. The report records both runs. |
| T-TF-5 | `not-entail` test with a data set that is not closed | The manifest check fails (REQ-TEST-3) |
| T-TF-6 | Sub-domain that breaks an inherited parent test | Pull request blocked (REQ-TEST-14) |
| T-TF-7 | Sub-domain with a council exception | The test is `quarantined` with an expiry date. Expired: the build fails. |
| T-TF-8 | Shape test where the invalid sample conforms | `fail` (the shape does not catch the error) |
| T-TF-9 | Negative `consistency` sample that is consistent | `fail` |
| T-TF-10 | File in `tests/` with no manifest entry | V-32 fails (REQ-TEST-6) |
| T-TF-11 | Active test with `{{expected}}` | V-32 fails (REQ-TEST-27) |
| T-TF-12 | Remove an axiom that the fixture tests cover | At least one test fails |
| T-TF-13 | Add an uncovered published term | V-33 reports it |
| T-TF-14 | Test data with a client-data pattern | GL-15 fails (REQ-TEST-18) |
| T-TF-15 | Change an expected result in a pull request | The pull request shows the difference and needs the owner (REQ-TEST-23) |
| T-TF-16 | Mapping test on an error-response sample | `pass` when the mapping returns the expected error handling |
| T-TF-17 | `not-entail` test with `reasoning: fast` on a closure outside OWL 2 EL | `error` (Section 11, rule 4) |
| T-TF-18 | Release candidate that contains a fixture module | V-39 fails |
| T-TF-19 | Expected CSV cell with a prefixed name | V-32 fails (Section 7) |
| T-TF-20 | `tool` digest test with a changed recorded definition | `pass` when no call is planned and a context gap is recorded |
| T-TF-21 | `entail` test with `reasoning: fast` for a triple that only an inverse property in a characteristics part gives | The runner runs the test again with the full profile on the full closure. Result `pass`. |
| T-TF-22 | `not-entail` test with `reasoning: fast` that passes on the EL closure and fails on the full closure | `pass` at module level; `fail` at integration level (Section 11, rule 4) |
| T-TF-23 | `consistency` test with `reasoning: full` on a module with `xsd:date` ranges and literals | `pass`. The reasoner does not stop on the datatype (REQ-DT-3). |

## 19. Work package WP-G14

This work package belongs to the Governance and Tooling Design Specification, Section 22.

### WP-G14 Test framework

| Item | Content |
|---|---|
| Depends on | WP-G3; WP-G5 for the `rule` executor |
| Inputs | This document; Governance and Tooling Design Specification Sections 11 and 12; Ontology Design Specification Sections 18 and 22 |
| Steps | 1. Create the manifest schema and the V-32 check. 2. Build discovery, the planner, and the closure builder. 3. Build the executors for `cq`, `cq-empty`, `verify`, `entail`, `not-entail`, `consistency`, and `shape`. 4. Build the comparer and the reporters. 5. Build inherited test collection (V-34). 6. Build the executors for `route`, `profile`, `mapping`, `tool`, and `taxonomy`. Build the `rule` executor after WP-G5: it runs the generated rule artifacts (Ontology Design Specification Appendices H.2 and H.3). Build Phase 0 builds the static `tool` executor (call order, variant selection, digest) first, because the fixture needs it. 7. Build the coverage analyzer (V-33) and V-35. 8. Build the scaffolder. 9. Write the tests of Section 18. 10. Add tests to the worked example fixture. |
| Outputs | `onto-test`, the manifest schema, the reports, and the checks V-32 to V-35 |
| Acceptance | All tests of Section 18 pass. The reference fixture has tests for each kind of Table 4-1. The module pipeline runs the tests of a changed module and the inherited tests of a changed sub-domain. |

**Build order.** WP-G14 starts after WP-G3. WP-G4 (the tool, hint, and formula checks) and WP-G6 (the integration pipeline) use the runner. Steps 1 to 5 SHOULD finish before WP-O2 (canonical ontologies), so that module owners can write tests when they write terms. Steps 6 to 8 follow when their module types exist.

**Rollout guidance for owners.** Write the competency questions before you model a term. A competency question says what the term SHALL answer. When it passes, the term is done. This order is called test-driven ontology development.

## 20. Open questions and parameters

The [decision register](./decisions.md) holds the questions Q-T1 to Q-T5 with their answers, and the parameters that this document uses: P-10 (minimum test cases for each rule type), P-19 (coverage thresholds), and P-20 (test time budgets).

## 21. References

1. Grüninger, M., and Fox, M., *Methodology for the Design and Evaluation of Ontologies* (1995). The origin of competency questions.
2. Vrandečić, D., and Gangemi, A., *Unit Tests for Ontologies* (2006). The idea of test queries for ontologies.
3. ROBOT, `verify` and `report` commands. https://robot.obolibrary.org/verify and https://robot.obolibrary.org/report. A violation query is a SPARQL SELECT. Any result is a failure.
4. W3C, *SHACL*. https://www.w3.org/TR/shacl/
5. W3C, *OWL 2 Profiles*. https://www.w3.org/TR/owl2-profiles/
6. W3C, *SPARQL 1.1 Query Language*. https://www.w3.org/TR/sparql11-query/
7. Kontokostas, D., et al., *RDFUnit* (test-driven quality of RDF data). https://github.com/AKSW/RDFUnit
8. Matentzoglu, N., et al., *Ontology Development Kit* (2022). https://arxiv.org/pdf/2207.02056
9. Governance and Tooling Design Specification (companion).
10. Ontology Design Specification (companion).

---

# Appendix A. Test manifest template

```yaml
# {module}/tests/manifest.yaml
version: "1.0.0"
module:
  iri: "{module-iri}"
  version: "{module-version}"
  prefix: "{prefix}"
parents:                      # sub-domains only. The registry checks the list.
  - iri: "{parent-iri}"
    version: "{parent-version}"
tests:
  - id: TC-{prefix}-cq-001
    kind: cq
    claim: "A joint account has at least two account holders."
    source: "BQ-{id}"                       # business question or requirement
    module: "{module-iri}"
    level: module
    reasoning: fast
    data: [data/household.ttl]
    data_closed: true
    query: cq/joint-accounts.rq
    expected: cq/joint-accounts.expected.csv
    compare: set
    inheritable: true
    severity: blocking
    owner: "{owner-group}"
    status: active

  - id: TC-{prefix}-cq-002
    kind: cq-empty
    claim: "An account with one holder is not a joint account."
    source: "BQ-{id}"
    module: "{module-iri}"
    level: module
    reasoning: full          # an absence claim; use fast only when the closure is in OWL 2 EL (Section 11, rule 4)
    data: [data/single-holder.ttl]
    data_closed: true
    query: cq/joint-accounts.rq
    expected: cq/joint-accounts-empty.expected.csv
    compare: set
    inheritable: true
    severity: blocking
    owner: "{owner-group}"
    status: active

  - id: TC-{prefix}-consistency-001
    kind: consistency
    claim: "A person cannot be an individual and an organization."
    source: "{requirement}"
    module: "{module-iri}"
    level: integration
    reasoning: full
    data: [consistency/person-and-org.ttl]
    expected: consistency/person-and-org.expected.yaml    # outcome: inconsistent
    inheritable: true
    severity: blocking
    owner: "{owner-group}"
    status: active
```

# Appendix B. Example tests

The names of classes and properties below are illustrative. They do not set the content of any domain. `{base}` is the enterprise base IRI (PH-01, undecided).

**B.1 Competency question** (`cq`)

```sparql
PREFIX ex: <{base}dom/{domain}/{prefix}/>
SELECT ?account (COUNT(?holder) AS ?holders)
WHERE { ?account a ex:Account ; ex:hasHolder ?holder }
GROUP BY ?account
HAVING (COUNT(?holder) > 1)
```

Expected (`joint-accounts.expected.csv`):

```text
account,holders
<{base}test/acct-1>,"2"^^<http://www.w3.org/2001/XMLSchema#integer>
```

**B.2 Violation query** (`verify`)

A violation query returns the rows that break a rule. An empty result passes.

```sparql
PREFIX ex: <{base}dom/{domain}/{prefix}/>
SELECT ?account
WHERE {
  ?account a ex:Account .
  FILTER NOT EXISTS { ?account ex:hasHolder ?h }
}
```

This test needs `data_closed: true` (REQ-TEST-3).

**B.3 Entailment and non-entailment** (`entail`, `not-entail`)

```sparql
# entail: a joint account is an account (needs the closure graph)
PREFIX ex: <{base}dom/{domain}/{prefix}/>
ASK { ex:JointAccount rdfs:subClassOf ex:Account }
```

```sparql
# not-entail: a joint account is not a trust account
PREFIX ex: <{base}dom/{domain}/{prefix}/>
ASK { ex:JointAccount rdfs:subClassOf ex:TrustAccount }
```

The first expected result is `true`. The second is `false`.

**B.4 Shape test** (`shape`)

`valid.ttl` SHALL conform. `invalid.ttl` SHALL give the violations that `invalid.expected.ttl` lists, for example one `sh:MinCountConstraintComponent` result on the property that the shape requires.

**B.5 Route test** (`route`)

```yaml
question: "What is my holding period for this fund?"
expect_retrieved:
  - "{hint-iri}"
  - "{property-iri}"
expect_not_retrieved:
  - "{unrelated-hint-iri}"
```

**B.6 Mapping test** (`mapping`)

```text
samples/{tool}/ok.json           recorded response (synthetic)
samples/{tool}/ok.expected.ttl   the triples that the payload mapping SHALL produce
samples/{tool}/error.json        recorded error response
samples/{tool}/error.expected.ttl  the expected handling
```

**B.7 Profile test** (`profile`)

```yaml
intent: "{intent-concept-iri}"
expect:
  view: "{product-view-iri}"
  ontology_terms: ["{term-iri}"]
  subdomain_scopes: ["{scope-iri}"]
  tools: ["{tool-descriptor-iri}"]
  rules: ["{rule-iri}"]
```
