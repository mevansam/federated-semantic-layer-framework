# Runbook: Stage A7: Release and documentation

| Item | Value |
|---|---|
| Plan | [bootstrap-build-plan.md – Stage A7](../bootstrap-build-plan.md#stage-a7-release-and-documentation) (the plan wins when this runbook disagrees) |
| Depends on | A6 |
| Branch | From the setting `stage_branch_pattern` of `build-settings.yaml`, with `{stage}` = `a7` and `{slug}` = `release-tooling` (for example `build/a7-release-tooling`). Start it from the integration branch. |
| Pull request | Into the integration branch (setting `integration_branch`), when `review_mode` is `pull-request`. Title: `Stage A7: Release and documentation` |
| Allowed paths | `bootstrap-build/source/`, and `docs/build/build-state.yaml`, `docs/build/framework-inputs.yaml`, `docs/build/build-settings.yaml` |

**Purpose.** Build `onto-release assemble` and `verify`, the agent views, and `onto-docs build`.

## 1. Interview

This stage needs no input from the owner. Confirm with the owner that the stage can start.

## 2. Read

Read only these sections:

- [Governance Section 9 (release process)](../governance-tooling-design-spec.md#9-release-process)
- Check V-39 (Governance, check catalog)
- [Governance WP-G11](../governance-tooling-design-spec.md#wp-g11-release-publisher-agent-views-and-catalog-apis)
- [Governance WP-G12](../governance-tooling-design-spec.md#wp-g12-documentation-portal)

## 3. Checkpoints

Commit after each checkpoint passes (`git commit -s`), and record it in the build state.

| # | Checkpoint | Build | Command |
|---|---|---|---|
| 1 | onto-release | `assemble` and `verify`, with V-39 and the agent views. | `bootstrap-build/scripts/accept a7 release` |
| 2 | onto-docs | `build` from a release. | `bootstrap-build/scripts/accept a7 docs` |

## 4. Acceptance

Each condition comes from the plan. Write one test for each condition in `bootstrap-build/source/tests/acceptance/a7/`, and name the condition number in the test. Run all of them with `bootstrap-build/scripts/accept a7`.

| # | Condition (from the plan) |
|---|---|
| 1 | A release of the reference fixture is assembled and verified. |
| 2 | A release candidate with a fixture module fails V-39. |
| 3 | The documentation site is generated from the release. |

Also run the repository checks before the hand-over: the commands of the CI workflows of this repository (`.github/workflows/`), for example `python -m pytest tools -q` and `python tools/catalog-generator/generate_catalog.py --check`. Record each acceptance condition, its command, and its result in `build-state.yaml` (plan REQ-RUN-6). Only the owner can defer a condition.

## 5. Stop and ask the owner when

- an answer of the interview is missing or does not validate;
- a command fails two times for the same cause;
- this runbook and the plan disagree, or a specification is wrong or incomplete (propose a fix for a working set);
- the work needs a path outside the allowed paths, or a value that no input, decision, or specification gives.

## 6. Done

Set `status: review` and open the pull request (or, with `review_mode: local`, tell the owner that the stage branch is ready). The owner merges it into the integration branch only after the review recommends the merge. The stage is `done` when the owner merges it. The next stage in the order is **A8**.
