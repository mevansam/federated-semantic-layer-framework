# Runbook: Stage A0: Setup

| Item | Value |
|---|---|
| Plan | [bootstrap-build-plan.md – Stage A0](../bootstrap-build-plan.md#stage-a0-setup) (the plan wins when this runbook disagrees) |
| Depends on | nothing |
| Branch | From the setting `stage_branch_pattern` of `build-settings.yaml`, with `{stage}` = `a0` and `{slug}` = `setup` (for example `build/a0-setup`). Start it from the integration branch. |
| Pull request | Into the integration branch (setting `integration_branch`), when `review_mode` is `pull-request`. Title: `Stage A0: Setup` |
| Allowed paths | `bootstrap-build/`, `tools/`, `.github/workflows/`, and `docs/build/build-state.yaml`, `docs/build/framework-inputs.yaml`, `docs/build/build-settings.yaml` |

**Purpose.** Create the `bootstrap-build/` folder, the sign-off check of this repository, and the decision catalog generator.

**Note.** `LICENSE`, `NOTICE`, and `CONTRIBUTING.md` exist already (commit `3cd5899`). Stage A0 does not change them. Run the commands of Stage A0 with the Python of the setting `python` of `build-settings.yaml`. When `build-settings.yaml` has no values, run the setup runbook `docs/build/setup.md` first.

## 1. Interview

Ask one question at a time. Give the recommended answer first. Record each answer before the next question.

| # | Question | Recommended answer | Why the stage needs it | Record in | Validate |
|---|---|---|---|---|---|
| 1 | Where does the decision catalog generator live? | `tools/catalog-generator/` at the root of this repository. | Only the distribution builds the catalog. Enterprises receive the generated catalog, not the generator, so the generator stays outside `bootstrap-build/`. | build-state: `inputs.generator_path` | A path under `tools/`. |
| 2 | Which commits does the sign-off check cover? | Every commit of a pull request, and every push to the integration branch and the release branch (`build-settings.yaml`) after the merge of Stage A0. Commits before Stage A0 are not checked. | Earlier commits have no uniform sign-off. A check of the full history would always fail. | build-state: `inputs.dco_scope` | One of the two scopes, or another scope that the owner states. |
| 3 | Will you protect the integration branch and the release branch so that they need a pull request and the sign-off check? | Yes. The owner sets it in the GitHub settings of the repository after the check exists. | The agent cannot change repository settings. Branch protection makes rule 1 of `AGENTS.md` a control, not only an instruction. | build-state: `inputs.branch_protection` | `yes`, with the date that the owner set it, or `later`. |

## 2. Read

Read only these sections:

- [Governance Section 25.6 (decision file and phase gate)](../governance-tooling-design-spec.md#256-decision-file-and-phase-gate)
- [Governance Appendix H.1 (decision catalog), with REQ-CAT-1 and REQ-CAT-2](../governance-tooling-design-spec.md#h1-decision-catalog)
- [Decision register Section 1 (how to use) and Section 4.1 (Phase 0 stage tables)](../decisions.md#1-how-to-use-this-register)
- CONTRIBUTING.md (sign-off rule), and [Governance REQ-LIC-5](../governance-tooling-design-spec.md#255-what-the-distribution-contains)

## 3. Checkpoints

Commit after each checkpoint passes (`git commit -s`), and record it in the build state.

| # | Checkpoint | Build | Command |
|---|---|---|---|
| 1 | Folders | Create `bootstrap-build/` with a short `README.md` that states that Stages A1 to A11 build it. Create `tools/`. | `test -d bootstrap-build && test -d tools` |
| 2 | Sign-off check | Write `tools/ci/check_signoff.py`: it reads the commits of a range and fails on a commit without a `Signed-off-by:` line. Write its tests with prepared commit messages. Add `.github/workflows/dco.yml` that runs it on pull requests and on pushes to the integration branch and the release branch, with the branch names of `build-settings.yaml` and the scope of the interview. | `python -m pytest tools/ci -q` |
| 3 | Catalog generator | Write `tools/catalog-generator/` by REQ-CAT-1 and REQ-CAT-2. It reads the enterprise records of `docs/decisions.md` and writes `bootstrap-build/governance/catalog/decision-catalog.yaml` in the format of Governance Appendix H.1. Write tests: the record count, the fields of one known record, and a prepared register copy in which a stage table and a "Needed by" field disagree. Add a CI job that regenerates the catalog and fails when the committed file differs. | `python -m pytest tools/catalog-generator -q` |

## 4. Acceptance

| # | Condition (from the plan) | Command |
|---|---|---|
| 1 | The catalog has one entry for each enterprise record of the register, with its phase, stage, criticality, and value type. | `python -m pytest tools/catalog-generator -q -k entries` |
| 2 | The generator fails when a stage table and a "Needed by" field disagree (REQ-CAT-2). | `python -m pytest tools/catalog-generator -q -k disagree` |
| 3 | A commit without a sign-off fails the CI of the distribution repository. | `python -m pytest tools/ci -q`, and a test pull request with an unsigned commit that the `dco` workflow rejects |

## 5. Stop and ask the owner when

- an answer of the interview is missing or does not validate;
- a command fails two times for the same cause;
- this runbook and the plan disagree, or a specification is wrong or incomplete (propose a fix for a working set);
- the work needs a path outside the allowed paths, or a value that no input, decision, or specification gives.

## 6. Owner actions

- After the merge, protect the integration branch and the release branch in the GitHub settings: require a pull request and the `dco` check.

## 7. Done

Set `status: review` and open the pull request (or, with `review_mode: local`, tell the owner that the stage branch is ready). The stage is `done` when the owner merges it into the integration branch. The next stage in the order is **A1**.
