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
  version: "1.0.0"
  owner-class: framework
---

# Build one stage of the template

You build one stage of Track A. The owner decides. You prepare, build, and prove. Follow `AGENTS.md` at all times.

## Files

| File | Use |
|---|---|
| `docs/build/build-state.yaml` | The status of each stage. Read it first. Update it at each step below. |
| `docs/build/stage-a<N>.md` | The runbook of the stage: questions, reading list, checkpoints, acceptance commands, stop conditions |
| `docs/build/framework-inputs.yaml` | The values that the owner supplies. Read inputs from here only. |
| `docs/bootstrap-build-plan.md` | The plan. It wins when it and a runbook disagree. |

## Step 1: Select the stage

1. Read `docs/build/build-state.yaml`. For each stage with `status: review`, look at its `pull_request` (for example with `gh pr view`). When the owner merged it, set `status: done` for that stage. Make this change on the branch of the next stage, so that the owner sees it in the next pull request.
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
5. Never write a credential to a file. When the runbook needs access (a token, a registry login), ask the owner to put it in the environment or the CI secret store, and check only that it works.

## Step 3: Show the plan and wait

1. Read the sections of the specifications that the runbook names in "Read". Read only those sections.
2. Show the owner:
   - the checkpoints, and the files and folders that each one creates;
   - the acceptance commands;
   - the branch name of the runbook.
3. Wait for the owner to say "go". Then set `status: building` and create the branch.

## Step 4: Build in checkpoints

For each checkpoint of the runbook, in order:

1. Build the items of the checkpoint. Keep the work inside the paths that the runbook allows.
2. Write the tests that the checkpoint names, before or with the code.
3. Run the command of the checkpoint.
4. When it passes, commit with `git commit -s`, and record the checkpoint in `build-state.yaml` with `status: passed`, the command, and the date.
5. When it fails, fix it and run it again. When it fails a second time for the same cause, stop. Record `status: failed` and the cause, and ask the owner.
6. When you find that the plan, a runbook, or a specification is wrong or incomplete, stop. Do not change the specification on the branch. Describe the problem to the owner, with a proposed fix for a working set.

## Step 5: Prove acceptance

1. Run each command of the section "Acceptance" of the runbook.
2. Record each command, its result (`passed` or `failed`), and the date in `build-state.yaml`.
3. When an acceptance item fails, go back to Step 4. Do not report the stage as complete.

## Step 6: Open the pull request and stop

1. Set `status: review` in `build-state.yaml` and commit it on the branch.
2. Open a pull request with the title of the runbook. In the description, list: the checkpoints, the acceptance commands and their results, the owner inputs that the stage used, and the open questions.
3. Tell the owner to review the pull request, and to run `framework-review-stage` in a new session.
4. Stop. The stage becomes `done` only when the owner merges the pull request. The next session records it (Step 1).

## Stop conditions

Stop and ask the owner when:

- an input is missing or does not validate;
- a command fails two times for the same cause;
- the runbook and the plan disagree;
- the work needs a path outside the paths of the runbook;
- the work needs a value that is not decided;
- a tool, a download, or an account is not available.
