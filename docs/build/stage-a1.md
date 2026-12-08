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
| 3 | Which image reference does the template CI use before the first release? | A local tag, `onto-toolkit:dev`, that CI builds from the recipe. No registry is used before Stage A11. | The image is published only at Stage A11 (REQ-DIST-3). Enterprise copies use the published digest (REQ-DIST-4). | build-state: `inputs.dev_image` | A tag name. |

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

## 3. Checkpoints

Commit after each checkpoint passes (`git commit -s`), and record it in the build state.

| # | Checkpoint | Build | Command |
|---|---|---|---|
| 1 | Layout | Create the enterprise repository layout in `bootstrap-build/`, with a `README.md` in each top folder that states its purpose from the directory responsibilities. | `bootstrap-build/scripts/accept a1 layout` (after checkpoint 2; until then, a folder listing compared with the layout) |
| 2 | Toolkit image and test runner | Write the recipe in `source/pipelines/toolkit-image/` with the components of Table 25-2 and the lock file. Write `scripts/accept <stage> [<checkpoint>]`: it builds `onto-toolkit:dev` when it is missing and runs `pytest source/tests/acceptance/<stage>` in the image (only the tests of the checkpoint when one is given). | `bootstrap-build/scripts/accept a1 image` |
| 3 | onto-gov init, rebase, selftest | `init --pack [--base]` with rendering of `{base}`, `template.lock` (Appendix H.6), and the removal of `packs/`; `rebase --to`; `selftest` (REQ-DIST-5). | `bootstrap-build/scripts/accept a1 init` |
| 4 | onto-gov decisions and gates | `decisions check`, `phase check`, `config build`, `config validate`, `odr new`, with the catalog of Stage A0. | `bootstrap-build/scripts/accept a1 gates` |
| 5 | Registry and owners | The file-based registry; `governance/owners.yaml` (Appendix H.2); `owners check` and `owners build`. | `bootstrap-build/scripts/accept a1 owners` |
| 6 | Third-party notices and license check | Generate the notices from the lock file; the license allowlist check (REQ-LIC-2). | `bootstrap-build/scripts/accept a1 licenses` |
| 7 | CI workflows | GitHub Actions workflows for pull requests, integration builds, and releases, as thin wrappers around the CLIs; the state detection of REQ-DIST-5. | `bootstrap-build/scripts/accept a1 ci` |

## 4. Acceptance

Copied from the plan. Write one test for each condition in `bootstrap-build/source/tests/acceptance/a1/`, and name the condition in the test. Run all of them with `bootstrap-build/scripts/accept a1`.

> - `onto-gov init --pack none` creates a repository whose CI passes on an empty model.
> - `onto-gov phase check 0` fails closed on an empty decision file and lists every missing record, Critical records first (REQ-GATE-1).
> - With no decision file, a prepared step that needs P-20 runs in the template CI without its own time limit and reports that the budget is undecided (REQ-CFG-5).
> - `onto-gov init --base https://example.org/` renders a prepared template file that holds the token `{base}` with that base, and `onto-gov rebase` changes it before the Stage 1 gate and refuses after it (REQ-UPG-8, REQ-UPG-9).
> - `onto-gov owners check` runs without access to an enterprise system (REQ-OWN-1).
> - In a repository without `governance/template.lock`, CI runs only `onto-gov selftest`, does not change the repository, and passes. The summary states that the next step is `onto-gov init`. After `init`, CI runs the full pipeline (REQ-DIST-5).
> - `onto-gov config build` refuses an outcome without an ODR.
> - A tool that needs an undecided value stops with exit code 2. A tool does not stop because a parameter of another step is undecided (REQ-CFG-4).
> - The third-party notices file lists every component of the toolkit image with its license. A component with a license outside the allowlist fails the build.

## 5. Stop and ask the owner when

- an answer of the interview is missing or does not validate;
- a command fails two times for the same cause;
- this runbook and the plan disagree, or a specification is wrong or incomplete (propose a fix for a working set);
- the work needs a path outside the allowed paths, or a value that no input, decision, or specification gives.

## 6. Done

Set `status: review` and open the pull request (or, with `review_mode: local`, tell the owner that the stage branch is ready). The stage is `done` when the owner merges it into the integration branch. The next stage in the order is **A4**.
