# Bootstrap Build Plan

## Track A: build the bootstrap-build template and its common tooling layer

| Item | Value |
|---|---|
| Document | Bootstrap build plan |
| Version | 4.2 |
| Status | Draft for review |
| Scope | The one-time build of the bootstrap-build template: the standalone tools and CLIs, the toolkit image, the workflows with their reference adapters, the pipeline command with its Git hooks and optional CI wrappers, the standards vocabularies, the draft neutral core, the reference fixture, and the packaging of the domain packs |
| Track | A (D-33). Each enterprise then uses the template in Track B ([adopter phase guide](./adopter-phase-guide.md)). |
| Replaces | The tooling stages of Build Phase 0 of version 3.2 (Stages 2 and 3, and the tool parts of Stages 1 and 5) |
| Writing standard | ASD-STE100 Simplified Technical English |

---

## Table of contents

- [1. Purpose](#1-purpose)
- [2. Outcome](#2-outcome)
- [3. Approval gate and framework decisions](#3-approval-gate-and-framework-decisions)
- [4. Stages](#4-stages)
  - [4.1 Running a stage with a coding agent](#41-running-a-stage-with-a-coding-agent)
  - [Stage A0: Setup](#stage-a0-setup)
  - [Stage A1: Skeleton, toolkit image, `onto-gov`, and CI](#stage-a1-skeleton-toolkit-image-onto-gov-and-ci)
  - [Stage A2: Module checks, the test runner, and the mapping runner](#stage-a2-module-checks-the-test-runner-and-the-mapping-runner)
  - [Stage A3: Generators and authoring converters](#stage-a3-generators-and-authoring-converters)
  - [Stage A4: Standards content](#stage-a4-standards-content)
  - [Stage A5: Reference fixture](#stage-a5-reference-fixture)
  - [Stage A6: Integration, graph, taxonomy, detection, and impact](#stage-a6-integration-graph-taxonomy-detection-and-impact)
  - [Stage A7: Release and documentation](#stage-a7-release-and-documentation)
  - [Stage A8: Workflows and reference adapters](#stage-a8-workflows-and-reference-adapters)
  - [Stage A9: Domain packs](#stage-a9-domain-packs)
  - [Stage A10: Agent skills and agents](#stage-a10-agent-skills-and-agents)
  - [Stage A11: Template release](#stage-a11-template-release)
- [5. Out of scope](#5-out-of-scope)
- [6. Risks and controls](#6-risks-and-controls)
- [7. Source specifications](#7-source-specifications)

---

## 1. Purpose

This plan builds the bootstrap-build template once, for all enterprises and all industries. The template is the base repository that the distribution ships (D-37). An enterprise creates its repository from the template with `onto-gov init --pack <pack>` and then follows the [adopter phase guide](./adopter-phase-guide.md).

The plan uses the work packages of the [Governance and Tooling Design Specification](./governance-tooling-design-spec.md) (WP-G), the [Ontology Design Specification](./ontology-design-spec.md) (WP-O2 and WP-O8), and the [Test Design Specification](./test-design-spec.md) (WP-G14). Table 22-1 of the Governance and Tooling Specification gives the template part of each WP-G work package. Section 25 of that specification defines the common tooling layer that this plan builds.

This document is a plan only. Do not create software, pipeline files, RDF modules, or generated artifacts until the owner approves this plan and the framework defaults that it needs (Section 3).

**Content kept from version 3.2.** Version 3.2 had one Build Phase 0 that built the tools and started the enterprise content. Version 4.0 splits it. The tool stages, their checks, and their acceptance conditions are in this plan. The enterprise stages are in the adopter phase guide. The financial-services stages are in the [financial-services Phase 0 build](./domains/financial-services/phase-0-build.md).

## 2. Outcome

The template release contains:

| Content | Specified in |
|---|---|
| The enterprise repository layout, with the pipeline command `scripts/ci-run` for pull requests, integration builds, releases, and agent runs, its Git hooks, and the optional CI wrappers | Repository Design Specification |
| The CLIs of the common tooling layer (`onto-gov`, `onto-scaffold`, `onto-check`, `onto-diff`, `onto-map`, `onto-test`, `onto-gen`, `onto-convert`, `onto-tax`, `onto-graph`, `onto-detect`, `onto-impact`, `onto-release`, `onto-docs`, `onto-agent`) | Governance Table 25-1 |
| The toolkit image with pinned Python and JVM tools | Governance Table 25-2, D-35, D-43 |
| Every check of the check catalog (V-01 to V-42) and every load check (GL-01 to GL-17) | Governance Sections 12 and Appendix F |
| The test runner with every test kind, and the test framework tests | Test Design Specification |
| The workflows, the adapter interfaces, a file-based reference adapter for each interface, and the adapter contract tests | Governance Sections 25.3 and 25.4 |
| The decision catalog in machine-readable form, the decision file template, and the phase gate | Governance Section 25.6, Appendix G; [decision register](./decisions.md) |
| The standards vocabularies: RTV 1.2 (main part and characteristics part), CRV 1.2, TLV 1.1, `ent`, the `nav:` vocabulary, and the SHACL meta-shapes | Ontology Appendices A to D; Governance Appendix B |
| The neutral core with draft definitions (Provisional) | Ontology Section 7 |
| The module templates and manifest templates | Ontology Part E and Appendix E |
| The reference fixture | Ontology Section 18 |
| The domain packs, packaged for `onto-gov init --pack` | [Financial-services pack](./domains/financial-services/fs-domain-spec.md) |
| The agent skills and agents, `AGENTS.md`, `onto-agent`, the `agents` pipeline, and its optional wrappers for GitHub Actions and Jenkins | [Agent skills and agents design specification](./agent-skills-design-spec.md) |

The template does not contain enterprise content, enterprise adapters, enterprise decisions, or Phase 1 and later builds.

## 3. Approval gate and framework decisions

The work is blocked until the owner has approved this plan. Track A uses only framework decisions and framework defaults. It needs no enterprise decision.

| Record | Status | Needed by |
|---|---|---|
| D-33 to D-41 (tracks, decision file, toolchain, adapters, distribution, domain packs, neutral core, reference fixture, baseline rules) | Decided | Stage A0 |
| D-42 Payload mapping language: RML written in YARRRML, run by Morph-KGC | Decided | Stage A2 |
| D-43 Toolkit components (Governance Table 25-2) | Decided | Stage A1 |
| D-50 IRI space of the framework vocabularies (`{framework-base}`) | Decided | Stage A4 |
| D-51 Provenance of payload mapping output | Decided | Stage A2 |
| Q25 Governance metadata model (REQ-GM-1 to REQ-GM-3) | Decided | Stage A1 |
| D-44 Template versioning and upgrade | Decided | Stage A11 |
| D-45 Agent skills and agents in the template | Decided | Stage A10 |
| D-46 Packaging for more than one coding agent | Decided | Stage A10 |
| D-47 Headless runs in CI | Decided | Stage A10 |
| D-48 Source types and extractors of `onto-from-code` | Decided | Stage A10 |
| Q32 License of the distribution | Decided | Stage A0 |
| D-49 Publication of the template repository and the toolkit image | Decided | Stage A11 |

The [decision register](./decisions.md) gives each record in full.

**Owner inputs.** Track A also needs these values from the framework owner. A stage cannot pass its acceptance without its inputs.

| Input | Needed before | Source |
|---|---|---|
| The license allowlist of the toolkit image: the licenses that a component may have | Stage A1 | Governance REQ-LIC-2 |
| The value of `{framework-base}`, the IRI root of RTV, CRV, TLV, `ent`, and `nav` | Stage A4 | D-50, Ontology Section 5.1 |
| Confirmation of the default rounding mode of formula outputs, `round half even` | Stage A3 | Ontology Appendix H.2, step 5 |
| Confirmation of the draft definitions of `crv:path`, `crv:trigger`, `crv:severity`, `crv:effect`, and `crv:OutputBinding`. Stage A4 builds them as drafts. | Stage A11 | Ontology Appendix G |
| The release, URL, and SHA-256 checksum of each external release that a pack pins, for example FIBO and the OMG Commons Ontology Library | Stage A9 | Governance REQ-PACK-1 |
| The names `{template-repository}` and `{image-registry}` | Stage A11 | D-49, Governance REQ-DIST-1, REQ-DIST-3 |

The file `docs/build/framework-inputs.yaml` records each input with its value, the date, and who gave it. Section 4.1 tells how a coding agent asks for each input.

## 4. Stages

Stage A4 runs before Stage A2, because the module checks of A2 need the vocabularies and shapes of A4. The stage numbers are names. The diagram gives the order. Each stage starts when the stages that point to it have passed their acceptance.

```mermaid
flowchart LR
  A0["A0 Setup"] --> A1["A1 Skeleton, image,<br/>onto-gov, CI"]
  A1 --> A4["A4 Standards content"]
  A4 --> A2["A2 Module checks,<br/>onto-test, onto-map"]
  A2 --> A3["A3 Generators,<br/>converters"]
  A2 --> A5["A5 Reference fixture"]
  A4 --> A5
  A3 --> A5
  A5 --> A6["A6 Integration, graph,<br/>taxonomy, detector, impact"]
  A6 --> A7["A7 Release, docs"]
  A1 --> A8["A8 Workflows and<br/>reference adapters"]
  A7 --> A8
  A5 --> A9["A9 Domain packs"]
  A8 --> A9
  A8 --> A10["A10 Agent skills<br/>and agents"]
  A9 --> A10
  A10 --> A11["A11 Template release"]
```

### 4.1 Running a stage with a coding agent

A coding agent can build each stage. The agent interviews the owner for the inputs of the stage, builds the stage in checkpoints, and opens a pull request. The owner reviews and merges it. These files in the distribution repository support this:

| File | Purpose |
|---|---|
| `AGENTS.md` (repository root) | The rules for each coding agent in the distribution repository: the owner decides, no invented values, checks decide what is done, the plan wins |
| `docs/build/build-settings.yaml` and `docs/build/setup.md` | How the build proceeds: the release branch, the integration branch, the stage branch pattern, the review mode, the coding agent, the models, and the local tools. The setup runbook asks for them once, before Stage A0. |
| `docs/build/stage-a0.md` to `docs/build/stage-a11.md` | One runbook for each stage: the interview questions with recommended answers, the sections to read, the checkpoints, and the acceptance commands |
| `docs/build/build-state.yaml` | The status of each stage, checkpoint, and acceptance condition. Coding agents have no memory between sessions, so this file is the memory. |
| `docs/build/framework-inputs.yaml` | The owner inputs of Section 3 |
| Skill `framework-build-stage` | Selects the next stage, interviews the owner one question at a time, builds the checkpoints, runs the acceptance commands, and opens the pull request |
| Skill `framework-review-stage` | Reviews the pull request of a stage in a new session, against the plan and the runbook, and changes nothing |

**REQ-RUN-1.** This plan is the source of each runbook. When a runbook and this plan disagree, this plan is correct. The agent stops and reports the difference, and the runbook is corrected in a working set.

**REQ-RUN-2.** A stage is done only when the owner merges its stage branch into the integration branch. A coding agent does not merge, push to the integration branch or the release branch, or publish. At Stage A11, the agent stops before the publication and waits for the owner.

**REQ-RUN-3.** No credential is written to a file of the repository. The agent reads credentials only from environment variables or from the Git credential helper of the owner.

**REQ-RUN-4.** No runbook, skill, or check of the distribution repository uses a fixed branch name. The build uses three branches from `build-settings.yaml`: each stage branch (`stage_branch_pattern`) starts from the integration branch (`integration_branch`) and merges into it; after Stage A11, the owner merges the integration branch into the release branch (`release_branch`), and the release is tagged and published from the release branch.

**REQ-RUN-5.** A component of Governance Table 25-2 enters the toolkit image no later than the first stage that uses it:

| Stage | Components that it adds |
|---|---|
| A1 | Python with RDFLib, pySHACL, PyYAML, and pytest; the Java runtime |
| A2 | ROBOT with the ELK and HermiT reasoners; `owlrl`; Oxigraph; Morph-KGC |
| A3 | FEEL-Scala and DMN-Scala |
| A10 | The source extractors of `onto-from-code` |

The stage adds each component to the lock file with its exact version and license, regenerates the third-party notices, and passes the license check. At Stage A11, the image has every component of Table 25-2.

**REQ-RUN-6.** The build state records each acceptance condition of a stage, with the command that proves it and the result. Before the agent hands a stage to the owner, it also runs `tools/check` (from Stage A0 on), and records the result with the commit that it ran on. No step of the build needs a CI service (Governance REQ-CI-1). When the setting `install_hooks` is `yes`, the agent installs the Git hooks of `tools/hooks/` when Stage A0 creates them, and never skips them (`--no-verify`). Only the owner can defer a condition, with a date and a reason. The owner merges a stage only after the review recommends the merge.

To start, the owner opens the distribution repository in a coding agent and says "run the next build stage". The first time, the agent asks the setup questions of `docs/build/setup.md` and records the answers in `build-settings.yaml`. The owner runs `framework-review-stage` in a new session before each merge. Until Stage A10, the two skills are in `.claude/skills/` of the distribution repository. Claude Code, Grok Build (both apps), and GitHub Copilot read this folder. Stage A10, step 8, moves them to `source/skills/framework-*/`.

### Stage A0: Setup

**Actions:**

1. Create the folder `bootstrap-build/` in the distribution repository (D-37).
2. Add `LICENSE` (Apache License, Version 2.0), `NOTICE`, and `CONTRIBUTING.md` with the Developer Certificate of Origin to the distribution repository. Add `tools/check`, the pipeline command of the distribution repository: the sign-off check of each commit of the branch, the tests of `tools/`, and the catalog check; from Stage A1 on, also the template self-test. Add the Git hooks `tools/hooks/commit-msg` (sign-off) and `tools/hooks/pre-push` (`tools/check`) (Governance REQ-LIC-1, REQ-LIC-5, REQ-CI-1).
3. Create the decision catalog generator: it reads the enterprise decision records of the [decision register](./decisions.md) and writes `governance/catalog/decision-catalog.yaml` with the schema of Governance Appendix H.1 (REQ-CAT-1, REQ-CAT-2). Copy the value types file of Governance Appendix H.1.1 to `governance/catalog/decision-value-types.yaml` (REQ-CAT-3). Pin the Python test dependencies of the distribution tools with exact versions in `tools/requirements.txt`.

**Acceptance:** the catalog generator gives one entry for each enterprise record of the register, with its phase, stage, criticality, and value type. The value types are those of Governance Appendix H.1.1. It fails when a stage table and a "Needed by" field disagree, when a record has no Guidance field, and when a criticality is not Critical, High, Medium, or Low (REQ-CAT-2). `tools/check` fails on a branch with a commit without a sign-off, and the `commit-msg` hook rejects such a commit.

### Stage A1: Skeleton, toolkit image, `onto-gov`, and CI

**Work packages:** WP-G1 (template part), WP-G2.

**Actions:**

1. Create the enterprise repository layout of the Repository Design Specification in `bootstrap-build/`.
2. Write the recipe of the toolkit image in `source/pipelines/toolkit-image/`, with the components of Governance Table 25-2 that Section 4.1 assigns to Stage A1 (REQ-RUN-5). Pin each exact version in its lock file: the base image by digest, the Python version, the Java version, and each library (REQ-CTL-4). The recipe uses the references of the lock file. Make the CI workflows read the image reference (by digest) from the governance configuration (REQ-DIST-4).
3. Build `onto-gov`: `init --pack [--base]`, `rebase`, `decisions check`, `phase check`, `config build`, `config validate`, `odr new`, `owners check`, `owners build`, and `selftest`. Store the template files that hold enterprise IRIs with the token `{base}`, and render them at `init` (Governance REQ-UPG-8, REQ-UPG-9).
4. Build the file-based registry and the owners file. Generate the code owner file from the owners file with `onto-gov owners build` (Governance Appendix H.2).
5. Generate the third-party notices file from the lock file of the toolkit image, and add the license allowlist check with the allowlist of the framework owner (Governance REQ-LIC-2).
6. Write `scripts/ci-run` with the pipelines `pr`, `integration`, and `release`, the state detection of REQ-DIST-5, and the run report (Governance REQ-CI-1, REQ-CI-3, REQ-CI-5). Write the Git hooks of `scripts/hooks/` and `onto-gov hooks install` (REQ-CI-4). Write the optional wrappers `ci/github/` and `ci/jenkins/`, which only call `scripts/ci-run`, and `onto-gov ci install` (REQ-CI-2). No step of the template needs a CI service.

**Acceptance:**

- `onto-gov init --pack none` creates a repository in which `scripts/ci-run pr` passes on an empty model, with no CI service.
- Each wrapper in `ci/` only calls `scripts/ci-run`. A new repository has no file in `.github/workflows/` until `onto-gov ci install github` puts the wrapper there.
- After `onto-gov hooks install`, a push stops when `scripts/ci-run pr` fails. Each run writes a run report with the commit and the image digest (REQ-CI-3).
- `onto-gov phase check 0` fails closed on an empty decision file and lists every missing record, Critical records first (REQ-GATE-1).
- With no decision file, a prepared step that needs P-20 runs in `scripts/ci-run pr` without its own time limit and reports that the budget is undecided (REQ-CFG-5).
- `onto-gov init --base https://example.org/` renders a prepared template file that holds the token `{base}` with that base, and `onto-gov rebase` changes it before the Stage 1 gate and refuses after it (REQ-UPG-8, REQ-UPG-9).
- `onto-gov owners check` runs without access to an enterprise system (REQ-OWN-1).
- In a repository without `governance/template.lock`, `scripts/ci-run` runs only `onto-gov selftest`, does not change the repository, and passes. The summary states that the next step is `onto-gov init`. After `init`, it runs the full pipeline (REQ-DIST-5).
- `onto-gov config build` refuses an outcome without an ODR.
- A tool that needs an undecided value stops with exit code 2. A tool does not stop because a parameter of another step is undecided (REQ-CFG-4).
- The third-party notices file lists every component of the toolkit image with its license. A component with a license outside the allowlist fails the build. No component is exempt from the check.
- The recipe and the lock file give the same base image digest, and each component in the lock file has an exact version.

### Stage A2: Module checks, the test runner, and the mapping runner

**Work packages:** WP-G3, WP-G4 (module-level checks), WP-G14.

**Actions:**

1. Add ROBOT with ELK and HermiT, `owlrl`, Oxigraph, and Morph-KGC to the toolkit image and its lock file (REQ-RUN-5). Build the JVM runner and its Python wrapper in `source/libs/jvm/` (Governance Appendix I, REQ-JVM-1 to REQ-JVM-7). Every later step that uses ROBOT, ELK, HermiT, or the FEEL and DMN engines calls it. Measure its start time on the reference fixture and record it in the open items.
2. Build `onto-check module` with every module-level check of the check catalog (Governance Table 12-1): V-01 to V-09, V-12 to V-20, V-25 to V-32, V-34, V-35, V-37 to V-42. V-10 and V-11 need generated artifacts and belong to Stage A3.
3. Build the closure builder with the EL closure and the full closure (Ontology REQ-PROF-5) and the datatype transformation of the reasoner input (Ontology REQ-DT-3).
4. Implement V-13 at module level on the EL closure with the OWL 2 EL profile test, and on the full closure when the EL closure is outside OWL 2 EL.
5. Implement V-26 with the TLV shape, the digest compare against the recorded tool definition (Q-O15), and the text scan.
6. Build `onto-map`: convert YARRRML mappings to RML Turtle, put recorded samples in the call envelope (Ontology REQ-TLV-13), run the mappings (V-40), and compute digests (V-26), with the mapping language of D-42. Create the function list with a test for each function (Ontology REQ-TLV-14), and the mapping test suite that an RML processor must pass (REQ-TLV-12).
7. Build `onto-diff` with the change classes of Governance Section 8.
8. Build `onto-test` with every test kind of the Test Design Specification except `rule`, the reasoning profile rules of its Section 11, and inherited test collection (V-34).
9. Build `onto-scaffold` with the templates of Ontology Part E.

**Acceptance:** each check fails on a prepared invalid module and passes on the valid version. The prepared defects include:

- an inconsistent module;
- a module outside OWL 2 EL that the fast profile would pass;
- a characteristics part with a subclass axiom;
- a data property with a datatype outside the OWL 2 datatype map and Table 13-1;
- a module with `xsd:date` ranges and literals that a full reasoner must accept;
- a tool descriptor with no schema digest;
- a recorded tool definition with a different digest;
- a description with an instruction to the model;
- a production module that imports a `test_only` module;
- a sample payload with a literal of the wrong datatype, and one with two values of a functional property;
- an output variant that gives a property outside the tool contract, and two variants that tie for one request context;
- a rule output dependency cycle;
- a mapping that takes provenance from the payload instead of the call envelope, and one that uses a function outside the function list.

The YARRRML form and the RML Turtle form of each prepared mapping give the same triples. Morph-KGC passes the mapping test suite.

The modules of Stage A4 pass V-01, V-02, V-07, V-13, V-14, V-41, and V-42 with `onto-check module`. The main parts of the core and the RTV are in OWL 2 EL.

The tests of the JVM wrapper start the runner and run one request of each operation. A dead runner is started once more, and a second failure exits with code 2 (REQ-JVM-6, REQ-JVM-7). No CLI starts a JVM tool in another way.

The test framework tests T-TF-1 to T-TF-23 give their expected results.

### Stage A3: Generators and authoring converters

**Work packages:** WP-G5, WP-G15, and the `rule` executor of WP-G14.

**Actions:**

1. Add FEEL-Scala and DMN-Scala to the toolkit image and its lock file (REQ-RUN-5). Build `onto-gen` (SHACL, DMN, formula contracts, transition tables) with the artifact schemas of Ontology Appendices H.2 and H.3, and `onto-convert` (spreadsheet and form templates, readable pull request tables).
2. Add the `rule` test kind to `onto-test`. It runs the generated artifacts through the JVM runner (Governance Appendix I).
3. Implement V-10 (rule test cases pass) and V-11 (generated artifacts unmodified).

**Acceptance:** the acceptance conditions of WP-G5 and WP-G15. V-10 fails on a rule test with a wrong expected result. V-11 finds a hand-edited generated file.

### Stage A4: Standards content

**Work package:** WP-O2 (Track A part).

**Actions:**

1. Create `rtv.ttl` and `rtv-characteristics.ttl`, `crv.ttl`, `tlv.ttl` with `tlv-shapes.ttl`, and `ent.ttl` from Ontology Appendices A to D.
2. Create `core.ttl` with the neutral classes of Ontology Table 7-1 and draft definitions, with Provisional maturity. Each enterprise confirms or replaces the definitions (PH-08).
3. Add a label and a definition to each class and property, from the tables of the Ontology Design Specification. Add the owner and the maturity to each module header.
4. Create the `nav:` vocabulary and its shapes, and the SHACL meta-shapes of Governance Appendix B.
5. Add the module templates and manifest templates of Ontology Part E and Appendix E.

**Acceptance:** Stage A4 runs before `onto-check` exists (Section 4), so it uses the tools of the toolkit image directly:

- Each file parses with the pinned RDFLib.
- pySHACL validates the modules against the meta-shapes of Governance Appendix B (V-01 and V-02, standards shape set) and finds no violation.
- The TLV shape passes its valid samples and rejects its invalid samples.

Stage A2 runs the other checks of these modules with `onto-check module`.

### Stage A5: Reference fixture

**Work package:** WP-O8.

**Actions:** build the reference fixture of Ontology Section 18, with its modules, test data, recorded samples, recorded tool definitions, and the tests of Ontology Table 18-3.

**Acceptance:**

- The acceptance conditions of WP-O8.
- The fixture runs in `scripts/ci-run pr` of the template on every change, with no decision file. Steps that need P-20 run without their own time limit (REQ-CFG-5).
- `onto-gov init --base https://example.org/` renders the fixture with that base, and the fixture passes (REQ-UPG-8).
- The YARRRML form and the RML Turtle form of each fixture mapping give the same triples.

### Stage A6: Integration, graph, taxonomy, detection, and impact

**Work packages:** WP-G6, WP-G10 (template part), WP-G13 (template part), WP-G7 (deterministic part), WP-G8.

**Actions:** build `onto-check integration` (V-21 to V-24, V-33, and the enterprise-level checks), `onto-tax` with file ingest, `onto-graph` with the embedded store and the query pack, `onto-detect` with the deterministic detection rules, and `onto-impact`.

**Acceptance:** the integration build of the reference fixture passes GL-01 to GL-17 on the embedded store. The detector finds a prepared label collision and a prepared rule overlap.

### Stage A7: Release and documentation

**Work packages:** WP-G11 (template part), WP-G12 (template part).

**Actions:** build `onto-release assemble` and `verify`, the agent views, and `onto-docs build`.

**Acceptance:** a release of the reference fixture is assembled and verified. A release candidate with a fixture module fails V-39. The documentation site is generated from the release.

### Stage A8: Workflows and reference adapters

**Work package:** WP-G9 (template part), and the adapter parts of all work packages.

**Actions:**

1. Define each adapter interface of Governance Table 25-4 in `source/libs/adapters/<interface>/`.
2. Build the file-based reference adapter of each interface in the same folder, and the GitHub source control adapter.
3. Build the contract test suite of each interface in the same folder (REQ-CTL-7).
4. Build the workflows of Governance Table 25-3 in `source/libs/workflows/`, on the adapter interfaces only.

**Acceptance:**

- Each reference adapter passes its contract tests.
- Each workflow runs end to end with the reference adapters, on a laptop and in CI.
- A second run of a workflow with the same input gives no second output (REQ-CTL-6).

### Stage A9: Domain packs

**Actions:**

1. Package the [financial-services pack](./domains/financial-services/fs-domain-spec.md) in `bootstrap-build/packs/financial-services/`: the pack decisions, the core extension module `corefs`, the extraction and alignment specifications for OMG Commons and FIBO, the baseline rule types and hint types, and the worked-example fixture.
2. Replace each `TBD-BEFORE-STAGE-A9` value in `external_releases` of the pack decision file with a real release, URL, and SHA-256 checksum. The framework owner supplies them (Governance REQ-PACK-1).
3. Make `onto-gov init --pack financial-services` apply the pack: copy the pack content, get the pinned external releases into `vendor/` and verify their checksums (REQ-LIC-3), write the pack outcomes into the decision file, and create an ODR draft for each one. Keep the baseline rules in the staging folder until Phase 1 (REQ-PACK-2).

**Acceptance:** a repository created with `--pack financial-services` passes `scripts/ci-run pr`. A pack with a `TBD-BEFORE-STAGE-A9` value fails the pack release check. The worked-example fixture passes the tests of the [financial-services Phase 0 build](./domains/financial-services/phase-0-build.md), Stage 5.

### Stage A10: Agent skills and agents

**Specification:** [Agent skills and agents design specification](./agent-skills-design-spec.md) (D-45 to D-48).

**Actions:**

1. Write `AGENTS.md` with the ground rules, the CLIs, the folder ownership, and the writing standard (REQ-PKG-6).
2. Build the source of each Tier 1 and Tier 2 skill in `source/skills/onto-*/`, with its scripts, references, assets, output schema for headless runs, and acceptance cases (REQ-SKL-1 to REQ-SKL-3).
3. Add the source extractors to the toolkit image, with the framework patterns. Build the source model writer, the coverage report, and the contract tests of the extractor plug-in interface (D-48, agent skills Section 5, REQ-SRC-7, REQ-SRC-8).
4. Write the agent sources in `source/agents/` and `targets.yaml`. Build `onto-agent render` with the folder selection of REQ-PKG-3, the lock file `governance/agents.lock`, and the target-specific fields (REQ-PKG-1 to REQ-PKG-7, REQ-AGD-1).
5. Build `onto-agent run` with the runner adapter for Claude Code, the Grok Build terminal app, and GitHub Copilot, the input bundle, the output validation, and the reuse of completed runs (D-47, REQ-HL-8). Write the runner image recipe in `source/pipelines/agent-runner/` (REQ-HL-7). The reference runner adapter is off.
6. Add the pipeline `agents` to `scripts/ci-run`, and the optional wrappers `ci/github/agents.yml` and `ci/jenkins/Jenkinsfile.agents` (Governance REQ-CI-2).
7. Add the sample sources and the sample glossary to the reference fixture (REQ-EVAL-2).
8. Put the sources of the skills for framework maintainers in `source/skills/framework-*/` of the distribution repository, and render them for the coding agents of the maintainers. Move `framework-build-stage` and `framework-review-stage` from `.claude/skills/` to `source/skills/` (Section 4.1). After the render, the maintainers see each skill once (REQ-PKG-3).

**Acceptance:**

- Each skill passes its acceptance cases with at least one coding agent (REQ-EVAL-1, REQ-EVAL-4).
- For each combination of selected coding agents in agent skills Section 3.2, `onto-agent render` generates the folders of the table there. Claude Code, the two Grok Build apps, and GitHub Copilot each discover every skill and agent once (REQ-PKG-3, REQ-EVAL-3). Before the first release, the discovery folders of each app are confirmed and `targets.yaml` is corrected where a vendor changed them.
- When a coding agent is removed from Q36, the next render removes only the files that it generated for it (REQ-PKG-4).
- A generated file that differs from the render of its source fails `scripts/ci-run pr` (REQ-PKG-5, REQ-AGD-1).
- With the reference runner adapter, `onto-agent run` does nothing and exits with code 0. With a configured runner, an invalid output does not reach the repository, a run over the time limit writes a work item, a second run on the same input bundle returns the first result, and a draft pull request is opened by the bot identity, which cannot approve it (REQ-HL-4, REQ-HL-6, REQ-HL-8, REQ-HL-9).
- The distribution contains no coding-agent CLI. The runner image recipe builds a runner image for each of the three runners: Claude Code, the Grok Build terminal app, and GitHub Copilot (REQ-HL-7).
- `onto-from-code` does not run, build, or connect to anything in the sample sources, and it skips a sample file that holds a test secret (REQ-SRC-2, REQ-SRC-4).
- The coverage report lists each sample file as recognized or skipped, with the reason (REQ-SRC-7).
- A sample plug-in extractor that writes a valid source model passes the contract tests and is used. One that writes an invalid source model is rejected (REQ-SRC-8).

### Stage A11: Template release

**Actions:**

1. Version the template and each pack (D-44, Governance Table 25-5). Write the release notes, with the supported template versions.
2. Build `onto-gov upgrade` and `governance/template.lock` (Governance Section 25.7).
3. Run the template self-test (`onto-gov selftest`): create one repository with each pack and one with no pack, and run `scripts/ci-run pr` in each. Run the discovery check and the acceptance cases of the skills (REQ-EVAL-3).
4. For each pack, confirm and record the license of each pinned external release, for example FIBO and the OMG Commons Ontology Library (Governance REQ-LIC-4). Confirm that no pack contains external ontology files (REQ-LIC-3).
5. The owner merges the integration branch into the release branch (REQ-RUN-4). Steps 5 and 6 run in `tools/release/publish`, a local script that needs no CI service. It runs `tools/check` and the release pipeline on the release commit first (Governance REQ-CI-5), and reads credentials from environment variables or the Git credential helper (REQ-RUN-3). Tag the release on the release branch of the distribution repository. Build the toolkit image from the recipe and publish it to `{image-registry}` with the template version (REQ-DIST-3).
6. Copy `bootstrap-build/` at the release tag to `{template-repository}`, commit and tag it with the template version, and mark it as a GitHub template repository, under the Apache License, Version 2.0 (Q32, REQ-DIST-1). At the first release, the framework owner sets `{template-repository}` and `{image-registry}` (D-49).

**Acceptance:**

- `scripts/ci-run pr` passes in every self-test repository.
- The content of `{template-repository}` at the release tag is the same as `bootstrap-build/` at the release tag of the distribution repository (REQ-DIST-1).
- The published toolkit image has the digest that the release notes give, and it contains the license texts (REQ-DIST-3).
- A repository made with **Use this template** from `{template-repository}`, then `onto-gov init`, passes `scripts/ci-run pr` with the published image.
- The release notes list the framework version, the template version, the toolkit image digest, the tool versions, the packs and their versions, the supported template versions, and the coding agents and versions that ran the skill acceptance cases.
- Upgrade test: a repository made from the previous template version (for the first release, from a pre-release build), with enterprise content and decisions added, is upgraded to the new version. It keeps all enterprise-owned content and passes `scripts/ci-run pr`. A local change to a template-owned file stops the upgrade for that file and is reported (REQ-UPG-4). A new check is advisory (REQ-UPG-6).
- Rendering test: the upgrade test repository has a base other than `https://onto.example/`. The upgrade renders the new template files with that base and reports no false local change (REQ-UPG-8).

## 5. Out of scope

- Enterprise adapters. Each enterprise builds them in Track B.
- Enterprise content and enterprise decisions.
- Phase 1 and later builds.
- The runtime platform. The template gives the runtime contract tests only.

## 6. Risks and controls

| Risk | Control |
|---|---|
| The template works only with GitHub | The CLIs have no CI dependency. The optional CI wrappers only call `scripts/ci-run` (Governance REQ-CI-2). |
| No CI service runs the checks (for example, GitHub Actions is disabled) | Every check runs through `scripts/ci-run` or `tools/check` (REQ-CI-1). Git hooks run them on each push. The review runs them again on the last commit, and the release runs them on the released commit (REQ-CI-4, REQ-CI-5). |
| A reference adapter is used in production by mistake | `onto-gov phase check 1` reports each workflow that still uses a reference adapter. The enterprise accepts or replaces it. |
| JVM and Python tools drift | One toolkit image with pinned versions (REQ-CTL-4). |
| A pack drifts from the framework | The template self-test runs each pack fixture on every template change. |
| A fast reasoner passes a module that it cannot reason about completely | Profile split, profile test, and the rules of Test Design Specification Section 11. |
| A coding agent changes where it reads skills or agents | The self-test checks the discovery in each supported coding agent before each release (REQ-EVAL-3). |
| An agent writes outside its scope, or follows instructions in external text | Repository controls enforce the write scope (REQ-AGD-3). External text is data (REQ-AI-5). The source harvester writes candidate pull requests only. |
| Invented values in the template | The template ships decisions and defaults only from the register. All enterprise values stay undecided. |

## 7. Source specifications

- [Decision register](./decisions.md)
- [Governance and Tooling Design Specification](./governance-tooling-design-spec.md), Sections 11, 12, 20, 22, 25, and Appendices B, D, E, F, G
- [Ontology Design Specification](./ontology-design-spec.md), Sections 7, 9, 11, 13, 18, and Appendices A to E
- [Test Design Specification](./test-design-spec.md)
- [Repository Design Specification](./repository-design-spec.md)
- [Financial-services pack](./domains/financial-services/fs-domain-spec.md)
