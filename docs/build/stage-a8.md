# Runbook: Stage A8: Workflows and reference adapters

| Item | Value |
|---|---|
| Plan | [bootstrap-build-plan.md – Stage A8](../bootstrap-build-plan.md#stage-a8-workflows-and-reference-adapters) (the plan wins when this runbook disagrees) |
| Depends on | A1, A7 |
| Branch | From the setting `stage_branch_pattern` of `build-settings.yaml`, with `{stage}` = `a8` and `{slug}` = `workflows` (for example `build/a8-workflows`). Start it from the integration branch. |
| Pull request | Into the integration branch (setting `integration_branch`), when `review_mode` is `pull-request`. Title: `Stage A8: Workflows and reference adapters` |
| Allowed paths | `bootstrap-build/source/libs/adapters/`, `bootstrap-build/source/libs/workflows/`, `bootstrap-build/registries/`, `bootstrap-build/inbox/`, `bootstrap-build/source/tests/`, and `docs/build/build-state.yaml`, `docs/build/framework-inputs.yaml`, `docs/build/build-settings.yaml` |

**Purpose.** Build the adapter interfaces, the file-based reference adapters, the contract tests, and the workflows.

## 1. Interview

Ask one question at a time. Give the recommended answer first. Record each answer before the next question.

| # | Question | Recommended answer | Why the stage needs it | Record in | Validate |
|---|---|---|---|---|---|
| 1 | Can the agent use a test GitHub repository for the contract tests of the GitHub source control adapter? | Yes: a private, empty repository of the owner, with a token in the environment variable `GITHUB_TOKEN`. Never in a file. | The contract tests of the GitHub adapter need a real repository. Without one, they run against recorded responses only, and the build state records the gap. | framework-inputs: `github_test_repository` (the name only) | The agent lists the repository with the token, and the owner confirms the name. |

## 2. Read

Read only these sections:

- [Governance Section 25.3 (Table 25-3, workflows)](../governance-tooling-design-spec.md#253-workflows-that-need-enterprise-systems)
- [Governance Section 25.4 (Table 25-4, adapters)](../governance-tooling-design-spec.md#254-adapter-interfaces)
- [Governance Appendix H (file formats of the reference adapters)](../governance-tooling-design-spec.md#appendix-h-file-formats-of-the-decision-catalog-the-reference-adapters-and-the-locks)
- Governance REQ-CTL-1 to REQ-CTL-7 (search for the identifiers)

## 3. Checkpoints

Commit after each checkpoint passes (`git commit -s`), and record it in the build state.

| # | Checkpoint | Build | Command |
|---|---|---|---|
| 1 | Interfaces | Each adapter interface of Table 25-4 in `source/libs/adapters/<interface>/`. | `bootstrap-build/scripts/accept a8 interfaces` |
| 2 | Reference adapters and contract tests | The file-based reference adapter and the contract tests of each interface; the GitHub source control adapter. | `bootstrap-build/scripts/accept a8 adapters` |
| 3 | Workflows | The workflows of Table 25-3 in `source/libs/workflows/`, on the interfaces only. | `bootstrap-build/scripts/accept a8 workflows` |

## 4. Acceptance

Each condition comes from the plan. Write one test for each condition in `bootstrap-build/source/tests/acceptance/a8/`, and name the condition number in the test. Run all of them with `bootstrap-build/scripts/accept a8`.

| # | Condition (from the plan) |
|---|---|
| 1 | Each reference adapter passes its contract tests. |
| 2 | Each workflow runs end to end with the reference adapters, on a laptop and in CI. |
| 3 | A second run of a workflow with the same input gives no second output (REQ-CTL-6). |

Also run the repository checks before the hand-over: the commands of the CI workflows of this repository (`.github/workflows/`), for example `python -m pytest tools -q` and `python tools/catalog-generator/generate_catalog.py --check`. Record each acceptance condition, its command, and its result in `build-state.yaml` (plan REQ-RUN-6). Only the owner can defer a condition.

## 5. Stop and ask the owner when

- an answer of the interview is missing or does not validate;
- a command fails two times for the same cause;
- this runbook and the plan disagree, or a specification is wrong or incomplete (propose a fix for a working set);
- the work needs a path outside the allowed paths, or a value that no input, decision, or specification gives.

## 6. Done

Set `status: review` and open the pull request (or, with `review_mode: local`, tell the owner that the stage branch is ready). The owner merges it into the integration branch only after the review recommends the merge. The stage is `done` when the owner merges it. The next stage in the order is **A9**.
