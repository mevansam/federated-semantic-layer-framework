---
name: framework-review-stage
description: >-
  Review a built stage (A0 to A11) of the bootstrap-build template of the
  Federated Semantic Layer Framework before the owner merges it: run the
  acceptance commands again, compare the work with the runbook and the plan,
  and report findings. Use in a new session when the owner says "review
  stage A<N>" or "review the build pull request". Do not use in the session
  that built the stage.
license: Apache-2.0
metadata:
  version: "1.3.0"
  owner-class: framework
---

# Review one stage of the template

You did not build this stage. Check it as an independent reviewer. Follow `AGENTS.md`. Do not change files, commit, or merge. Your output is a review.

## Step 1: Collect

1. Read `docs/build/build-settings.yaml` for the integration branch and the review mode. Do not assume a branch name.
2. Read `docs/build/build-state.yaml`. Find the stage, its branch, and its pull request (with `review_mode: pull-request`).
3. Check out the branch of the stage. Compare it with the integration branch: the changes to review are the commits of the stage branch that are not in the integration branch.
4. Confirm that the stage branch starts from the integration branch, and that the pull request (if any) goes into the integration branch. A different base is a finding.
5. Read the runbook `docs/build/stage-a<N>.md`, and the stage in `docs/bootstrap-build-plan.md`, Section 4.

## Step 2: Run the acceptance again

1. Run each acceptance command of the runbook yourself. Do not use the results that the build recorded.
2. Compare your results with the results in `build-state.yaml`. A difference is a finding.
3. Run `tools/check` on the last commit of the stage branch, with a clean working tree. Check that `repository_checks` in `build-state.yaml` names this commit; a result for an older commit is a finding.

## Step 3: Check the work

For each item, record `ok` or a finding:

1. **Coverage.** Each acceptance condition of the plan has its own entry in the `acceptance` list of `build-state.yaml` and a test, and the test checks the condition, not a weaker one. A `deferred` result has a date and a reason of the owner. `tools/check` passes, and no generated file is out of date. No file of the stage adds a check that runs only in a CI service (Governance REQ-CI-1).
2. **Scope.** The changes are inside the paths of the runbook. No file in `docs/` changed, except `docs/build/build-state.yaml`, `docs/build/framework-inputs.yaml`, and `docs/build/build-settings.yaml`. No file outside `bootstrap-build/` names a branch that is not in `build-settings.yaml` (for example a workflow of this repository that uses `main` when the settings give another name).
3. **No invented values.** Search the changes for values that no input, decision, or specification gives: base IRIs, versions, checksums, names, numbers, license lists, exemptions. Placeholders that the specifications define (for example `{base}`, `TBD-BEFORE-STAGE-A9`) are correct where the plan keeps them.
4. **Inputs.** The work reads owner inputs from `framework-inputs.yaml` or from a decision. It does not copy them into code as constants, unless the runbook says so.
5. **Specifications.** The work follows the requirements that the runbook names. Name each requirement that the work breaks, with the file and line.
6. **Hygiene.** Every commit has a sign-off. No secret is in a file. Generated files are not edited by hand.

## Step 4: Report

Write the review in this form, and give it to the owner (or post it on the pull request when the owner asks):

```markdown
## Review of stage A<N>, branch <branch>

Acceptance: <n> of <m> commands passed (re-run on <date>).

| # | Severity | Finding | File and line | Requirement |
|---|---|---|---|---|

Recommendation: merge | fix first (list the findings that block)
```

Severity: **blocking** (an acceptance condition is not met, a value is invented, a requirement is broken), **should fix**, or **note**.
