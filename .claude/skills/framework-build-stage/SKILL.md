---
name: framework-build-stage
description: >-
  Build one stage (A0 to A11) of the bootstrap-build template of the
  Federated Semantic Layer Framework: interview the owner for the inputs of
  the stage, show the plan, build in checkpoints on a branch, run the
  acceptance commands, record the results, and open a pull request. Use when
  the owner says "run the next build stage", "run stage A<N>", "continue the
  build", or asks what the next build step is.
license: Apache-2.0
metadata:
  version: "1.3.0"
  owner-class: framework
---

# Build one stage of the template

You build one stage of Track A. The owner decides. You prepare, build, and prove. Follow `AGENTS.md` at all times.

## Files

| File | Use |
|---|---|
| `docs/build/build-settings.yaml` | How the build proceeds: the release branch, the integration branch, the stage branch pattern, the review mode, the coding agent, the models, and the local tools. Read it first. |
| `docs/build/setup.md` | The setup runbook: the questions that fill `build-settings.yaml` |
| `docs/build/build-state.yaml` | The status of each stage. Update it at each step below. |
| `docs/build/stage-a<N>.md` | The runbook of the stage: questions, reading list, checkpoints, acceptance commands, stop conditions |
| `docs/build/framework-inputs.yaml` | The values that the owner supplies. Read inputs from here only. |
| `docs/bootstrap-build-plan.md` | The plan. It wins when it and a runbook disagree. |

## Step 0: Check the settings

1. Read `docs/build/build-settings.yaml`. When a setting has no value, run the setup runbook `docs/build/setup.md` before anything else: ask its questions one at a time, as in Step 2, and record the answers in `build-settings.yaml`.
2. Use only the branch names of the settings. Never assume a branch name such as `main`. In this skill:
   - the **release branch** is `release_branch`;
   - the **integration branch** is `integration_branch`;
   - the **stage branch** is `stage_branch_pattern` with `{stage}` (the stage in lower case, for example `a0`) and `{slug}` (the `slug` of the stage in `build-state.yaml`).
3. Fetch the integration branch. Work from its latest commit.
4. When `install_hooks` is `yes` and `tools/hooks/` exists, check that `git config core.hooksPath` is `tools/hooks`, and set it when it is not. Never skip a hook (`--no-verify`). No step of the build needs a CI service: run every check on this machine.

## Step 1: Select the stage

1. Read `docs/build/build-state.yaml`. For each stage with `status: review`, check whether the owner merged it into the integration branch (with `review_mode: pull-request`, look at its `pull_request`, for example with `gh pr view`; with `review_mode: local`, check that the integration branch contains the stage branch). When it is merged, set `status: done` for that stage. Make this change on the branch of the next stage, so that the owner sees it with the next stage.
2. When the owner named a stage, use it. Otherwise, take the first stage in `order` whose `status` is not `done`.
3. Confirm that each stage in `depends_on` has `status: done`. If not, tell the owner which stage blocks it, and stop.
4. When the stage has `status: building` or `review`, continue from the last checkpoint with `status: passed`. Tell the owner where you continue.
5. Tell the owner the stage, its purpose (one sentence from the runbook), and the steps that follow.

## Step 2: Interview the owner

1. Read the section "Interview" of the runbook.
2. Skip each question that already has an answer in `framework-inputs.yaml` or in `build-state.yaml`. Show the recorded answer and ask the owner to confirm it.
3. Ask the other questions **one at a time**. For each question:
   - state why the stage needs the answer;
   - give the recommended answer first, with its reason;
   - accept the recommended answer, or the answer of the owner;
   - validate the answer as the runbook says (for example, an IRI ends with `/`, a checksum has 64 hex characters);
   - write the answer to the file that the runbook names, with the date and `by: owner`.
4. When the owner cannot answer a required question now, set the stage to `status: blocked`, write the question in `blocked_by`, and stop.
5. Never write a credential to a file. When the runbook needs access (a token, a registry login), ask the owner to put it in an environment variable of the session or in the Git credential helper or container login, and check only that it works.

## Step 3: Show the plan and wait

1. Read the sections of the specifications that the runbook names in "Read". Read only those sections.
2. Show the owner:
   - the checkpoints, and the files and folders that each one creates;
   - the acceptance commands;
   - the stage branch name, made from the settings, and the integration branch that it starts from.
3. Wait for the owner to say "go". Then create the stage branch from the integration branch, record its name in `branch` of `build-state.yaml`, and set `status: building`. When `build-settings.yaml` has changes that are not committed, commit them first on the stage branch.

## Step 4: Build in checkpoints

For each checkpoint of the runbook, in order:

1. Build the items of the checkpoint. Keep the work inside the paths that the runbook allows.
2. Write the tests that the checkpoint names, before or with the code.
3. Run the command of the checkpoint.
4. When it passes, commit with `git commit -s`, and record the checkpoint in `build-state.yaml` with `status: passed`, the command, and the date. When the checkpoint changes a file that a generated file depends on (for example the decision register or the value types file), regenerate that file in the same commit.
5. When it fails, fix it and run it again. When it fails a second time for the same cause, stop. Record `status: failed` and the cause, and ask the owner.
6. When you find that the plan, a runbook, or a specification is wrong or incomplete, stop. Do not change the specification on the branch. Describe the problem to the owner, with a proposed fix for a working set.

## Step 5: Prove acceptance

1. For each acceptance condition of the runbook, run the command that proves it. Record the condition, the command, its result (`passed` or `failed`), and the date in the `acceptance` list of the stage in `build-state.yaml`. One entry for each condition; do not combine conditions in one entry.
2. When a condition needs a step that the agent cannot do (for example a test pull request on GitHub), ask the owner to do it, and record the evidence that the owner gives (for example the URL of a run).
3. Only the owner can defer a condition. Record `result: deferred`, the date, and the reason of the owner. Never defer a condition on your own.
4. Run `tools/check` (from Stage A0 on) on the last commit of the stage branch, with a clean working tree. Record the result, the full commit hash, and the date in `repository_checks`. A generated file that is out of date is a failure. Include the output of `tools/check` in the pull request description.
5. When a condition or a repository check fails, go back to Step 4. Do not report the stage as complete.

## Step 6: Hand over and stop

1. Set `status: review` in `build-state.yaml` and commit it on the stage branch.
2. With `review_mode: pull-request`: push the stage branch when `agent_may_push` is `yes` (otherwise ask the owner to push it), and open a pull request **into the integration branch** with the title of the runbook. In the description, list: the checkpoints, the acceptance commands and their results, the owner inputs that the stage used, the open questions, and the coding agent and the model (`build-settings.yaml`). Record the pull request in `build-state.yaml`.
3. With `review_mode: local`: do not push. Tell the owner the name of the stage branch and the same list.
4. Tell the owner to run `framework-review-stage` in a new session, with the review model of the settings, and to merge only after the review recommends the merge.
5. Stop. The stage becomes `done` only when the owner merges the stage branch into the integration branch. The next session records it (Step 1). Never push to the integration branch or the release branch, and never merge.

## Stop conditions

Stop and ask the owner when:

- a setting or an input is missing or does not validate;
- a command fails two times for the same cause;
- the runbook and the plan disagree;
- the work needs a path outside the paths of the runbook;
- the work needs a value that is not decided;
- a tool, a download, or an account is not available.
