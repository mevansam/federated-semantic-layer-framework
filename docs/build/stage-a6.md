# Runbook: Stage A6: Integration, graph, taxonomy, detection, and impact

| Item | Value |
|---|---|
| Plan | [bootstrap-build-plan.md – Stage A6](../bootstrap-build-plan.md#stage-a6-integration-graph-taxonomy-detection-and-impact) (the plan wins when this runbook disagrees) |
| Depends on | A5 |
| Branch | From the setting `stage_branch_pattern` of `build-settings.yaml`, with `{stage}` = `a6` and `{slug}` = `integration` (for example `build/a6-integration`). Start it from the integration branch. |
| Pull request | Into the integration branch (setting `integration_branch`), when `review_mode` is `pull-request`. Title: `Stage A6: Integration, graph, taxonomy, detection, and impact` |
| Allowed paths | `bootstrap-build/source/`, and `docs/build/build-state.yaml`, `docs/build/framework-inputs.yaml`, `docs/build/build-settings.yaml` |

**Purpose.** Build `onto-check integration`, `onto-graph`, `onto-tax`, `onto-detect`, and `onto-impact`.

## 1. Interview

This stage needs no input from the owner. Confirm with the owner that the stage can start.

## 2. Read

Read only these sections:

- [Governance Section 12 (integration and enterprise checks)](../governance-tooling-design-spec.md#12-validation-checks)
- [Governance Section 13 (conflict detection)](../governance-tooling-design-spec.md#13-conflict-and-ambiguity-detection)
- [Governance Appendix F (semantic model build and load)](../governance-tooling-design-spec.md#appendix-f-semantic-model-build-and-load-design)
- [Ontology Section 14 (taxonomy hub)](../ontology-design-spec.md#14-taxonomy-hub)
- [Governance Section 19 (governance metadata model and key queries)](../governance-tooling-design-spec.md#19-governance-metadata-model)
- Graph load checks GL-01 to GL-17 (in Governance Appendix F)

## 3. Checkpoints

Commit after each checkpoint passes (`git commit -s`), and record it in the build state.

| # | Checkpoint | Build | Command |
|---|---|---|---|
| 1 | onto-check integration | V-21 to V-24, V-33, and the enterprise-level checks. | `bootstrap-build/scripts/accept a6 integration` |
| 2 | onto-graph | The embedded store, the graph load checks, and the query pack. | `bootstrap-build/scripts/accept a6 graph` |
| 3 | onto-tax | File ingest, validation, and diff. | `bootstrap-build/scripts/accept a6 tax` |
| 4 | onto-detect and onto-impact | The deterministic detection rules; impact analysis. | `bootstrap-build/scripts/accept a6 detect_impact` |

## 4. Acceptance

Each condition comes from the plan. Write one test for each condition in `bootstrap-build/source/tests/acceptance/a6/`, and name the condition number in the test. Run all of them with `bootstrap-build/scripts/accept a6`.

| # | Condition (from the plan) |
|---|---|
| 1 | The integration build of the reference fixture passes GL-01 to GL-17 on the embedded store. |
| 2 | The detector finds a prepared label collision and a prepared rule overlap. |

Also run the repository checks before the hand-over: the commands of the CI workflows of this repository (`.github/workflows/`), for example `python -m pytest tools -q` and `python tools/catalog-generator/generate_catalog.py --check`. Record each acceptance condition, its command, and its result in `build-state.yaml` (plan REQ-RUN-6). Only the owner can defer a condition.

## 5. Stop and ask the owner when

- an answer of the interview is missing or does not validate;
- a command fails two times for the same cause;
- this runbook and the plan disagree, or a specification is wrong or incomplete (propose a fix for a working set);
- the work needs a path outside the allowed paths, or a value that no input, decision, or specification gives.

## 6. Done

Set `status: review` and open the pull request (or, with `review_mode: local`, tell the owner that the stage branch is ready). The owner merges it into the integration branch only after the review recommends the merge. The stage is `done` when the owner merges it. The next stage in the order is **A7**.
