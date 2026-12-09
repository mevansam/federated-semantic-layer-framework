# Federated Semantic Layer Framework

A domain-neutral framework to build and govern an enterprise ontology-based semantic layer with federated ownership. Domain teams own their ontologies, rules, and data bindings. A common tooling layer validates and governs every change.

The distribution has three parts:

- **Specifications** in [`docs/`](./docs/README.md). They define the ontology design, the governance and tooling, the tests, the repository layout, the agent skills, and the decisions.
- **The bootstrap-build template** in `bootstrap-build/`. It is the base repository of every enterprise: the CLIs, the toolkit image, the pipeline command `scripts/ci-run` with Git hooks and optional CI wrappers, the reference adapters, the agent skills, and the reference fixture.
- **Domain packs**, for example [financial services](./docs/domains/financial-services/fs-domain-spec.md). A pack makes the industry decisions of Phase 0 in advance (foundation ontology, industry ontology, core extension, baseline rules).

> **Status.** The specifications are at version 4.2, and all framework decisions are made. The template is not built yet. [Part 2](#part-2-create-the-distribution-track-a) tells how to build it. [Part 1](#part-1-bootstrap-an-enterprise-repository-track-b) applies after the first template release.

## Contents

- [Two tracks](#two-tracks)
- [Part 1: Bootstrap an enterprise repository (Track B)](#part-1-bootstrap-an-enterprise-repository-track-b)
- [Part 2: Create the distribution (Track A)](#part-2-create-the-distribution-track-a)
- [Repository layout](#repository-layout)
- [License and contributions](#license-and-contributions)

## Two tracks

| Track | Who | What | Guide |
|---|---|---|---|
| A: Create the distribution | Framework maintainers | Build the bootstrap-build template one time, for all enterprises and industries. Release new versions. | [Bootstrap build plan](./docs/bootstrap-build-plan.md) |
| B: Bootstrap an enterprise repository | Each enterprise | Create a repository from the template, make the Phase 0 decisions, and then run Phase 1 and later phases | [Adopter phase guide](./docs/adopter-phase-guide.md) |

The template contains no enterprise content, no enterprise adapters, and no Phase 1 or later builds. Each enterprise adds these in Track B.

---

## Part 1: Bootstrap an enterprise repository (Track B)

### Before you start

You need:

- A release of the template, published as a GitHub template repository (Part 2, step 6).
- A GitHub organization for the enterprise repository. No CI service is necessary: every check runs with `scripts/ci-run` on a laptop or a build machine. When your organization allows GitHub Actions or Jenkins, `onto-gov ci install` adds a wrapper that calls the same command.
- A container runtime, and the toolkit image of the template version. Every CLI runs in the toolkit image. Each template release publishes the image and gives its digest. Your enterprise can use the published image, mirror it to its own registry, or build it from the recipe in `source/pipelines/toolkit-image/` (decision Q22).
- The people of Phase 0: a sponsor; an interim council, which accepts the Stage 0 decisions until the semantic governance council is chartered in Stage 1; the standards governance team, the platform team, and the first domain owners ([adopter phase guide](./docs/adopter-phase-guide.md), Section 2).
- Optional: Claude Code, Grok Build (desktop app, formerly Cursor, or terminal app), or GitHub Copilot, to use the agent skills of the template.

### Step 1: Select a domain pack

Select the domain pack of your industry, or select `none` (decision Q29).

| Pack | Use it when | What it decides for you |
|---|---|---|
| `financial-services` | Banking, wealth, insurance, and capital markets | FIBO and the OMG Commons Ontology Library, the `corefs` core extension, the financial-services baseline rules, and the financial-services fixture ([Phase 0 build](./docs/domains/financial-services/phase-0-build.md)) |
| `none` | Any other industry | Nothing. You select the foundation ontology (Q27) and the industry ontologies (Q28) in Stage 0 ([Ontology Design Specification](./docs/ontology-design-spec.md), Section 8.3). |

### Step 2: Create the repository from the template

This step is the first step of Phase 0, Stage 0.

1. On GitHub, open the template repository and select **Use this template**. Create `{org}/{enterprise-repository}`. `scripts/ci-run pr` only runs the template self-test and states that the repository is not initialized. If your enterprise does not use GitHub, clone `{template-repository}` at the release tag and push it to your own source control instead (decision Q21).
2. Clone the new repository.
3. Get the published toolkit image with the digest of the release notes, and make a short alias for it. You use the published image until Stage 2 decides where your image comes from (Q22). In the examples below, every `onto-*` command runs in the toolkit image:

   ```bash
   alias onto='docker run --rm -v "$PWD":/work -w /work {image-registry}/{toolkit-image}@{digest}'
   ```

4. Initialize the repository with the pack and your enterprise base IRI (decision PH-01):

   ```bash
   onto onto-gov init --pack financial-services --base https://{your-domain}/   # or: --pack none
   ```

   If PH-01 is not decided yet, leave out `--base`. `init` then uses the illustrative base `https://onto.example/`, and you run `onto-gov rebase --to <PH-01>` in Stage 1. `init` renders the template files with the base, applies the pack, writes `governance/decisions.yaml` with the pack outcomes, writes `governance/template.lock`, gets the pinned external ontology releases into `vendor/`, and removes the `packs/` folder.

5. Run `onto-gov hooks install`, so that each push runs `scripts/ci-run pr`. Commit and push. `scripts/ci-run` now finds `governance/template.lock` and runs the full pipeline. It must pass on the empty model.

### Step 3: Run Phase 0

Phase 0 has six stages, 0 to 5. Each stage ends at a gate: `onto-gov phase check 0 --stage <n>` fails until every Phase 0 record of stages 0 to `n` has an outcome, a decision date, and an ODR in `governance/decisions.yaml`. Every criticality counts. Criticality only sets the order of the work items.

| Stage | Work | Decisions of the stage | Main commands | Exit |
|---|---|---|---|---|
| 0. Decisions | Create and initialize the repository (Step 2). Make the Phase 0 decisions of Stage 0. With a pack, review the pack outcomes and make the enterprise decisions. Record each outcome with an ODR. The sponsor and the interim council accept the ODRs. | Q29, Q27 (decided by a pack), PH-01, Q21 | `onto-gov odr new`, `onto-gov decisions check` | `onto-gov phase check 0 --stage 0` passes |
| 1. Repository and governance foundation | If `init` ran before PH-01 was decided, re-render with `rebase`. Load the owners and groups, generate the code owner file, register the namespaces, charter the council (the charter confirms the Stage 0 ODRs), generate the governance configuration. Select the coding agents of your developers and render the skills. | Q23, P-03, Q17, Q36 | `onto-gov rebase`, `onto-gov owners build`, `onto-gov owners check`, `onto-gov config build`, `onto-agent render` | CI passes; `owners check` passes; `onto-gov phase check 0 --stage 1` passes |
| 2. Pipeline and adapters | Confirm or replace the source of the toolkit image. Run the template self-test with `scripts/ci-run` (and install a CI wrapper if you use a CI service, Q21). Select the adapter of each workflow, the test time budgets, and the sources that agent skills may read. | Q22, Q33, P-20, Q35 | `onto-gov config validate` | Each selected enterprise adapter passes its contract tests; `onto-gov phase check 0 --stage 2` passes |
| 3. Standards layer | Confirm the neutral core. Without a pack, choose the industry ontologies and decide on a core extension. Pin the external releases, decide the instance IRI policy, and build the extraction and alignment modules. | PH-02, PH-03, PH-08, PH-10, Q28, Q30 | `onto-check`, `onto-diff` | V-13 passes; no domain module uses an external IRI; `onto-gov phase check 0 --stage 3` passes |
| 4. Taxonomy hub | Register and ingest the partitioning taxonomy and the first lens schemes. Create the reference scheme areas (their owners and content come in Phase 1). | PH-04, PH-17 | `onto-tax` | V-19 and V-20 pass; `onto-gov phase check 0 --stage 4` passes |
| 5. Fixture | Run the reference fixture (and the pack fixture) with `scripts/ci-run pr` on every change. Decide the first domain, or record "deferred to Phase 1". | Q24 | `onto-test`, `onto-check release` | All in-scope checks pass; `onto-gov phase check 0 --stage 5` passes; `onto-gov phase check 1` lists the decisions that Phase 1 needs |

The [adopter phase guide](./docs/adopter-phase-guide.md), Section 3, gives each stage in full. With the financial-services pack, use the [financial-services Phase 0 build](./docs/domains/financial-services/phase-0-build.md). The [decision register](./docs/decisions.md), Section 4, lists every enterprise decision by phase and stage.

**Help from agent skills.** In Claude Code, Grok Build, or GitHub Copilot, the `onto-bootstrap` skill (or the `onto-phase-0-facilitator` agent) guides the decisions of each stage. It explains each question and the pack outcome, writes the decision file entry and the draft ODR, and runs the phase check. People still make and accept each decision. See the [agent skills and agents design specification](./docs/agent-skills-design-spec.md).

### Step 4: Plan Phase 1 and later phases

1. Copy the phase plan template of the [adopter phase guide](./docs/adopter-phase-guide.md), Section 5, to `docs/phase-1-plan.md`.
2. Fill it from your use-case register and the decisions that `onto-gov phase check 1` lists.
3. Build the enterprise adapters that Phase 1 needs (identity, work tracking, catalog, and others) behind the adapter interfaces. Each adapter must pass its contract tests.

Phase 1 and later builds are specific to your enterprise. They do not go back into the distribution.

### Keep the repository current

- **Template upgrades.** Run `onto onto-gov upgrade --to {version}`. Add `--pack-version {version}` to upgrade the pack too. The upgrade changes only template-owned and pack-owned files, and it opens one pull request. It stops on a template-owned file that you changed, and asks you to move the change to an extension point or an override ODR.
- **Headless agent runs.** Agent skills can also run without a person (`scripts/ci-run agents`), for example a review comment on each pull request. They are off until you decide Q34 (runner, model, triggers, and bot identity) and build the runner image from the template recipe. The template has optional wrappers for GitHub Actions and Jenkins.

### Command summary

| Task | Command |
|---|---|
| Create the repository content from the template | `onto-gov init --pack <pack> [--base <IRI>]` |
| Check the decision file | `onto-gov decisions check` |
| Check a phase gate | `onto-gov phase check <phase> [--stage <n>]` |
| Make a draft ODR | `onto-gov odr new` |
| Generate the governance configuration | `onto-gov config build` |
| Check the owners | `onto-gov owners check` |
| Generate the code owner file | `onto-gov owners build` |
| Re-render with the decided base IRI (until the Stage 1 gate) | `onto-gov rebase --to <IRI>` |
| Run the template self-test (`scripts/ci-run` does it before `init`) | `onto-gov selftest` |
| Run the checks of a pull request | `scripts/ci-run pr` |
| Install the Git hooks, or a CI wrapper | `onto-gov hooks install`, `onto-gov ci install github` |
| Generate the skill and agent files of your coding agents | `onto-agent render` |
| Upgrade the template or the pack | `onto-gov upgrade --to <version> [--pack-version <version>]` |

[Governance and Tooling Design Specification](./docs/governance-tooling-design-spec.md), Table 25-1, lists all CLIs and their commands.

---

## Part 2: Create the distribution (Track A)

The distribution is this repository: the specifications in `docs/`, and the template in `bootstrap-build/`. The [bootstrap build plan](./docs/bootstrap-build-plan.md) is the executable plan. It has twelve stages, A0 to A11. Each stage has actions and acceptance conditions.

### Before you start

- **Approval gate.** The plan needs the framework decisions of its Section 3. All of them are decided in version 4.2. A change to a framework decision is a change of the framework, in a new framework version.
- **Owner inputs.** The framework owner supplies these values on time ([bootstrap build plan](./docs/bootstrap-build-plan.md), Section 3): the value of `{framework-base}` before Stage A4, the rounding mode before Stage A3, the pinned FIBO and Commons releases at Stage A9, and the names `{template-repository}` and `{image-registry}` and the five draft CRV definitions before Stage A11. [`docs/build/framework-inputs.yaml`](./docs/build/framework-inputs.yaml) records each value.
- **Tools.** Git with a commit sign-off (`git commit -s`), a container runtime, and GitHub Actions. Stage A1 builds the toolkit image, so you do not install Python or JVM tools on your computer.
- **Working rules for the specifications.** Make each new version of the specifications in a new folder `docs/tmp/{MMDDYYYY-HHMM}/`. `docs/tmp/` is a working area: Git ignores it. When the owner approves a version, copy it in place to `docs/` and commit it. Record every decision in [`docs/decisions.md`](./docs/decisions.md) only.

### Step 1: Build the stages in order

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

| Stage | What it builds |
|---|---|
| A0 Setup | `bootstrap-build/`, the decision catalog generator, the sign-off check of this repository |
| A1 Skeleton, toolkit image, `onto-gov`, CI | The enterprise repository layout, the toolkit image with pinned versions, `onto-gov`, the file-based registry, the third-party notices and license check, `scripts/ci-run`, the Git hooks, and the optional CI wrappers |
| A2 Module checks, test runner, mapping runner | `onto-check` (module checks), `onto-test`, `onto-map` (RML mappings, call envelope, digests) |
| A3 Generators and converters | `onto-gen`, `onto-convert` |
| A4 Standards content | RTV, CRV, TLV, `ent`, the `nav:` vocabulary, the SHACL meta-shapes, the draft neutral core |
| A5 Reference fixture | The domain-neutral "service agreements" fixture, run by `scripts/ci-run pr` on every change |
| A6 Integration, graph, taxonomy, detection, impact | `onto-graph`, `onto-tax`, `onto-detect`, `onto-impact`, the integration build |
| A7 Release and documentation | `onto-release`, `onto-docs` |
| A8 Workflows and reference adapters | The workflows, the adapter interfaces, a file-based reference adapter for each, the adapter contract tests |
| A9 Domain packs | `bootstrap-build/packs/financial-services/`, applied by `init --pack` |
| A10 Agent skills and agents | `AGENTS.md`, the skill and agent sources, `onto-agent` (render, run, eval), the source extractors, the runner image recipe, the `agents` pipeline and its optional CI wrappers |
| A11 Template release | Versions, release notes, `onto-gov upgrade`, the self-test, the license checks, the publication |

For each stage:

1. Read the stage in the [bootstrap build plan](./docs/bootstrap-build-plan.md), and the specification sections that it names.
2. Build it in `bootstrap-build/`, in one or more pull requests with sign-off.
3. Make the acceptance conditions of the stage automated tests that `scripts/ci-run` runs.
4. Start a stage only when the stages that point to it in the diagram have passed their acceptance. The stage numbers are names, not the order: Stage A4 runs before Stage A2, because the module checks need the standards content.

Do not invent values. When a step needs an enterprise value, the template keeps a placeholder, and the tool stops with exit code 2 until the enterprise decides it.

### With a coding agent

A coding agent can build each stage with you. It interviews you for the inputs of the stage, one question at a time, builds the stage in checkpoints on its own branch, and opens a pull request into the integration branch that you choose. You review and merge it ([bootstrap build plan](./docs/bootstrap-build-plan.md), Section 4.1).

1. Open this repository in Claude Code, Grok Build (desktop app or terminal app), or GitHub Copilot. The agent reads [`AGENTS.md`](./AGENTS.md) and finds the skills in `.claude/skills/`.
2. Say "run the next build stage". The first time, the skill `framework-build-stage` asks the setup questions of [`docs/build/setup.md`](./docs/build/setup.md): the release branch, the integration branch (the build does not need to use the default branch), the stage branch pattern, the review mode, the coding agent and the models, and the local tools. It records them in [`docs/build/build-settings.yaml`](./docs/build/build-settings.yaml).
3. The skill reads [`docs/build/build-state.yaml`](./docs/build/build-state.yaml), selects the stage, and follows its runbook in [`docs/build/`](./docs/build/stage-a0.md).
4. Answer the questions. Each question has a recommended answer and the reason for it. The agent records your answers in `docs/build/framework-inputs.yaml` or `docs/build/build-state.yaml`.
5. Say "go" when the agent shows the plan of the stage. The agent creates the stage branch from the integration branch, and commits after each checkpoint passes.
6. When the agent opens the pull request, start a new session and say "review stage A<N>". The skill `framework-review-stage` runs the acceptance commands again and reports the findings.
7. Merge the pull request into the integration branch only after the review recommends the merge. The next session continues with the next stage. After Stage A11, merge the integration branch into the release branch before the publication.

The agent does not merge, push to the integration branch or the release branch, publish, or write a credential to a file. It stops and asks when a value is missing, when a command fails two times, or when a runbook and the plan disagree. After Stage A10, the other skills for framework maintainers (`framework-spec-maintenance`, `framework-new-domain-pack`, `framework-peer-review`) also help.

### Step 2: Add a domain pack (optional)

To add an industry, for example retail or healthcare:

1. Write the pack documents in `docs/domains/{pack}/`: the domain specification, the Phase 0 build, and `decisions.yaml` with the pack outcomes. Use the [financial-services pack](./docs/domains/financial-services/fs-domain-spec.md) as the model.
2. Build the pack content in `bootstrap-build/packs/{pack}/`: the core extension, the extraction specifications, and the pack fixture. A pack contains no external ontology files, only pinned release identifiers and checksums.
3. Confirm that a repository made with `onto-gov init --pack {pack}` passes `scripts/ci-run pr`.

The `framework-new-domain-pack` skill guides these steps after Stage A10.

### Step 3: Release the distribution

Stage A11 makes a release. Do these steps for each release:

1. **Version.** Give the template a semantic version and state the framework version that it implements. Give each pack its own version and state the template versions that it supports. The toolkit image has the version of the template.
2. **Upgrade path.** Write the migration step of each change to an enterprise-owned file format. Run the upgrade test from the previous template version.
3. **Self-test.** Create one repository with each pack and one with `--pack none`, and run `scripts/ci-run pr` in each. Run the discovery check and the acceptance cases of the agent skills in Claude Code, both Grok Build apps, and GitHub Copilot.
4. **Licenses.** Generate the third-party notices. Confirm and record the license of each external release that a pack pins. Confirm that no pack contains external ontology files.
5. **Release notes.** List the framework version, the template version, the toolkit image digest, the tool versions, the packs and their versions, the supported template versions, and the coding agents and versions that ran the skill acceptance cases.
6. **Publish.** Tag the release in this repository. Then:
   - Build the toolkit image from `source/pipelines/toolkit-image/` and publish it to `{image-registry}` with the template version. The image contains the license texts of its components and a link to the source of each LGPL component (HermiT). Put its digest in the release notes.
   - A GitHub template repository must be a full repository. Copy the content of `bootstrap-build/` at the release tag to the template repository `{template-repository}`, commit it with the template version, and tag it. Nobody changes the template repository directly.
   - In the GitHub settings of that repository, select **Template repository**.
   - Confirm that **Use this template** and `onto-gov init` give a repository in which `scripts/ci-run pr` passes with the published image.

   The [Governance and Tooling Design Specification](./docs/governance-tooling-design-spec.md), Section 25.5 (REQ-DIST-1 to REQ-DIST-4), defines the publication. The framework owner sets `{template-repository}` and `{image-registry}` at the first release (D-49).
7. **Announce.** Publish the release notes. Enterprises upgrade with `onto-gov upgrade --to {version}` when they choose.

---

## Repository layout

```text
federated-semantic-layer-framework/
  README.md                 this file
  LICENSE                   Apache License, Version 2.0
  NOTICE                    copyright notice
  CONTRIBUTING.md           contribution rules, with the Developer Certificate of Origin
  AGENTS.md                 rules for coding agents in this repository
  .claude/skills/           framework-build-stage, framework-review-stage (until Stage A10)
  docs/                     specifications (start with docs/README.md)
    build/                  stage runbooks, build state, owner inputs (Track A with a coding agent)
    domains/                domain pack documents, for example financial-services/
    tmp/                    working versions; ignored by Git
  bootstrap-build/          the template (built in Track A; not built yet)
    packs/                  domain pack content
```

The [Repository Design Specification](./docs/repository-design-spec.md) gives the full layout of the distribution repository and of an enterprise repository.

## License and contributions

Copyright Mevan Samaratunga. Licensed under the [Apache License, Version 2.0](./LICENSE). The license does not apply to the content that an enterprise makes with the template. See [NOTICE](./NOTICE) for third-party components and external ontologies.

Contributions need a Developer Certificate of Origin sign-off on each commit. See [CONTRIBUTING.md](./CONTRIBUTING.md).
