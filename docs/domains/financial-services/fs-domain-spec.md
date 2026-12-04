# Financial Services Domain Pack Specification

## Phase 0 domain pack for financial services: foundation and industry ontologies, core extension, candidate domains, baseline rule types, and worked example

| Item | Value |
|---|---|
| Document | Financial Services Domain Pack Specification |
| Version | 4.2 |
| Status | Draft for review |
| Scope | The financial-services content that the distribution ships for an enterprise Phase 0: the decisions that the pack makes, the foundation and industry ontologies, the core extension, the candidate domains, the baseline rule types and hints, and the worked example |
| Framework documents | [Ontology Design Specification](../../ontology-design-spec.md) v4.1; [Governance and Tooling Design Specification](../../governance-tooling-design-spec.md) v4.1; [Test Design Specification](../../test-design-spec.md); [Decision register](../../decisions.md); [Adopter phase guide](../../adopter-phase-guide.md) |
| Pack documents | [Phase 0 build](./phase-0-build.md); [pack decisions](./decisions.yaml) |
| Replaces | The financial-services content of version 3.2: Ontology Design Specification Sections 7.2 (part), 8, 15.2, 18, and the worked-example manifests of Appendix E; Governance and Tooling Specification Sections 20.6 (part) and 25 |
| Writing standard | ASD-STE100 Simplified Technical English |

---

## Table of contents

  - [How to use this document](#how-to-use-this-document)
- [1. Purpose and scope](#1-purpose-and-scope)
- [2. Decisions made by this pack](#2-decisions-made-by-this-pack)
- [3. Foundation and industry ontologies: OMG Commons and FIBO](#3-foundation-and-industry-ontologies-omg-commons-and-fibo)
  - [3.1 Three modes of use](#31-three-modes-of-use)
  - [3.2 Adopted patterns](#32-adopted-patterns)
  - [3.3 The party-in-role pattern in financial services](#33-the-party-in-role-pattern-in-financial-services)
  - [3.4 Known modeling differences with FIBO](#34-known-modeling-differences-with-fibo)
  - [3.5 External standards intake](#35-external-standards-intake)
- [4. Financial services core extension](#4-financial-services-core-extension)
- [5. Candidate domain register](#5-candidate-domain-register)
- [6. Baseline rule types, hint types, and samples](#6-baseline-rule-types-hint-types-and-samples)
- [7. Lineage for risk and regulatory reporting](#7-lineage-for-risk-and-regulatory-reporting)
- [8. Runtime design notes](#8-runtime-design-notes)
  - [8.1 Runtime design (PD v2.2)](#81-runtime-design-pd-v22)
  - [8.2 MVP backlog](#82-mvp-backlog)
- [9. Worked example: household wealth planning](#9-worked-example-household-wealth-planning)
  - [9.1 Source and purpose](#91-source-and-purpose)
  - [9.2 Target structure](#92-target-structure)
  - [9.3 Term mapping](#93-term-mapping)
  - [9.4 Entity Schema excerpts](#94-entity-schema-excerpts)
  - [9.5 Provider binding module: tool descriptors](#95-provider-binding-module-tool-descriptors)
  - [9.6 Business rules](#96-business-rules)
  - [9.7 Reasoning hints and the question slot](#97-reasoning-hints-and-the-question-slot)
  - [9.8 Walkthrough: one question](#98-walkthrough-one-question)
  - [9.9 Changes from the demonstration](#99-changes-from-the-demonstration)
- [Appendix A. Worked-example module manifests](#appendix-a-worked-example-module-manifests)

---

### How to use this document

The framework documents are domain-neutral. This pack fills the domain-specific parts for financial services. Read the framework first. Then use this pack with the [Phase 0 build](./phase-0-build.md).

| Convention | Meaning |
|---|---|
| `REQ-FIBO-n`, `REQ-FSCORE-n` | Requirements of this pack. The framework requirements (`REQ-xxx-n`) also apply. |
| Worked example | Content from the household wealth-planning demonstration, in the enterprise structure (Section 9). It shows the patterns. It is not approved enterprise content. It is the reference fixture of the Phase 0 build. |
| Sample | A rule instance or value that shows a pattern. The enterprise replaces it. A sample is never released (`test_only: true`). |

---

## 1. Purpose and scope

The distribution ships the framework, the bootstrap-build template, and domain packs. A domain pack makes the domain-specific decisions of an enterprise Phase 0 for one industry, so that an enterprise in that industry starts with a working foundation. This pack is for financial services: wealth management, portfolio management, brokerage, workplace services, and transactions.

The pack gives:

- the foundation and industry ontologies, and how the enterprise uses them (Section 3);
- the financial-services core extension module (Section 4);
- the candidate domain register (Section 5);
- the baseline rule types and hint types, with samples (Section 6);
- the lineage requirement for risk and regulatory reporting (Section 7);
- the notes for the financial-services runtime design (Section 8);
- the worked example, which is the reference fixture of the Phase 0 build (Section 9).

The pack does not decide enterprise-specific values: the base IRI, the owners, the confirmed FIBO and Commons releases (the pack names tested releases as the default of PH-02, REQ-FIBO-6), the source systems, and the other Phase 0 records of the [decision register](../../decisions.md). The [Phase 0 build](./phase-0-build.md) lists them. Phase 1 and later phases are specific to each enterprise. They are not part of the pack.

## 2. Decisions made by this pack

The pack makes these decisions for an enterprise that selects it (Q29). [`decisions.yaml`](./decisions.yaml) holds the same outcomes in machine-readable form. At instantiation, `onto-gov init --pack financial-services` copies them into the enterprise decision file (`governance/decisions.yaml`). The enterprise files an ODR for each one.

**Table 2-1. Pack decisions**

| Decision | Outcome | Specified in |
|---|---|---|
| Q27 Foundation ontology | OMG Commons Ontology Library, through EXTRACT, ADOPT, and ALIGN | Section 3 |
| Q28 Industry reference ontologies | FIBO, ontologies with Release maturity only, from one pinned FIBO Production release (the release is PH-02) | Section 3 |
| Q30 Core extension | Module `corefs`, with the classes of Table 4-1 | Section 4 |
| Q9 Candidate domains | The candidate domains and canonical ontologies of Table 5-1 | Section 5 |
| Q-O8 Monetary attributes | A decimal literal with `ent:unit`. A `corefs:MonetaryAmount` node only when one subject has amounts in more than one currency. | Section 4 |
| Q31 Baseline rule types | The rule types and hint types of Section 6, with Provisional maturity. Rule instances with values are samples. | Section 6 |
| Lineage | REQ-LIN-1 applies with the BCBS 239 principles when Q18 is yes | Section 7 |

## 3. Foundation and industry ontologies: OMG Commons and FIBO

### 3.1 Three modes of use

This pack decides the foundation and industry layers of Ontology Design Specification Section 8 for financial services. The industry reference ontology is FIBO. The foundation ontology is the OMG Commons Ontology Library, which FIBO also uses for domain-independent concepts (decisions Q27 and Q28, Section 2). The enterprise uses these standards in three modes.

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

**Table 3-1. Modes**

| Mode | What it does | Where the axioms are | Who owns it |
|---|---|---|---|
| EXTRACT | Copies the needed FIBO and Commons terms, with their definitions and the axioms between them, into a versioned extraction module. | Extraction module | Standards governance team |
| ADOPT | Makes an enterprise core class or property a specialization of a FIBO or Commons term. The core or the core extension (Section 4) is then committed to the meaning of that term. | Enterprise core | Standards governance team |
| ALIGN | States the relationship between a domain term and a FIBO term (exact, close, broader, narrower, related) without a logical commitment in the domain module. | Alignment module | Standards governance team, with the domain steward |

**REQ-FIBO-1.** The enterprise SHALL use only FIBO ontologies with Release maturity, from a pinned FIBO Production release `{{PH-02}}`.

**REQ-FIBO-6.** The pack SHALL name the FIBO Production release and the OMG Commons release that its fixture was tested with, each with a URL and a SHA-256 checksum, in the `external_releases` list of its decision file (Governance and Tooling Specification Appendix H.7, REQ-LIC-3). `onto-gov init` gets these releases into `vendor/`. They are the default of PH-02. The enterprise confirms or replaces them in Phase 0, Stage 3.

**REQ-FIBO-2.** The enterprise SHALL NOT import all of FIBO. Extraction modules hold only the terms that the core or an alignment uses.

**REQ-FIBO-3.** Domain and sub-domain modules SHALL use core and RTV IRIs. FIBO and Commons IRIs appear only in extraction modules, in the core (for ADOPT axioms), and in alignment modules. This insulates domains from changes in FIBO.

**REQ-FIBO-4.** Every adopted or aligned FIBO or Commons IRI SHALL be verified against the pinned release before use `{{PH-03}}`. The IRIs in this pack are illustrative and come from the worked example.

**REQ-FIBO-5.** An ADOPT axiom SHALL NOT make a core class unsatisfiable or change the meaning of the FIBO term. The reasoner check runs on the core with its extraction modules.

### 3.2 Adopted patterns

**Table 3-2. Adopted FIBO and Commons patterns.** Verify each IRI with `{{PH-03}}`.

| Pattern | Enterprise term | FIBO or Commons term (illustrative) | Mode |
|---|---|---|---|
| Person | `core:Person` | `fibo-fnd-aap-ppl:Person` | ADOPT |
| Person name | `core:hasPersonName` | `fibo-fnd-aap-ppl:hasPersonName` | ADOPT |
| Organization | `core:Organization` | `fibo-fnd-org-fm:FormalOrganization` | ADOPT |
| Role | `core:PartyInRole` | `cmns-rlcmp:Role` | ADOPT |
| Role player | `rt:isPlayedBy` | `cmns-rlcmp:isPlayedBy` | ALIGN (equivalent property) |
| Agreement | `core:Agreement` | `fibo-fnd-agr-agr:Agreement` | ADOPT |
| Account | `corefs:Account` | `fibo-fbc-pas-caa:Account` | ADOPT |
| Account holder | `corefs:AccountHolder` | `fibo-fbc-pas-caa:AccountHolder` | ADOPT |
| Monetary amount | `corefs:MonetaryAmount` | `fibo-fnd-acc-cur:MonetaryAmount` | ADOPT |
| Identifier | `core:Identifier` | `cmns-id:Identifier` | ADOPT |
| Investment account | `acct:InvestmentAccount` | `fibo-fbc-pas-caa:InvestmentAccount` | ALIGN |
| Customer account holder | `acct:CustomerAccountHolder` | `fibo-fbc-pas-caa:CustomerAccountHolder` | ALIGN |
| Primary and secondary holder | `acct:hasPrimaryAccountHolder`, `acct:hasSecondaryAccountHolder` | `fibo-fbc-pas-caa:hasPrimaryAccountHolder`, `fibo-fbc-pas-caa:hasSecondaryAccountHolder` | ALIGN |

### 3.3 The party-in-role pattern in financial services

Ontology Design Specification Section 8.4 defines the party-in-role pattern. This section shows how the pack adopts it from FIBO and Commons. A person or organization is a party. A client, account holder, household member, plan participant, beneficiary, or advisor is a role that a party plays in a context. Do not make a subclass of `core:Person` for a role.

```mermaid
classDiagram
  class cmns_rlcmp_Role["cmns-rlcmp:Role"]
  class fibo_Person["fibo-fnd-aap-ppl:Person"]
  class core_PartyInRole["core:PartyInRole"]
  class core_Person["core:Person"]
  class corefs_Household["corefs:Household"]
  class corefs_Account["corefs:Account"]
  class corefs_AccountHolder["corefs:AccountHolder"]
  class hh_HouseholdRole["hh:HouseholdRole"]
  class acct_CustomerAccountHolder["acct:CustomerAccountHolder"]

  cmns_rlcmp_Role <|-- core_PartyInRole : ADOPT
  fibo_Person <|-- core_Person : ADOPT
  core_PartyInRole <|-- corefs_AccountHolder
  core_PartyInRole <|-- hh_HouseholdRole
  corefs_AccountHolder <|-- acct_CustomerAccountHolder
  core_PartyInRole --> core_Person : rt isPlayedBy
  hh_HouseholdRole --> corefs_Household : hh roleAppliesWithinHousehold
  acct_CustomerAccountHolder --> corefs_Account : acct appliesToAccount
```

Rules of the pattern:

1. A role individual is played by exactly one party (`rt:isPlayedBy`).
2. A role individual has a context: the household, account, plan, or agreement in which it applies.
3. Authority does not follow from a role unless a rule states it. For example, a wealth-planning lead does not have trading authority because of that role.
4. To find the person who plays a role, an agent follows `rt:isPlayedBy`. The worked example has an expansion hint for this (Section 9.7).

### 3.4 Known modeling differences with FIBO

Record each difference between an enterprise term and FIBO in the alignment module, with a scope note. The worked example has one:

| Topic | FIBO | Enterprise choice | Reason |
|---|---|---|---|
| Date of birth | `fibo-fnd-aap-ppl:hasDateOfBirth` refers to a date-of-birth individual | `core:dateOfBirth` is a literal of type `xsd:date` | Formulas need a literal operand. The alignment module records the difference. |

### 3.5 External standards intake

The standards governance team runs an intake for each new FIBO Production release and Commons release. The Governance and Tooling Specification defines the intake workflow. The intake updates the extraction modules and alignment modules. It does not change domain modules directly (REQ-FIBO-3). Ontology Design Specification Section 8.6 gives the general intake rules.


## 4. Financial services core extension

The framework core is domain-neutral (Ontology Design Specification Section 7). This pack adds one core extension module, `corefs` (REQ-CORE-4). Every financial-services domain can use it.

| Item | Value |
|---|---|
| Module IRI | `{base}std/corefs/` |
| Prefix | `corefs:` |
| Owner | Standards governance team |
| Imports | `core`, `rtv`, and the FIBO and Commons extraction modules |

**Table 4-1. Core extension classes.** The definitions are placeholder `{{PH-08}}`. The standards governance team writes them.

| Area | Class | Neutral core parent | Adopted external pattern |
|---|---|---|---|
| Party | `corefs:Household` | `{{PH-08}}` | none |
| Agreement and account | `corefs:Account` | `core:Agreement` | FIBO clients and accounts |
| Agreement and account | `corefs:AccountHolder` | `core:PartyInRole` | FIBO clients and accounts |
| Product and instrument | `corefs:Instrument` | `core:Product` | FIBO financial instruments (to be confirmed by `{{PH-03}}`) |
| Product and instrument | `corefs:Asset`, `corefs:Position` | `{{PH-08}}` | FIBO financial instruments (to be confirmed by `{{PH-03}}`) |
| Money | `corefs:MonetaryAmount`, `corefs:Rate` | `core:Quantity` | FIBO currency amount |
| Money | `corefs:Currency` | `{{PH-08}}` | FIBO currency |

**REQ-FSCORE-1.** A household is a group of parties for planning and servicing. It is not a party in a role, an investor, or an account holder. (This statement comes from the worked example. The standards governance team confirms it as part of `{{PH-08}}`.)

**REQ-FSCORE-2.** A monetary or quantity attribute SHALL be a decimal literal with a declared currency or unit (`ent:unit`) and an as-of time from its source. Use a `corefs:MonetaryAmount` node only when one subject has amounts in more than one currency (Q-O8).

**REQ-FSCORE-3.** Each class of Table 4-1 SHALL be a subclass of a neutral core class (REQ-CORE-1). The standards governance team chooses the parent where the table gives `{{PH-08}}`.

## 5. Candidate domain register

The domains and canonical ontologies below are **candidates**. Q9 accepted this candidate structure for financial services. The council confirms each row and names its owner (`{{PH-05}}`, `{{PH-06}}`). Teams SHALL NOT create a canonical ontology before its row is confirmed.

**Table 5-1. Candidate financial-services domains**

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

`fpl` Financial Planning comes from the worked example. Ontology Design Specification Section 15.2 gives the general rules for a domain register.


## 6. Baseline rule types, hint types, and samples

The pack ships the rule types and hint types of the worked example as a baseline for the financial-services domains (Q31). They are candidates with Provisional maturity. The owner of each domain confirms or changes them in Phase 1.

Rule instances carry values that depend on jurisdiction and time, for example tax thresholds and age offsets. The pack ships them only as samples, in the worked example, with `test_only: true`. An enterprise SHALL NOT release a sample rule instance. The business rule owner writes the real instance, with its authority and effective dates.

**Table 6-1. Baseline content**

| Content | Domain | What ships | Where |
|---|---|---|---|
| Tax rule types: taxable lot sale, holding days and term, Roth earnings and basis withdrawal, traditional pre-tax distribution, early distribution age and applicability | Tax (`taxr`) | Rule types and rule templates. Instances are samples. | Section 9.6, Table 9-2 |
| Planning rule types: goal shortfall, household net worth, funds-goal exclusivity | Financial Planning (`fplr`) | Rule types and rule templates. Instances are samples. | Section 9.6, Table 9-2 |
| Hint types: planning answer guideline, planning context gap, role-player expansion, planning fact summary, household seed, planning inference | Household Wealth Planning (`hwpr`) | Hint types. Hint instances are samples. | Section 9.7, Table 9-3 |
| Question slot: cash amount | Household Wealth Planning (`hwpr`) | Question slot type | Section 9.7 |
| Reference schemes: tax treatment, engagement model, holding term | Taxonomy hub | Scheme structure. Concepts are samples. | Section 9.2 |

## 7. Lineage for risk and regulatory reporting

Governance and Tooling Specification REQ-LIN-1 (Section 20.6) defines the lineage requirement for answers that feed risk or regulatory reporting. In financial services, the principles for effective risk data aggregation and risk reporting of the Basel Committee on Banking Supervision (BCBS 239) ask for this traceability. When the enterprise answers Q18 with yes, REQ-LIN-1 applies with the BCBS 239 principles as the authority. The runtime design adds the lineage fields to the audit record (Section 8.1).

## 8. Runtime design notes

### 8.1 Runtime design (PD v2.2)

The financial-services runtime design (PD v2.2) and its MVP backlog were written for the hypothetical enterprise of this pack. These changes align them with the framework. They come from Governance and Tooling Specification Section 25 of version 3.2. An enterprise that adopts this pack applies them to its own runtime platform.

| PD section | Current content | Required change |
|---|---|---|
| §2.1, §17.1 Ontology layers | Five-layer list | Refer to the Ontology Design Specification: standards layer, taxonomy hub, canonical and sub-domain ontologies, rule catalogs, provider binding modules. |
| §17.2 Enterprise taxonomy | One taxonomy | Taxonomy hub with one partitioning taxonomy, lens taxonomies, and reference schemes. |
| §12.5 Domain resolution | Resolve domain and sub-domain scope | Add product-domain views as consumer selections. Keep provider bindings scoped to approved sub-domain ontologies. |
| §12.3 Grounding, §12.5 Domain resolution | Labels from the pinned ontology | Add lens labels, retrieval cues, and disambiguation entries. Resolve sub-domain scope. |
| Query IR | Parameters from the question | Fill question slots by value kind and cue (Ontology Design Specification Section 10.5). |
| Merge of facts | Not defined | Keep the primary-source value of a system-of-record claim (REQ-TLV-11). Merge across sub-domains by Ontology Design Specification REQ-LOS-7 (Q26). |
| Tool call and payload alignment | Align the payload to the schema | Select the output variant of each candidate tool by request context before the call plan. Plan with the effective contract (D-26). Compare the live tool definition digest with `tlv:schemaDigest` before each call and fail closed on a mismatch (D-21). Do not put server-supplied tool text in the model context. Check each triple against the variant. Drop triples outside the variant and record a finding (Ontology Design Specification Sections 11.4, 11.6, 11.8, and 11.9). |
| §12.3 Grounding, intent | Intent from the question | Text and vector indexes give candidates only. Select an intent deterministically (P-23), otherwise CLARIFY. Audit the candidates and scores (Ontology Design Specification REQ-TAX-20). |
| OBQC | Ontology-based query check with repair | OBQC is a secondary control (D-22). Measure each check rule on recorded questions before it blocks (P-22). Record a baseline of plain retry without OBQC repair. |
| Entitlement | Policy evaluation | The runtime does not evaluate a `crv:PolicyRule` to grant access. The policy decision point decides (Ontology Design Specification REQ-CTX-11). |
| §12.8 Tool selection, §17.6 Tool descriptors | Descriptors bound to ontology terms | Use TLV tool descriptors and the working ABox procedure and decision table (Ontology Design Specification Sections 11.6 and 11.7). Order calls by input dependencies. |
| §10.2 Governed criterion | Rule-catalog lookup | Query the rule and hint catalog API by class, output, effective date, and jurisdiction (D-27). |
| §12.12 Rules, §12.13 Calculation, §20.2 Formula contract | DMN and formula contracts as bundle assets | Retrieve knowledge rules by retrieval routes. Execute business rules through their executables, with operand scopes and aggregation (D-28), in the order of their rule output dependencies (D-29). Record rule instance IRI, version, and artifact hash. |
| Answer composition | Evidence placeholders | Apply answer guidelines, fact summaries, and context gaps. Fill answer templates with evidence references. |
| OWL 2 RL engine input | Working ABox and projection as they are | Apply the datatype transformation of Ontology Design Specification REQ-DT-3 to the input of the RL engine. Keep the original datatypes in the working ABox and the answer. |
| §12.9, §12.14 SHACL | Shapes as bundle assets | Shapes are executables of constraint rules and provider profiles. They validate the working ABox. |
| §18.1 Release bundle | Bundle content list | Build the bundle from an enterprise release, including hint catalogs and tool descriptors. |
| §18.2 Change classes | C1 to C4 | Add the mapping of Governance and Tooling Specification Section 8.2. |
| Audit | Evidence and rule records | Add tool call provenance, the tool definition digest, the selected variant, and the working ABox evidence of each answer. When Q18 is yes, add the lineage fields of REQ-LIN-1 (Section 7). |
| Feedback | Clarification signals | Add the signals of Governance and Tooling Specification Section 20.2. |
| Appendix D Glossary | none | Add CRV, RTV, TLV, knowledge rule, business rule, reasoning hint, working ABox, provider binding module. |

PD v2.2 and the MVP backlog still contain availability and latency figures and a delivery timeline that are not committed. That iteration replaces them with parameters.

### 8.2 MVP backlog

| Story | Change |
|---|---|
| MVP-061 MVP ontology slice | Split into canonical Entity Schemas and Rule Schemas for the first domains. |
| MVP-062 Taxonomy | Taxonomy hub v1 with the partitioning taxonomy and the first reference schemes. |
| MVP-063 SHACL shapes | Constraint rule instances with generated SHACL. |
| MVP-064 Systems of record and tool descriptors | Store product- or service-specific TLV bindings under product-domain folders. Link each binding to approved sub-domain terms and record system-of-record claims for that scope. |
| MVP-069 Formula contracts | Derivation rule instances with operand scopes and generated formula contracts. |
| MVP-070 Concentration rule | Decision rule instance with generated DMN. |
| MVP-032 Bundle CI | Module pipeline with the checks of WP-G3, then V-25 to V-31 and V-40. |
| MVP-114, MVP-115 Rule and formula engines | Read executables from the rule catalog view. Record rule instance metadata in the audit. |
| New: Standards layer v1 | Core, RTV, CRV 1.2, TLV 1.2, `ent`. |
| New: Working ABox builder | Ontology Design Specification Section 11.6 in the runtime. |
| New: Retrieval test runner | V-31 and the runtime retrieval step share one implementation. |
| New: Generators v1 | SHACL, formula contract, DMN. |
| New: Rule, hint, and tool catalog APIs v1 | Lookup by class, sub-domain, output, and effective date. |


## 9. Worked example: household wealth planning

### 9.1 Source and purpose

The household wealth-planning demonstration has three files:

| Demonstration file | Content |
|---|---|
| Domain schema | Household, roles, accounts, holdings, plan, goals, tax facts, and three data source tools (`CustomerProfile`, `WealthPlanning`, `AccountData`) |
| Rules schema | The rule vocabulary: knowledge rule kinds, formula operands, operand scopes, question slots, value kinds, retrieval routes |
| Rules instances | Policy rules, pipeline rules, answer guidelines, context gaps, an expansion rule, fact summaries, a question slot, and seven formulas |

This section expresses the demonstration in the enterprise structure. It shows each pattern of Parts B to E of the Ontology Design Specification with real content. The content is not approved enterprise content. The domain teams own the real content. Tax values come from the demonstration. They are examples, not enterprise rules.

**Test namespace.** The worked example is the test fixture of the financial-services Phase 0 build (Stage 5, `phase-0-build.md`). Its IRIs are in the reserved test namespace `https://onto.example/test/` (D-23, REQ-NS-5). Its module manifests have module prefixes that start with `t-` and have `test_only: true` (Appendix A). The prefix labels inside the Turtle examples (`hh`, `acct`, and others) are local to each file and are not registered prefixes. The checks V-39 and GL-17 stop fixture content from entering a release.

### 9.2 Target structure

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

### 9.3 Term mapping

**Table 9-1. Where each demonstration term goes**

| Demonstration term | Enterprise term | Module | Change and reason |
|---|---|---|---|
| `Household` | `corefs:Household` | core | Core concept, used by many domains |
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
| `InvestmentEngagementModel` and its three subclasses | concepts in the engagement model reference scheme; property `acct:hasEngagementModel` | hub, acct | The demonstration says it is a classification, not a type. Pattern: classification (Ontology Design Specification Section 13.1). |
| `TaxBucket` and its three individuals | concepts in the tax treatment reference scheme; property `acct:hasTaxTreatment` | hub, acct | Classification pattern |
| `accountCategory` (account registration) | `acct:hasRegistrationType` to a reference scheme | acct, hub | Classification pattern |
| `institutionName`, `balance` | `acct:institutionName`, `acct:balance` | acct | `ent:unit "USD"` on `acct:balance` |
| `rothContributionBasis`, `iraNondeductibleBasis` | `tax:rothContributionBasis`, `tax:iraNondeductibleBasis` | tax | Tax facts of an account |
| `filingStatus`, `taxYear`, rates | `tax:filingStatus` (to a reference scheme), `tax:taxYear`, `tax:marginalOrdinaryRate`, `tax:longTermCapitalGainsRate`, `tax:netInvestmentIncomeTaxRate` | tax | Tax facts of a household. Rates are fractions. |
| `Holding`, `hasHolding`, `heldIn`, `holdingName`, `marketValue`, `costBasis`, `acquiredOn` | same names in `hld` | hld | `hld:Holding` is a subclass of `corefs:Position` |
| `WealthPlan`, `FinancialGoal`, `hasWealthPlan`, `includesAccount`, `fundsGoal`, plan and goal attributes | same names in `fpl` | fpl | `fundsGoal` is a subproperty of `rt:supports` |
| `goalHealth` (string) | `fpl:hasGoalHealth` to a reference scheme `{{PH-12}}` | fpl, hub | Classification pattern |
| `totalNetWorth` | `fplri:HouseholdNetWorth-v1` derivation rule | fpl rule catalog | A calculated value is a derivation rule, not a stored fact |
| `asOfDate` | `core:asOfDate` | core | Used by many formulas in neighborhood scope. The runtime adds it from the as-of time of the question; no tool provides it (Ontology Design Specification REQ-TLV-15). |
| `dateOfBirth` | `core:dateOfBirth` | core | Literal date; difference with FIBO recorded (Ontology Design Specification Section 8.4) |
| `DataSourceTool` and its properties | `tlv:DataSourceTool` and TLV properties | tlv | Generalized (Ontology Design Specification Section 11) |
| The three tool individuals | `hwpt:CustomerProfile`, `hwpt:WealthPlanning`, `hwpt:AccountData` | hwpt | Bound to the sub-domain `hwp` |
| `KnowledgeRule` vocabulary | `crv:KnowledgeRule` and its branches | crv | Ontology Design Specification Section 10 |

### 9.4 Entity Schema excerpts

```turtle
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix core: <https://onto.example/std/core/> .
@prefix corefs: <https://onto.example/std/corefs/> .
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
    [ a owl:Restriction ; owl:onProperty hh:roleAppliesWithinHousehold ; owl:someValuesFrom corefs:Household ] ;
  skos:prefLabel "household role"@en ;
  skos:definition "A party in role that a person plays within one specific household."@en ;
  ent:visibility ent:Published .

hh:HouseholdMember a owl:Class ;
  rdfs:subClassOf hh:HouseholdRole ;
  skos:prefLabel "household member"@en .

hh:roleAppliesWithinHousehold a owl:ObjectProperty ;
  rdfs:subPropertyOf rt:appliesWithin ;
  rdfs:domain hh:HouseholdRole ;
  rdfs:range corefs:Household .

hh:hasHouseholdRole a owl:ObjectProperty ;
  rdfs:subPropertyOf rt:isContextFor ;
  rdfs:domain corefs:Household ;
  rdfs:range hh:HouseholdRole .

hh:spouseOf a owl:ObjectProperty ;
  rdfs:subPropertyOf rt:hasRelationshipWith ;
  rdfs:domain core:Person ;
  rdfs:range core:Person .

hh:householdId a owl:DatatypeProperty ;
  rdfs:domain corefs:Household ;
  rdfs:range xsd:string ;
  skos:scopeNote "Simplified identifier value for the worked example. The canonical schema applies the identifier pattern."@en .

# acct - Account (canonical)
acct:InvestmentAccount a owl:Class ;
  rdfs:subClassOf corefs:Account ;
  skos:prefLabel "investment account"@en ;
  ent:visibility ent:Published .

acct:CustomerAccountHolder a owl:Class ;
  rdfs:subClassOf corefs:AccountHolder ;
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
  rdfs:subClassOf corefs:Position ;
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
  rdfs:domain corefs:Household ;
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
  skos:scopeNote "The subject is an investment account or a holding. A constraint rule checks the subject (Ontology Design Specification Section 9.3, REQ-PROF-4)."@en .

fpl:targetAmount a owl:DatatypeProperty ;
  rdfs:domain fpl:FinancialGoal ;
  rdfs:range xsd:decimal ;
  ent:unit "USD" .
```

The excerpt leaves out the annotations `ent:owner`, `ent:maturity`, and `ent:classifiedUnder` to save space. Real modules have them on every term (V-02).

The main parts above are in OWL 2 EL. The inverse, symmetric, and functional characteristics are in the characteristics parts of `hh` and `hld` (Ontology Design Specification Section 9.3):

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

### 9.5 Provider binding module: tool descriptors

The demonstration ordered its tools with `selectionOrder` 1, 2, 3. The enterprise version states the input of each tool. The order then follows from the dependencies: the planning tool needs the household identifier, and the account tool needs the account identifiers that the plan lists. `tlv:selectionOrder` stays as a tie-breaker.

```turtle
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix core: <https://onto.example/std/core/> .
@prefix corefs: <https://onto.example/std/corefs/> .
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
  tlv:providesInstancesOf corefs:Household , core:Person , hh:HouseholdRole ;
  tlv:providesProperty hh:householdId , core:hasPersonName , core:dateOfBirth ,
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

### 9.6 Business rules

The demonstration has five "policy rules" and seven formulas. In the enterprise structure, each policy rule and its formulas become business rules of the matching CRV kind (Ontology Design Specification Section 10.3).

**Table 9-2. Business rule mapping**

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

The holding-term decision reads the output of the holding-days derivation. This needs one more operand scope, `crv:RuleOutputScope`, which this version adds to the CRV (Ontology Design Specification Appendix A). The effective dates are examples. The test case and contract individuals are not shown.

### 9.7 Reasoning hints and the question slot

**Table 9-3. Reasoning hint mapping**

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
@prefix corefs: <https://onto.example/std/corefs/> .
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
  crv:seedsClass corefs:Household ;
  crv:appliesAlways true ;
  ent:maturity ent:Provisional .

hwpri:PlanningParticipantInference a hwpr:PlanningInference ;
  skos:prefLabel "planning leads are participants"@en ;
  crv:ruleText "A planning lead is also a planning participant, because the lead property is a subproperty of the participant property."@en ;
  crv:inferredProperty fpl:hasPlanningParticipant ;
  crv:inferenceSubjectClass corefs:Household ;
  crv:appliesAlways true ;
  ent:maturity ent:Provisional .
```

### 9.8 Walkthrough: one question

Question: "We need 40,000 dollars for the bridge expense. Should we sell from the taxable account or take it from the Roth?"

| Step (Ontology Design Specification Section 11.6) | Result in the worked example |
|---|---|
| 1 Ground | "taxable" and "Roth" link to concepts of the tax treatment reference scheme. "account" links to `acct:InvestmentAccount`. |
| 2 Resolve scope | Sub-domain `hwp`, from the planning words and the session. |
| 3 Needed classes | `corefs:Household` (context seed) and `acct:InvestmentAccount` (grounded). The question grounds to values of `acct:hasTaxTreatment`, so the source-comparison guideline is retrieved before any tool call. Its related rules add `hld:Holding` (inputs of the taxable sale rule) and `fpl:FinancialGoal` (inputs of the shortfall rule). |
| Slot | The parser reads "40,000 dollars" as money in a clause with the cue "need". `hwpr:cashAmountSlot` = 40000. |
| 4 Select tools | `CustomerProfile` (household), `WealthPlanning` (goal), `AccountData` (account, holding) |
| 5 Order | CustomerProfile, then WealthPlanning, then AccountData, from the input dependencies |
| 6 to 8 Call and align | Three named graphs in the working ABox, with provenance |
| 9 Validate | The constraint rules and provider profiles run. Failed facts are marked. |
| 10 Retrieve | `TaxableLotSale-v1` (governs `hld:costBasis`), `RothBasisWithdrawal-v1` and `RothEarnings-v1` (govern `tax:rothContributionBasis`), `SourceComparisonGuideline` (governs `acct:hasTaxTreatment`), `GoalShortfall-v1`, `EarlyDistributionAge-v1`, the scope guideline, the household seed |
| 11 Expand | `RolePlayerExpansion` is retrieved by `acct:hasPrimaryAccountHolder`. The agent follows `rt:isPlayedBy`. The persons are already in the working ABox, so no new tool call is needed. |
| 12 Execute | Each formula runs for each subject that has all its inputs. `RothBasisWithdrawal-v1` runs only when 40000 is at most the basis. |
| 13 Answer | The answer compares the sources by the guideline, with an evidence reference for every value. |

### 9.9 Changes from the demonstration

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

# Appendices

## Appendix A. Worked-example module manifests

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
owner: "fixture-owner"
steward: "fixture-steward"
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
owner: "fixture-data-provider"
imports:
  - "https://onto.example/test/sub/household-wealth-planning/hwp/0.1.0/"
  - "https://onto.example/std/tlv/1.2.0/"
tools:
  - CustomerProfile
  - WealthPlanning
  - AccountData
mappings:
  - mappings/customer-profile.rml.ttl
  - mappings/wealth-planning.rml.ttl
  - mappings/account-data.rml.ttl
mapping_language: "RML"   # framework default D-42
instance_iri_policy: "fixture: IRI = {binding IRI}/{class}/{source key}"   # a fixture value. PH-10 decides it for an enterprise.
recorded_samples:            # synthetic values only; used by check V-40
  - samples/customer-profile/*.json
  - samples/wealth-planning/*.json
  - samples/account-data/*.json
recorded_tool_definitions:   # used to compute tlv:schemaDigest
  - definitions/*.json
```
