# Financial Services Phase 0 Build

## Phase 0 of an enterprise that adopts the financial-services domain pack

| Item | Value |
|---|---|
| Document | Financial-services Phase 0 build |
| Version | 4.2 |
| Status | Draft for review |
| Scope | Phase 0 of an enterprise repository created with `onto-gov init --pack financial-services`: the decisions that the pack makes, the decisions that the enterprise makes, the stages, and the acceptance conditions |
| Pack | [Financial Services Domain Pack Specification](./fs-domain-spec.md); [pack decisions](./decisions.yaml) |
| Framework | [Adopter phase guide](../../adopter-phase-guide.md) (Track B); [decision register](../../decisions.md) |
| Replaces | The enterprise and worked-example stages of Build Phase 0 of version 3.2 |
| Writing standard | ASD-STE100 Simplified Technical English |

---

## Table of contents

- [1. Purpose](#1-purpose)
- [2. Decisions made](#2-decisions-made)
  - [2.1 Decisions made by the pack](#21-decisions-made-by-the-pack)
  - [2.2 Decisions that the enterprise makes](#22-decisions-that-the-enterprise-makes)
  - [2.3 Decisions made by the enterprise](#23-decisions-made-by-the-enterprise)
- [3. Stages](#3-stages)
  - [Stage 0: Decisions](#stage-0-decisions)
  - [Stage 1: Repository and governance foundation](#stage-1-repository-and-governance-foundation)
  - [Stage 2: Pipeline and adapters](#stage-2-pipeline-and-adapters)
  - [Stage 3: Standards layer](#stage-3-standards-layer)
  - [Stage 4: Taxonomy hub](#stage-4-taxonomy-hub)
  - [Stage 5: Financial-services fixture](#stage-5-financial-services-fixture)
- [4. Out of scope](#4-out-of-scope)
- [5. Risks and controls](#5-risks-and-controls)

---

## 1. Purpose

This plan is Phase 0 of the [adopter phase guide](../../adopter-phase-guide.md) for an enterprise in financial services. It uses the bootstrap-build template (Track A). It does not build tools. The pack makes the industry decisions, so that the enterprise starts with FIBO, the OMG Commons Ontology Library, a financial-services core extension, candidate domains, baseline rule types, and a tested fixture.

At the end of Phase 0, the enterprise writes its own Phase 1 plan with the phase plan template of the adopter phase guide. Phase 1 and later phases are not part of the pack.

Do not create or change content until the owners approve this plan.

## 2. Decisions made

### 2.1 Decisions made by the pack

`onto-gov init --pack financial-services` writes these outcomes into the enterprise decision file (`governance/decisions.yaml`) with `source: pack`, and creates an ODR draft for each one. The council accepts the ODRs in Stage 0.

| Record | Outcome | Specified in |
|---|---|---|
| Q29 Domain pack | `financial-services` | This plan |
| Q27 Foundation ontology | OMG Commons Ontology Library | [Pack Section 3](./fs-domain-spec.md#3-foundation-and-industry-ontologies-omg-commons-and-fibo) |
| Q28 Industry reference ontologies | FIBO: ontologies with Release maturity, from one pinned FIBO Production release | [Pack Section 3](./fs-domain-spec.md#3-foundation-and-industry-ontologies-omg-commons-and-fibo) |
| Q30 Core extension | `corefs` with the classes of pack Table 4-1 | [Pack Section 4](./fs-domain-spec.md#4-financial-services-core-extension) |
| Q9 Candidate domains | Pack Table 5-1 | [Pack Section 5](./fs-domain-spec.md#5-candidate-domain-register) |
| Q-O8 Monetary attributes | Decimal literal with `ent:unit`; `corefs:MonetaryAmount` node only for more than one currency | [Pack Section 4](./fs-domain-spec.md#4-financial-services-core-extension) |
| Q31 Baseline rule types | Rule types and hint types of pack Section 6, Provisional; instances are samples | [Pack Section 6](./fs-domain-spec.md#6-baseline-rule-types-hint-types-and-samples) |

### 2.2 Decisions that the enterprise makes

The pack does not decide enterprise values. `onto-gov phase check 0` lists the open records. At version 4.2, these Phase 0 records of the [decision register](../../decisions.md) stay with the enterprise:

| Stage | Records |
|---|---|
| Stage 0 | PH-01 (base IRI), Q21 (source control, identity, and CI services) |
| Stage 1 | Q23 (access groups for code owners), P-03 (council cadence), Q17 (owner of the use-case register), Q36 (coding agents for the agent skills) |
| Stage 2 | Q22 (build and release locations), Q33 (adapter of each workflow), P-20 (test time budgets), Q35 (sources that agent skills may read and send to a model provider) |
| Stage 3 | PH-02 (pinned FIBO and Commons releases; the pack names the release that its fixture was tested with), PH-03 (verified FIBO and Commons IRIs), PH-08 (core and core extension definitions), PH-10 (instance IRI policy) |
| Stage 4 | PH-04 (partitioning taxonomy source), PH-17 (first lens scheme sources) |
| Stage 5 | Q24 (first domain) |

### 2.3 Decisions made by the enterprise

This section is generated from the decision file at each phase gate: `onto-gov phase check 0 --report docs/phase-0-decisions.md`. Do not edit it by hand.

| Record | Outcome | Source | ODR |
|---|---|---|---|
| `{{generated}}` | | | |

## 3. Stages

### Stage 0: Decisions

1. Create and initialize the repository: select **Use this template** on `{template-repository}` (or clone it at the release tag and push it to your own source control, Q21), then run `onto-gov init --pack financial-services --base <PH-01>` in the published toolkit image (Governance REQ-DIST-4, REQ-DIST-5). Leave out `--base` when PH-01 is not decided yet. Commit.
2. The sponsor and the interim council accept the ODRs of the pack decisions (Section 2.1), or change them through the decision file. The council charter of Stage 1 confirms them.
3. Make the enterprise decisions of Stage 0 (Section 2.2).

**Exit:** `onto-gov phase check 0 --stage 0` passes.

### Stage 1: Repository and governance foundation

1. When `onto-gov init` ran before PH-01 was decided, run `onto-gov rebase --to <PH-01>`. `rebase` is not possible after this stage (Governance REQ-UPG-9).
2. Load the owners and groups. Generate the code owner file (`onto-gov owners build`).
3. Register the namespaces and prefixes with the base IRI, including `corefs`.
4. Charter the council. The charter confirms the ODRs that the interim council accepted in Stage 0.
5. Generate the governance configuration (`onto-gov config build`).
6. Select the coding agents of the developers (Q36). Run `onto-agent render` and commit the generated skill and agent files.

**Exit:** the CI of the repository passes. `onto-gov owners check` passes. `onto-gov phase check 0 --stage 1` passes.

### Stage 2: Pipeline and adapters

1. Confirm or replace the source of the toolkit image, which `init` took from the release notes (Q22, Governance REQ-DIST-4), and record its digest in the governance configuration.
2. Run the template self-test in the enterprise CI: the reference fixture and the financial-services fixture pass.
3. Choose the adapter of each workflow (Q33).
4. Set the test time budgets (P-20).
5. Decide which source repositories and documents the agent skills may read, and what may go to a model provider (Q35).

**Exit:** each selected enterprise adapter passes its contract tests. `onto-gov phase check 0 --stage 2` passes.

### Stage 3: Standards layer

1. Confirm or replace the draft definitions of the neutral core and of `corefs` (PH-08).
2. Pin the FIBO and Commons releases (PH-02). Verify the adopted and aligned IRIs of pack Table 3-2 (PH-03).
3. Run the extraction and alignment of the pack with the pinned releases (WP-O3). Keep the OWL 2 profile split.
4. Record the known modeling differences (pack Section 3.4).

**Exit:** V-13 passes on the core and `corefs` with their extraction modules. V-20 passes on the SSSOM sets. No domain module uses a FIBO or Commons IRI (REQ-FIBO-3). `onto-gov phase check 0 --stage 3` passes.

### Stage 4: Taxonomy hub

1. Register and ingest the partitioning taxonomy (PH-04). Map its level-1 nodes to the candidate domains of pack Table 5-1.
2. Register the first lens schemes when their owners approve them (PH-17).
3. Create the reference scheme areas: tax treatment, engagement model, and holding term (pack Section 6). The enterprise names their owners and fills their content in Phase 1 (PH-12).

**Exit:** V-19 and V-20 pass. `onto-gov phase check 0 --stage 4` passes.

**Deferred.** The request-context schemes (`ctx-segment`, `ctx-channel`, `ctx-jurisdiction`) and check V-36 move to Phase 1.

### Stage 5: Financial-services fixture

The worked example of the pack (Section 9) is the fixture. The template ships it in `fixtures/financial-services/`.

1. Run the fixture in the enterprise CI on every change.
2. Decide the first domain (Q24). When the enterprise has not chosen it yet, record the outcome "deferred to Phase 1" with an ODR. The gate of this stage needs an outcome for Q24.
3. Confirm that its modules are in the reserved test namespace, with `t-` prefixes and `test_only: true` (D-23), and that `hh` and `hld` have characteristics parts.

**Acceptance:**

- The fixture passes all blocking checks, including V-26 on the three tool descriptors and the system-of-record claim, V-27, V-39, V-40, V-41, and V-42.
- The `tool` test gives the call order CustomerProfile, then WealthPlanning, then AccountData.
- A `tool` digest test with a changed recorded definition gives no call and a context gap.
- The rule tests of the sample instances give the expected outputs, including the goal shortfall with `crv:Sum`.
- A release candidate that includes a fixture module fails V-39.
- `onto-gov phase check 0 --stage 5` passes.

**Phase 0 exit:** `onto-gov phase check 1` lists the decisions that Phase 1 needs. The council does the maturity self-assessment (REQ-UC-3). The enterprise writes its Phase 1 plan from the template of the adopter phase guide.

## 4. Out of scope

- Production domain and sub-domain content. The baseline rule types and hint types stay Provisional until the domain owners confirm them in Phase 1.
- Production provider bindings, credentials, or live endpoints.
- Request-context schemes and output variants of real tools.
- The runtime platform. Pack Section 8 lists the changes for the financial-services runtime design.

## 5. Risks and controls

| Risk | Control |
|---|---|
| A sample rule instance is released as an enterprise rule | Samples are `test_only: true`; V-39 and GL-17 reject them |
| The pinned FIBO release differs from the release that the pack was tested with | Stage 3 runs the extraction and the fixture with the pinned release; V-13 and the fixture tests must pass |
| The candidate domains are taken as decided ownership | Q9 accepts the candidate structure only. The council confirms each domain and owner in Phase 1 (PH-05, PH-06). |
| An undecided value is treated as a default | The tools fail closed; the phase gate lists the open records |
