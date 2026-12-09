# Runbook: Stage A5: Reference fixture

| Item | Value |
|---|---|
| Plan | [bootstrap-build-plan.md – Stage A5](../bootstrap-build-plan.md#stage-a5-reference-fixture) (the plan wins when this runbook disagrees) |
| Depends on | A2, A3, A4 |
| Branch | From the setting `stage_branch_pattern` of `build-settings.yaml`, with `{stage}` = `a5` and `{slug}` = `fixture` (for example `build/a5-fixture`). Start it from the integration branch. |
| Pull request | Into the integration branch (setting `integration_branch`), when `review_mode` is `pull-request`. Title: `Stage A5: Reference fixture` |
| Allowed paths | `bootstrap-build/fixtures/reference/`, `bootstrap-build/source/tests/`, and `docs/build/build-state.yaml`, `docs/build/framework-inputs.yaml`, `docs/build/build-settings.yaml` |

**Purpose.** Build the domain-neutral reference fixture "service agreements" and run it in CI on every change.

## 1. Interview

This stage needs no input from the owner. Confirm with the owner that the stage can start.

## 2. Read

Read only these sections:

- [Ontology Section 18 (reference fixture)](../ontology-design-spec.md#18-reference-fixture-service-agreements)
- [Ontology Appendix E (fixture manifests)](../ontology-design-spec.md#appendix-e-module-manifest-templates)
- [Ontology WP-O8](../ontology-design-spec.md#wp-o8-build-the-reference-fixture)

## 3. Checkpoints

Commit after each checkpoint passes (`git commit -s`), and record it in the build state.

| # | Checkpoint | Build | Command |
|---|---|---|---|
| 1 | Modules | The fixture modules of Section 18.2, with the token `{base}`. | `bootstrap-build/scripts/accept a5 modules` |
| 2 | Data, samples, tool definitions | Synthetic test data, recorded samples, and recorded tool definitions. | `bootstrap-build/scripts/accept a5 data` |
| 3 | Tests and CI | The tests of Table 18-3, in the template CI on every change, with no decision file. | `bootstrap-build/scripts/accept a5 tests` |

## 4. Acceptance

Each condition comes from the plan. Write one test for each condition in `bootstrap-build/source/tests/acceptance/a5/`, and name the condition number in the test. Run all of them with `bootstrap-build/scripts/accept a5`.

| # | Condition (from the plan) |
|---|---|
| 1 | The acceptance conditions of WP-O8. |
| 2 | The fixture runs in `scripts/ci-run pr` of the template on every change, with no decision file. Steps that need P-20 run without their own time limit (REQ-CFG-5). |
| 3 | `onto-gov init --base https://example.org/` renders the fixture with that base, and the fixture passes (REQ-UPG-8). |
| 4 | The YARRRML form and the RML Turtle form of each fixture mapping give the same triples. |

Also run `tools/check` before the hand-over (from Stage A0 on), and record its result and the commit that it ran on in `repository_checks`. No step needs a CI service (Governance REQ-CI-1). Never skip the Git hooks (`--no-verify`). Record each acceptance condition, its command, and its result in `build-state.yaml` (plan REQ-RUN-6). Only the owner can defer a condition.

## 5. Stop and ask the owner when

- an answer of the interview is missing or does not validate;
- a command fails two times for the same cause;
- this runbook and the plan disagree, or a specification is wrong or incomplete (propose a fix for a working set);
- the work needs a path outside the allowed paths, or a value that no input, decision, or specification gives.

## 6. Done

Set `status: review` and open the pull request (or, with `review_mode: local`, tell the owner that the stage branch is ready). The owner merges it into the integration branch only after the review recommends the merge. The stage is `done` when the owner merges it. The next stage in the order is **A6**.
