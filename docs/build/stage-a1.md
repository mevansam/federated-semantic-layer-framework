# Runbook: Stage A1: Skeleton, toolkit image, onto-gov, and CI

| Item | Value |
|---|---|
| Plan | [bootstrap-build-plan.md – Stage A1](../bootstrap-build-plan.md#stage-a1-skeleton-toolkit-image-onto-gov-and-ci) (the plan wins when this runbook disagrees) |
| Depends on | A0 |
| Branch | From the setting `stage_branch_pattern` of `build-settings.yaml`, with `{stage}` = `a1` and `{slug}` = `skeleton` (for example `build/a1-skeleton`). Start it from the integration branch. |
| Pull request | Into the integration branch (setting `integration_branch`), when `review_mode` is `pull-request`. Title: `Stage A1: Skeleton, toolkit image, onto-gov, and CI` |
| Allowed paths | `bootstrap-build/`, and `docs/build/build-state.yaml`, `docs/build/framework-inputs.yaml`, `docs/build/build-settings.yaml` |

**Purpose.** Create the enterprise repository layout, the toolkit image recipe, `onto-gov`, the file-based registry, the license check, and the CI workflows of the template.

## 1. Interview

Ask one question at a time. Give the recommended answer first. Record each answer before the next question.

| # | Question | Recommended answer | Why the stage needs it | Record in | Validate |
|---|---|---|---|---|---|
| 1 | Which Python and which base image does the toolkit image use? | The newest Python release that every Python component of Governance Table 25-2 supports, on a slim Debian base image. The lock file records the exact versions. | The specifications pin versions in the lock file (REQ-CTL-4), not in the text. The agent proposes the versions after it checks the support of each component, and the owner confirms them. | build-state: `inputs.python_base` | The owner confirms the versions that the agent proposes. |
| 2 | Which Java runtime does the toolkit image use? | A long-term-support JDK release that ROBOT, ELK, HermiT, FEEL-Scala, and DMN-Scala all support. The lock file records the exact version. | The JVM runner (Stage A2) and the generators (Stage A3) need one Java runtime for all JVM tools. | build-state: `inputs.java_runtime` | The owner confirms the version that the agent proposes. |
| 3 | Which licenses may a component of the toolkit image have (the license allowlist)? | The smallest list that covers the components of Governance Table 25-2: permissive licenses (for example Apache-2.0, MIT, BSD-3-Clause, PSF-2.0) and each weak-copyleft license that a component needs (for example LGPL for HermiT, REQ-LIC-2, and GPL-2.0 with the Classpath Exception for the Java runtime). No strong-copyleft license. Before you answer, the agent lists each component of Table 25-2 with its license and the source of that information. | The license check of the template fails a component with another license. No component is exempt (REQ-LIC-2). Later stages add components (REQ-RUN-5); a new license needs a new answer. | framework-inputs: `license_allowlist` | A list of SPDX license identifiers. For each one, the agent names the component that needs it. |
| 4 | Which image reference does the template CI use before the first release? | A local tag, `onto-toolkit:dev`, that CI builds from the recipe. No registry is used before Stage A11. | The image is published only at Stage A11 (REQ-DIST-3). Enterprise copies use the published digest (REQ-DIST-4). | build-state: `inputs.dev_image` | A tag name. |

## 2. Read

Read only these sections:

- [Repository Design Specification: enterprise repository layout and directory responsibilities](../repository-design-spec.md#enterprise-repository-layout)
- [Governance Section 25.2 (Tables 25-1 and 25-2)](../governance-tooling-design-spec.md#252-standalone-tools-and-clis)
- [Governance Section 25.6](../governance-tooling-design-spec.md#256-decision-file-and-phase-gate)
- [Governance Section 25.7 (REQ-UPG-1, REQ-UPG-8, REQ-UPG-9)](../governance-tooling-design-spec.md#257-template-versions-and-upgrade)
- [Governance Section 25.5 (REQ-DIST-4, REQ-DIST-5, REQ-LIC-2)](../governance-tooling-design-spec.md#255-what-the-distribution-contains)
- [Governance Appendix G (decision file schema)](../governance-tooling-design-spec.md#appendix-g-decision-file-schema)
- [Governance Appendix H (file formats)](../governance-tooling-design-spec.md#appendix-h-file-formats-of-the-decision-catalog-the-reference-adapters-and-the-locks)
- Governance REQ-CFG-1 to REQ-CFG-5, REQ-OWN-1, REQ-OWN-2, REQ-CTL-4 (search for the identifiers)
- [Governance REQ-CI-1 to REQ-CI-5 (pipelines without a CI service)](../governance-tooling-design-spec.md#251-principles)

## 3. Checkpoints

Commit after each checkpoint passes (`git commit -s`), and record it in the build state.

| # | Checkpoint | Build | Command |
|---|---|---|---|
| 1 | Layout | Create the enterprise repository layout in `bootstrap-build/`, with a `README.md` in each top folder that states its purpose from the directory responsibilities. | `bootstrap-build/scripts/accept a1 layout` (after checkpoint 2; until then, a folder listing compared with the layout) |
| 2 | Toolkit image and test runner | Write the recipe in `source/pipelines/toolkit-image/` with the Stage A1 components of plan REQ-RUN-5 only, and the lock file. The lock file gives the base image with its digest, the exact Python and Java versions, and the exact version and license of each library. The recipe uses the same references; a test compares them. Write `scripts/accept <stage> [<checkpoint>]`: it builds `onto-toolkit:dev` when it is missing and runs `pytest source/tests/acceptance/<stage>` in the image (only the tests of the checkpoint when one is given). | `bootstrap-build/scripts/accept a1 image` |
| 3 | onto-gov init, rebase, selftest | `init --pack [--base]` with rendering of `{base}`, `template.lock` (Appendix H.6), and the removal of `packs/`; `rebase --to`; `selftest` (REQ-DIST-5). | `bootstrap-build/scripts/accept a1 init` |
| 4 | onto-gov decisions and gates | `decisions check`, `phase check`, `config build`, `config validate`, `odr new`, with the catalog of Stage A0. | `bootstrap-build/scripts/accept a1 gates` |
| 5 | Registry and owners | The file-based registry; `governance/owners.yaml` (Appendix H.2); `owners check` and `owners build`. | `bootstrap-build/scripts/accept a1 owners` |
| 6 | Third-party notices and license check | Generate the notices from the lock file; the license allowlist check with the allowlist of `framework-inputs.yaml` (REQ-LIC-2). The check has no exemption: the runtimes are checked too. | `bootstrap-build/scripts/accept a1 licenses` |
| 7 | Pipelines, hooks, and CI wrappers | `scripts/ci-run` with the pipelines `pr`, `integration`, and `release`, the state detection of REQ-DIST-5, and the run report (REQ-CI-1, REQ-CI-3, REQ-CI-5); the Git hooks of `scripts/hooks/` and `onto-gov hooks install` (REQ-CI-4); the optional wrappers `ci/github/` and `ci/jenkins/`, which only call `scripts/ci-run`, and `onto-gov ci install` (REQ-CI-2). Do not create `bootstrap-build/.github/workflows/`. | `bootstrap-build/scripts/accept a1 ci` |

## 4. Acceptance

Each condition comes from the plan. Write one test for each condition in `bootstrap-build/source/tests/acceptance/a1/`, and name the condition number in the test. Run all of them with `bootstrap-build/scripts/accept a1`.

| # | Condition (from the plan) |
|---|---|
| 1 | `onto-gov init --pack none` creates a repository in which `scripts/ci-run pr` passes on an empty model, with no CI service. |
| 2 | Each wrapper in `ci/` only calls `scripts/ci-run`. A new repository has no file in `.github/workflows/` until `onto-gov ci install github` puts the wrapper there. |
| 3 | After `onto-gov hooks install`, a push stops when `scripts/ci-run pr` fails. Each run writes a run report with the commit and the image digest (REQ-CI-3). |
| 4 | `onto-gov phase check 0` fails closed on an empty decision file and lists every missing record, Critical records first (REQ-GATE-1). |
| 5 | With no decision file, a prepared step that needs P-20 runs in `scripts/ci-run pr` without its own time limit and reports that the budget is undecided (REQ-CFG-5). |
| 6 | `onto-gov init --base https://example.org/` renders a prepared template file that holds the token `{base}` with that base, and `onto-gov rebase` changes it before the Stage 1 gate and refuses after it (REQ-UPG-8, REQ-UPG-9). |
| 7 | `onto-gov owners check` runs without access to an enterprise system (REQ-OWN-1). |
| 8 | In a repository without `governance/template.lock`, `scripts/ci-run` runs only `onto-gov selftest`, does not change the repository, and passes. The summary states that the next step is `onto-gov init`. After `init`, it runs the full pipeline (REQ-DIST-5). |
| 9 | `onto-gov config build` refuses an outcome without an ODR. |
| 10 | A tool that needs an undecided value stops with exit code 2. A tool does not stop because a parameter of another step is undecided (REQ-CFG-4). |
| 11 | The third-party notices file lists every component of the toolkit image with its license. A component with a license outside the allowlist fails the build. No component is exempt from the check. |
| 12 | The recipe and the lock file give the same base image digest, and each component in the lock file has an exact version. |

Also run `tools/check` before the hand-over (from Stage A0 on), and record its result and the commit that it ran on in `repository_checks`. No step needs a CI service (Governance REQ-CI-1). Never skip the Git hooks (`--no-verify`). Record each acceptance condition, its command, and its result in `build-state.yaml` (plan REQ-RUN-6). Only the owner can defer a condition.

## 5. Stop and ask the owner when

- an answer of the interview is missing or does not validate;
- a command fails two times for the same cause;
- this runbook and the plan disagree, or a specification is wrong or incomplete (propose a fix for a working set);
- the work needs a path outside the allowed paths, or a value that no input, decision, or specification gives.

## 6. Done

Set `status: review` and open the pull request (or, with `review_mode: local`, tell the owner that the stage branch is ready). The owner merges it into the integration branch only after the review recommends the merge. The stage is `done` when the owner merges it. The next stage in the order is **A4**.
