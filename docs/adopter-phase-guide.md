# Adopter Phase Guide

## Track B: how an enterprise builds its semantic governance repository with the bootstrap-build template

| Item | Value |
|---|---|
| Document | Adopter phase guide |
| Version | 4.2 |
| Status | Draft for review |
| Scope | The phases of one enterprise, from Phase 0 to Phase 4: the generic Phase 0, how a domain pack changes it, the phase gate, and the phase plan template for Phase 1 and later |
| Track | B (D-33). Track A builds the template ([bootstrap build plan](./bootstrap-build-plan.md)). |
| Replaces | The enterprise stages of Build Phase 0 of version 3.2 |
| Writing standard | ASD-STE100 Simplified Technical English |

---

## Table of contents

- [1. Purpose](#1-purpose)
- [2. How the phases work](#2-how-the-phases-work)
- [3. Phase 0 without a domain pack](#3-phase-0-without-a-domain-pack)
  - [Stage 0: Decisions](#stage-0-decisions)
  - [Stage 1: Repository and governance foundation](#stage-1-repository-and-governance-foundation)
  - [Stage 2: Pipeline and adapters](#stage-2-pipeline-and-adapters)
  - [Stage 3: Standards layer](#stage-3-standards-layer)
  - [Stage 4: Taxonomy hub](#stage-4-taxonomy-hub)
  - [Stage 5: Fixture](#stage-5-fixture)
- [4. The use-case register and the maturity self-assessment](#4-the-use-case-register-and-the-maturity-self-assessment)
- [5. Phase plan template](#5-phase-plan-template)
- [6. Source specifications](#6-source-specifications)

---

## 1. Purpose

An enterprise uses this guide to build its ontology-based semantic governance repository with the bootstrap-build template. The guide is the same for every industry. A domain pack does the industry part of Phase 0, for example the [financial-services Phase 0 build](./domains/financial-services/phase-0-build.md).

Each phase has:

- a list of decisions that must be made before it starts. The [decision register](./decisions.md) (Section 4) gives the list. The enterprise records the outcomes in its decision file (`governance/decisions.yaml`), each with an ODR;
- a phase plan. The distribution ships the plan for Phase 0 (this guide, Section 3, or the Phase 0 build of a domain pack). The enterprise writes the plans for Phase 1 and later with the template of Section 5;
- a phase gate. `onto-gov phase check <phase>` confirms the decisions before the phase starts (Governance and Tooling Specification Section 25.6).

Phase 1 and later phases are specific to each enterprise. They follow its own workflows, tools, and practices. They are not part of the distribution (D-38).

## 2. How the phases work

```mermaid
flowchart LR
  T["bootstrap-build template<br/>(Track A)"] --> I["onto-gov init --pack"]
  I --> P0["Phase 0<br/>Foundations"]
  P0 --> G1{"Phase 1 gate"}
  G1 --> P1["Phase 1<br/>First domains"]
  P1 --> G2{"Phase 2 gate"}
  G2 --> P2["Phase 2<br/>Federation at scale"]
  P2 --> P3["Phase 3<br/>Intelligent governance"]
  P3 --> P4["Phase 4<br/>Optimization"]
  DP["Domain pack<br/>(optional)"] --> I
```

| Phase | Outcome | Plan |
|---|---|---|
| 0. Foundations | Repository from the template; decisions in force; standards layer confirmed; foundation and industry extraction modules; taxonomy hub with the partitioning taxonomy; fixture of the pack, or the reference fixture, passes | Section 3, or the Phase 0 build of the domain pack |
| 1. First domains | Canonical and sub-domain ontologies for the first domains; first provider bindings; rule and hint catalogs; enterprise adapters for the workflows that the enterprise needs; first enterprise release | Enterprise plan from Section 5 |
| 2. Federation at scale | Remaining domains; line-of-business sub-domains; lens taxonomies; workflow integration | Enterprise plan from Section 5 |
| 3. Intelligent governance | AI-assisted detection with measured precision; full impact analysis; runtime feedback loop; documentation portal | Enterprise plan from Section 5 |
| 4. Optimization | Contributions to external ontologies; promotion of stable sub-domain content; more automated decisions under council-approved rules | Enterprise plan from Section 5 |

This guide does not set durations. Program leadership sets them (P-14).

**Agent skills.** In each phase, people can use the agent skills and agents of the template in Claude Code, Grok Build, or GitHub Copilot ([Agent skills and agents design specification](./agent-skills-design-spec.md)). For example, `onto-bootstrap` guides the decisions of each Phase 0 stage, `onto-new-subdomain` creates a sub-domain, and `onto-from-code` finds candidates in source code. The skills prepare the work. The checks and the owners still decide. Headless runs in CI start only after the enterprise decides Q34 and Q35.

## 3. Phase 0 without a domain pack

Use this plan when no domain pack exists for the industry of the enterprise. When a pack exists, use the Phase 0 build of the pack. It follows the same stages and makes some of the decisions.

Do not create or change content until the owners approve the plan.

### Stage 0: Decisions

1. Create and initialize the repository:
   - On GitHub, select **Use this template** on `{template-repository}`. Run `scripts/ci-run pr`: it only runs the self-test and states that the repository is not initialized (Governance REQ-DIST-5). An enterprise that does not use GitHub clones `{template-repository}` at the release tag and pushes it to its own source control (Q21).
   - Run `onto-gov init --pack none --base <PH-01>` in the published toolkit image, with the digest of the release notes (REQ-DIST-4). Leave out `--base` when PH-01 is not decided yet; Stage 1 then runs `rebase`.
   - Run `onto-gov hooks install`, so that each push runs `scripts/ci-run pr` (Governance REQ-CI-4). When the enterprise uses a CI service (Q21), run `onto-gov ci install github` or `onto-gov ci install jenkins`.
   - Commit. `scripts/ci-run pr` now runs the full pipeline on the empty model.
2. Make every decision of Phase 0, Stage 0 of the decision register (Section 4.1): Q29 (`init` records "none"), Q27, PH-01, and Q21. Without a pack, Q27 (the foundation ontology) is one of them. Use the selection criteria of Ontology Design Specification Section 8.3. The industry reference ontologies (Q28) and the core extension (Q30) belong to Stage 3.
3. Record each outcome in the decision file, with an ODR. The sponsor and the interim council accept the ODRs of Stage 0, because the council charter comes in Stage 1. The charter confirms them.

**Exit:** `onto-gov phase check 0 --stage 0` passes.

### Stage 1: Repository and governance foundation

**Work package:** WP-O1; the configuration part of WP-G1.

1. When `init` ran before PH-01 was decided, run `onto-gov rebase --to <PH-01>` now. `rebase` is not possible after this stage (REQ-UPG-9).
2. Load the owners and groups (`governance/owners.yaml`). Generate the code owner file (`onto-gov owners build`).
3. Register the namespaces and prefixes with the base IRI (PH-01). The test namespace and the `t-` prefixes are reserved (REQ-NS-5).
4. Charter the council (P-03). The charter confirms the ODRs that the interim council accepted in Stage 0.
5. Generate the governance configuration from the decision file (`onto-gov config build`).
6. Select the coding agents of the developers (Q36). Run `onto-agent render` and commit the generated skill and agent files.

**Exit:** `scripts/ci-run pr` passes in the new repository. `onto-gov owners check` passes. `onto-gov phase check 0 --stage 1` passes.

### Stage 2: Pipeline and adapters

1. Confirm or replace the source of the toolkit image: the published image (used since `init`), a mirror in the enterprise registry, or an image built from the recipe (Q22, Governance REQ-DIST-4). Record its digest in the governance configuration.
2. Run the template self-test with `scripts/ci-run`, on a build machine or the CI service of the enterprise: the reference fixture passes.
3. Choose the adapter of each workflow (Q33). Keep the file-based reference adapters where no enterprise system is needed yet.
4. Set the test time budgets (P-20).
5. Decide which source repositories and documents the agent skills may read, and what may go to a model provider (Q35).

**Exit:** each selected enterprise adapter passes its contract tests (REQ-CTL-7). `onto-gov phase check 0 --stage 2` passes.

### Stage 3: Standards layer

**Work packages:** WP-O2 (enterprise part), WP-O3.

1. Confirm or replace the draft definitions of the neutral core (PH-08).
2. Without a pack, choose the industry reference ontologies (Q28) and decide whether the industry needs a core extension (Q30).
3. Pin the releases of the foundation ontology and the industry reference ontologies (PH-02) and verify the adopted and aligned IRIs (PH-03). Decide the instance IRI policy (PH-10).
4. Build the extraction and alignment modules (WP-O3), with the OWL 2 profile split.
5. If the industry needs it, create a core extension module (REQ-CORE-4).

**Exit:** V-13 passes on the core with its extraction modules. No domain module uses an external IRI (REQ-EXT-3). `onto-gov phase check 0 --stage 3` passes.

### Stage 4: Taxonomy hub

**Work package:** WP-O4 (steps 1 to 5).

1. Register and ingest the partitioning taxonomy (PH-04).
2. Register the first lens schemes when their owners approve them (PH-17).
3. Create the reference scheme areas without content. The enterprise names their owners and fills them in Phase 1 (PH-12).

**Exit:** V-19 and V-20 pass. `onto-gov phase check 0 --stage 4` passes.

### Stage 5: Fixture

1. Run the reference fixture with `scripts/ci-run pr` on every change (Git hook, scheduler, or CI service).
2. Decide the first domain (Q24). When the enterprise has not chosen it yet, record the outcome "deferred to Phase 1" with an ODR. Optionally, add a small enterprise fixture with synthetic data from the first domain.
3. Run `onto-gov phase check 0 --stage 5`. It passes when every Phase 0 record has an outcome.

**Exit:** all in-scope checks pass on the fixtures. A release candidate with a fixture module fails V-39. `onto-gov phase check 1` lists the decisions that Phase 1 still needs.

## 4. The use-case register and the maturity self-assessment

At the end of each phase, the council does a maturity self-assessment (Governance and Tooling Specification REQ-UC-3). Each new canonical module or sub-domain names a use case of the use-case register (REQ-UC-2).

## 5. Phase plan template

Copy this template to `docs/phase-{n}-plan.md` in the enterprise repository for Phase 1 and later. Replace every `{{...}}` token.

```text
# Phase {{n}} plan: {{phase name}}

## Purpose
{{The outcome of the phase, from the roadmap of the adopter phase guide, Section 2.}}

## Scope
In scope: {{domains, sub-domains, providers, use cases from the use-case register}}
Out of scope: {{what waits for a later phase}}

## Decisions required before the phase
{{Generated: onto-gov phase check {{n}} --list}}
| Record | Outcome | ODR |
|---|---|---|
| {{ID}} | {{outcome}} | {{ODR number}} |

## Work packages
| Work package | Owner | Depends on |
|---|---|---|
| {{WP-O5, WP-O6, WP-O7, or an adapter work package}} | {{owner}} | {{dependencies}} |

## Stages
### Stage {{k}}: {{name}}
Actions: {{numbered steps}}
Exit: {{checks and tests that pass; gate command}}

## Adapters
| Workflow | Adapter | Reference or enterprise | Contract tests pass |
|---|---|---|---|

## Acceptance
{{The checks, tests, and releases that prove the outcome.}}

## Risks and controls
| Risk | Control |
|---|---|

## Maturity self-assessment
{{Result at the end of the phase (REQ-UC-3).}}
```

## 6. Source specifications

- [Decision register](./decisions.md)
- [Governance and Tooling Design Specification](./governance-tooling-design-spec.md), Sections 20, 23, and 25
- [Ontology Design Specification](./ontology-design-spec.md), Sections 7, 8, 14, and 23
- [Repository Design Specification](./repository-design-spec.md)
- [Financial-services Phase 0 build](./domains/financial-services/phase-0-build.md)
