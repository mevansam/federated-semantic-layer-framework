# Runbook: Stage A9: Domain packs

| Item | Value |
|---|---|
| Plan | [bootstrap-build-plan.md – Stage A9](../bootstrap-build-plan.md#stage-a9-domain-packs) (the plan wins when this runbook disagrees) |
| Depends on | A5, A8 |
| Branch | From the setting `stage_branch_pattern` of `build-settings.yaml`, with `{stage}` = `a9` and `{slug}` = `packs` (for example `build/a9-packs`). Start it from the integration branch. |
| Pull request | Into the integration branch (setting `integration_branch`), when `review_mode` is `pull-request`. Title: `Stage A9: Domain packs` |
| Allowed paths | `bootstrap-build/packs/financial-services/`, `bootstrap-build/source/`, and `docs/build/build-state.yaml`, `docs/build/framework-inputs.yaml`, `docs/build/build-settings.yaml` |

**Purpose.** Package the financial-services pack and make `onto-gov init --pack financial-services` apply it.

## 1. Interview

Ask one question at a time. Give the recommended answer first. Record each answer before the next question.

| # | Question | Recommended answer | Why the stage needs it | Record in | Validate |
|---|---|---|---|---|---|
| 1 | For each external release that the pack pins (FIBO and the OMG Commons Ontology Library): which release, from which URL? | For each one, the most recent production release when the stage runs. The agent finds the candidates and their URLs, downloads each one, and computes its SHA-256. The owner confirms each release. | The pack decision file has `TBD-BEFORE-STAGE-A9` values that block a release (REQ-PACK-1). The checksum proves that every enterprise gets the same files. | framework-inputs: `pack_pins.financial-services` | The release identifier and URL that the owner confirms, and a 64-character hexadecimal SHA-256 that the agent computed from the download. |

## 2. Read

Read only these sections:

- [Financial-services pack specification](../domains/financial-services/fs-domain-spec.md#1-purpose-and-scope)
- [Financial-services Phase 0 build](../domains/financial-services/phase-0-build.md#1-purpose)
- Pack decision file `docs/domains/financial-services/decisions.yaml`
- [Governance Appendix H.7 (pack decision file), REQ-PACK-1, REQ-PACK-2](../governance-tooling-design-spec.md#h7-pack-decision-file)
- Governance REQ-LIC-3 and REQ-LIC-4 (search for the identifiers)

## 3. Checkpoints

Commit after each checkpoint passes (`git commit -s`), and record it in the build state.

| # | Checkpoint | Build | Command |
|---|---|---|---|
| 1 | Pack content | The pack decisions, `corefs`, the extraction and alignment specifications for Commons and FIBO, the baseline rule types and hint types, and the worked-example fixture. | `bootstrap-build/scripts/accept a9 content` |
| 2 | Pins | The confirmed releases, URLs, and checksums in the pack decision file. | `bootstrap-build/scripts/accept a9 pins` |
| 3 | init --pack | `init --pack financial-services` applies the pack through the artifact source adapter (REQ-PACK-2). | `bootstrap-build/scripts/accept a9 init` |

## 4. Acceptance

Each condition comes from the plan. Write one test for each condition in `bootstrap-build/source/tests/acceptance/a9/`, and name the condition number in the test. Run all of them with `bootstrap-build/scripts/accept a9`.

| # | Condition (from the plan) |
|---|---|
| 1 | A repository created with `--pack financial-services` passes `scripts/ci-run pr`. |
| 2 | A pack with a `TBD-BEFORE-STAGE-A9` value fails the pack release check. |
| 3 | The worked-example fixture passes the tests of the [financial-services Phase 0 build](../domains/financial-services/phase-0-build.md), Stage 5. |

Also run `tools/check` before the hand-over (from Stage A0 on), and record its result and the commit that it ran on in `repository_checks`. No step needs a CI service (Governance REQ-CI-1). Never skip the Git hooks (`--no-verify`). Record each acceptance condition, its command, and its result in `build-state.yaml` (plan REQ-RUN-6). Only the owner can defer a condition.

## 5. Stop and ask the owner when

- an answer of the interview is missing or does not validate;
- a command fails two times for the same cause;
- this runbook and the plan disagree, or a specification is wrong or incomplete (propose a fix for a working set);
- the work needs a path outside the allowed paths, or a value that no input, decision, or specification gives.

## 6. Done

Set `status: review` and open the pull request (or, with `review_mode: local`, tell the owner that the stage branch is ready). The owner merges it into the integration branch only after the review recommends the merge. The stage is `done` when the owner merges it. The next stage in the order is **A10**.
