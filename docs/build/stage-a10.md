# Runbook: Stage A10: Agent skills and agents

| Item | Value |
|---|---|
| Plan | [bootstrap-build-plan.md – Stage A10](../bootstrap-build-plan.md#stage-a10-agent-skills-and-agents) (the plan wins when this runbook disagrees) |
| Depends on | A8, A9 |
| Branch | From the setting `stage_branch_pattern` of `build-settings.yaml`, with `{stage}` = `a10` and `{slug}` = `agent-skills` (for example `build/a10-agent-skills`). Start it from the integration branch. |
| Pull request | Into the integration branch (setting `integration_branch`), when `review_mode` is `pull-request`. Title: `Stage A10: Agent skills and agents` |
| Allowed paths | `bootstrap-build/`, `source/skills/`, `.claude/skills/`, and `docs/build/build-state.yaml`, `docs/build/framework-inputs.yaml`, `docs/build/build-settings.yaml` |

**Purpose.** Build `AGENTS.md` of the template, the skills and agents, `onto-agent`, the source extractors, the runner image recipe, and the CI wrappers.

## 1. Interview

Ask one question at a time. Give the recommended answer first. Record each answer before the next question.

| # | Question | Recommended answer | Why the stage needs it | Record in | Validate |
|---|---|---|---|---|---|
| 1 | Which coding agents can the agent use to run the skill acceptance cases? | Claude Code, both Grok Build apps (desktop app and terminal app), and GitHub Copilot, when you have access. At least one is necessary. Credentials stay in the environment. | REQ-EVAL-3 needs a discovery check in each supported coding agent, and the release notes name the coding agents that ran the cases. | framework-inputs: `coding_agents_for_acceptance` | The agent runs a discovery smoke test in each named coding agent (for the Grok Build terminal app, `grok inspect`), and reports each folder that differs from `targets.yaml`. |

## 2. Read

Read only these sections:

- [Agent skills and agents design specification (all sections)](../agent-skills-design-spec.md#1-purpose-and-scope)
- [Governance Section 25.2 (Table 25-1, onto-agent)](../governance-tooling-design-spec.md#252-standalone-tools-and-clis)

## 3. Checkpoints

Commit after each checkpoint passes (`git commit -s`), and record it in the build state.

| # | Checkpoint | Build | Command |
|---|---|---|---|
| 1 | AGENTS.md of the template | `bootstrap-build/AGENTS.md` (REQ-PKG-6). | `bootstrap-build/scripts/accept a10 agents_md` |
| 2 | Skill and agent sources | The 18 skill sources and 8 agent sources, `targets.yaml`. | `bootstrap-build/scripts/accept a10 sources` |
| 3 | onto-agent render | Folder selection (REQ-PKG-3), `agents.lock`, target fields. | `bootstrap-build/scripts/accept a10 render` |
| 4 | Extractors | Add the source extractor components of Table 25-2 to the image and the lock file, with exact versions; regenerate the notices; pass the license check (plan REQ-RUN-5). Source extractors with the framework patterns, the source model writer, the coverage report, the plug-in contract tests, and the sample sources and sample glossary of the reference fixture (REQ-EVAL-2). | `bootstrap-build/scripts/accept a10 extractors` |
| 5 | onto-agent run and CI | Runner adapter, input bundle, output validation, run reuse, runner image recipe; the pipeline `agents` of `scripts/ci-run`, and the optional wrappers `ci/github/agents.yml` and `ci/jenkins/Jenkinsfile.agents` (Governance REQ-CI-2). | `bootstrap-build/scripts/accept a10 run` |
| 6 | Maintainer skills | Move `framework-build-stage`, `framework-review-stage`, and the other `framework-*` skills to `source/skills/framework-*/` of this repository and render them. | `bootstrap-build/scripts/accept a10 maintainer` |

## 4. Acceptance

Each condition comes from the plan. Write one test for each condition in `bootstrap-build/source/tests/acceptance/a10/`, and name the condition number in the test. Run all of them with `bootstrap-build/scripts/accept a10`.

| # | Condition (from the plan) |
|---|---|
| 1 | Each skill passes its acceptance cases with at least one coding agent (REQ-EVAL-1, REQ-EVAL-4). |
| 2 | For each combination of selected coding agents in agent skills Section 3.2, `onto-agent render` generates the folders of the table there. Claude Code, the two Grok Build apps, and GitHub Copilot each discover every skill and agent once (REQ-PKG-3, REQ-EVAL-3). Before the first release, the discovery folders of each app are confirmed and `targets.yaml` is corrected where a vendor changed them. |
| 3 | When a coding agent is removed from Q36, the next render removes only the files that it generated for it (REQ-PKG-4). |
| 4 | A generated file that differs from the render of its source fails `scripts/ci-run pr` (REQ-PKG-5, REQ-AGD-1). |
| 5 | With the reference runner adapter, `onto-agent run` does nothing and exits with code 0. With a configured runner, an invalid output does not reach the repository, a run over the time limit writes a work item, a second run on the same input bundle returns the first result, and a draft pull request is opened by the bot identity, which cannot approve it (REQ-HL-4, REQ-HL-6, REQ-HL-8, REQ-HL-9). |
| 6 | The distribution contains no coding-agent CLI. The runner image recipe builds a runner image for each of the three runners: Claude Code, the Grok Build terminal app, and GitHub Copilot (REQ-HL-7). |
| 7 | `onto-from-code` does not run, build, or connect to anything in the sample sources, and it skips a sample file that holds a test secret (REQ-SRC-2, REQ-SRC-4). |
| 8 | The coverage report lists each sample file as recognized or skipped, with the reason (REQ-SRC-7). |
| 9 | A sample plug-in extractor that writes a valid source model passes the contract tests and is used. One that writes an invalid source model is rejected (REQ-SRC-8). |

Also run `tools/check` before the hand-over (from Stage A0 on), and record its result and the commit that it ran on in `repository_checks`. No step needs a CI service (Governance REQ-CI-1). Never skip the Git hooks (`--no-verify`). Record each acceptance condition, its command, and its result in `build-state.yaml` (plan REQ-RUN-6). Only the owner can defer a condition.

## 5. Stop and ask the owner when

- an answer of the interview is missing or does not validate;
- a command fails two times for the same cause;
- this runbook and the plan disagree, or a specification is wrong or incomplete (propose a fix for a working set);
- the work needs a path outside the allowed paths, or a value that no input, decision, or specification gives.

## 6. Done

Set `status: review` and open the pull request (or, with `review_mode: local`, tell the owner that the stage branch is ready). The owner merges it into the integration branch only after the review recommends the merge. The stage is `done` when the owner merges it. The next stage in the order is **A11**.
