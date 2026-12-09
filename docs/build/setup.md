# Runbook: Build setup (before Stage A0)

| Item | Value |
|---|---|
| Plan | [bootstrap-build-plan.md – Section 4.1](../bootstrap-build-plan.md#41-running-a-stage-with-a-coding-agent) (the plan wins when this runbook disagrees) |
| When | Once, before the first stage. Again only when the owner wants to change a setting. |
| Records in | `docs/build/build-settings.yaml` |
| Branch | None. The settings are committed as the first commit of the branch of Stage A0 (or of the next stage, when a setting changes later). |

**Purpose.** Record how the build proceeds: which branches it uses, how the owner reviews each stage, which coding agent and models do the work, which local tools are available, and whether the Git hooks are installed. The build needs no CI service: every check runs on this machine (Governance REQ-CI-1). Every later step reads the branch names and the review mode from the settings file. No runbook, skill, or check uses a fixed branch name.

## 1. Interview

Ask one question at a time. Give the recommended answer first. Validate each answer, and record it in `build-settings.yaml` with the date and `by: owner` before the next question.

| # | Question | Recommended answer | Why the build needs it | Setting | Validate |
|---|---|---|---|---|---|
| 1 | Into which branch does the template go when the build is complete? | The default branch of the repository. The agent reads it with `gh repo view --json defaultBranchRef` and shows it. | Stage A11 tags and publishes the release from this branch. The integration branch merges into it before the publication. | `release_branch` | The branch exists on `origin`. |
| 2 | Which branch collects the stages until the build is complete (the integration branch)? | A new branch for the distribution build, created from the release branch, for example `distribution-build`. When the owner already uses a branch for the build, use that branch. | Each stage branch starts from this branch, and each stage pull request goes into it. The release branch stays unchanged until the owner merges the build. | `integration_branch` | `git check-ref-format --branch <name>` passes. The name is not a prefix of the stage branch pattern (Git cannot have a branch `x` and a branch `x/y`). It can be the same as the release branch only when the owner states it. |
| 3 | What is the name pattern of a stage branch? | `build/{stage}-{slug}`, for example `build/a0-setup`. | The agent makes one branch for each stage. `{stage}` is the stage in lower case (`a0`) and `{slug}` is the short name of the stage in `build-state.yaml`. | `stage_branch_pattern` | The pattern contains `{stage}`. Each name that it gives for A0 to A11 passes `git check-ref-format --branch` and is different from the integration and release branches. |
| 4 | How do you review and merge each stage? | `pull-request`: the agent pushes the stage branch and opens a pull request into the integration branch. You merge it on GitHub. | The stage is done only when you merge it (REQ-RUN-2). | `review_mode` | `pull-request`, or `local` (the agent does not push; you merge the stage branch into the integration branch on your computer). |
| 5 | May the agent push the stage branches to `origin`? | Yes, the stage branches only. Never the integration branch or the release branch. | A pull request needs the branch on `origin`. | `agent_may_push` | `yes` or `no`. With `review_mode: pull-request`, `no` means that you push each stage branch. |
| 6 | Which coding agent runs the build, and in which app? | The agent and app of this session, for example GitHub Copilot in VS Code agent mode, or GitHub Copilot CLI. | Each pull request names the coding agent and the model (agent skills REQ-AI-8). | `coding_agent` | A name and an app. |
| 7 | Which model builds, and which model reviews? | The model of this session builds. A different model reviews, in a new session. | A different model finds different mistakes. | `models.build`, `models.review` | Two model names. The same name is allowed when the owner states it. When the app selects the model automatically, record `auto`, and name in each pull request the model that the app reports, if it reports one. |
| 8 | Which Python runs Stage A0? | The virtual environment `venv/` of this repository, with `pytest` and `PyYAML` installed in it. | Stage A0 runs before the toolkit image exists (Stage A1). | `python` | `venv/bin/python --version` and `venv/bin/python -m pytest --version` run, and `import yaml` works. |
| 9 | Is a container runtime available for Stage A1 and later? | Yes: Docker, or a compatible runtime with the `docker` command. | From Stage A1, every test runs in the toolkit image. | `container_runtime` | `docker info` runs. `later` is allowed; Stage A1 then stops until it runs. |
| 10 | Shall the build install the Git hooks of this repository? | Yes. Stage A0 creates them (`tools/hooks/`), and the agent then runs `git config core.hooksPath tools/hooks`. The `commit-msg` hook rejects a commit without a sign-off, and the `pre-push` hook runs `tools/check`. | No CI service is necessary for the checks (Governance REQ-CI-1). The hooks catch a problem before it leaves this machine. | `install_hooks` | `yes` or `no`. |

Also check, without recording a value: `git config user.name` and `git config user.email` are set (each commit has a sign-off), and `gh auth status` passes when `review_mode` is `pull-request`.

## 2. Prepare the integration branch

1. When the integration branch exists on `origin`, fetch it.
2. When it does not exist, show the owner the command that creates it from the release branch, and push it only when the owner says so. This is the only push to the integration branch that the agent makes.

## 3. Done

Show the owner the settings. The next step is Stage A0. The agent cuts the branch of Stage A0 from the integration branch, and commits `build-settings.yaml` as its first commit.

## 4. Stop and ask the owner when

- an answer does not validate;
- the integration branch does not exist and the owner does not say to create it;
- `git` or `gh` is not signed in, or `docker` is necessary for the next stage and does not run.
