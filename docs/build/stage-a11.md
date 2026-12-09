# Runbook: Stage A11: Template release

| Item | Value |
|---|---|
| Plan | [bootstrap-build-plan.md – Stage A11](../bootstrap-build-plan.md#stage-a11-template-release) (the plan wins when this runbook disagrees) |
| Depends on | A10 |
| Branch | From the setting `stage_branch_pattern` of `build-settings.yaml`, with `{stage}` = `a11` and `{slug}` = `release` (for example `build/a11-release`). Start it from the integration branch. |
| Pull request | Into the integration branch (setting `integration_branch`), when `review_mode` is `pull-request`. Title: `Stage A11: Template release` |
| Allowed paths | `bootstrap-build/`, `tools/release/`, and `docs/build/build-state.yaml`, `docs/build/framework-inputs.yaml`, `docs/build/build-settings.yaml` |

**Purpose.** Version, self-test, check the licenses, and publish the first template release.

**Note.** The publication checkpoint is the only step that cannot be undone. The agent stops before it and waits for the word "publish".

## 1. Interview

Ask one question at a time. Give the recommended answer first. Record each answer before the next question.

| # | Question | Recommended answer | Why the stage needs it | Record in | Validate |
|---|---|---|---|---|---|
| 1 | What is the name of the template repository, `{template-repository}`? | A repository of your GitHub organization with a stable name. The agent proposes a name; you create the repository. | REQ-DIST-1 copies `bootstrap-build/` to it at each release. | framework-inputs: `template_repository` | `owner/name`; the agent can read it with the publication token. |
| 2 | What is the container registry, `{image-registry}`? | The GitHub Container Registry of the same organization. | REQ-DIST-3 publishes the toolkit image there. | framework-inputs: `image_registry` | A registry path that the publication token can write to. |
| 3 | What is the version of the first template release? | `1.0.0`, by semantic versioning (D-44). | The release notes, `template.lock`, and the packs state it. | framework-inputs: `template_version` | A semantic version. |
| 4 | Do you confirm the draft definitions of the five CRV terms (if not done at Stage A4)? | Confirm, or give changed text. | A release does not ship draft definitions without the confirmation of the owner. | framework-inputs: `crv_draft_definitions` | `confirmed`, or the changed text. |
| 5 | Is the publication access ready? | A token with write access to the template repository and the registry, in an environment variable of the session (for example `GH_TOKEN`) or in your Git credential helper and container login. Never in a file. | `tools/release/publish` runs on this machine and needs no CI service. The agent never stores the token. | build-state: `inputs.publication_access` | The agent checks write access without changing anything. |

## 2. Read

Read only these sections:

- [Governance Section 25.5 (REQ-DIST-1 to REQ-DIST-5, licensing)](../governance-tooling-design-spec.md#255-what-the-distribution-contains)
- [Governance Section 25.7 (versions and upgrade)](../governance-tooling-design-spec.md#257-template-versions-and-upgrade)
- [Governance Appendix H.6 (locks)](../governance-tooling-design-spec.md#h6-locks)

## 3. Checkpoints

Commit after each checkpoint passes (`git commit -s`), and record it in the build state.

| # | Checkpoint | Build | Command |
|---|---|---|---|
| 1 | Versions and notes | Version the template and each pack; write the release notes. | `bootstrap-build/scripts/accept a11 versions` |
| 2 | onto-gov upgrade | `upgrade` and the upgrade and rendering tests. | `bootstrap-build/scripts/accept a11 upgrade` |
| 3 | Self-test and licenses | `onto-gov selftest` with each pack and none; skill discovery and acceptance; license confirmation of each pinned release. | `bootstrap-build/scripts/accept a11 selftest` |
| 4 | Publication | Write `tools/release/publish`. Only after the owner merged the integration branch into the release branch and says "publish": run it. It runs `tools/check` and `scripts/ci-run release` on the release commit (REQ-CI-5), then tags the release on the release branch, publish the image, copy `bootstrap-build/` to the template repository, tag it, and mark it as a template repository. | `bootstrap-build/scripts/accept a11 publication` |

## 4. Acceptance

Each condition comes from the plan. Write one test for each condition in `bootstrap-build/source/tests/acceptance/a11/`, and name the condition number in the test. Run all of them with `bootstrap-build/scripts/accept a11`.

| # | Condition (from the plan) |
|---|---|
| 1 | `scripts/ci-run pr` passes in every self-test repository. |
| 2 | The content of `{template-repository}` at the release tag is the same as `bootstrap-build/` at the release tag of the distribution repository (REQ-DIST-1). |
| 3 | The published toolkit image has the digest that the release notes give, and it contains the license texts (REQ-DIST-3). |
| 4 | A repository made with **Use this template** from `{template-repository}`, then `onto-gov init`, passes `scripts/ci-run pr` with the published image. |
| 5 | The release notes list the framework version, the template version, the toolkit image digest, the tool versions, the packs and their versions, the supported template versions, and the coding agents and versions that ran the skill acceptance cases. |
| 6 | Upgrade test: a repository made from the previous template version (for the first release, from a pre-release build), with enterprise content and decisions added, is upgraded to the new version. It keeps all enterprise-owned content and passes `scripts/ci-run pr`. A local change to a template-owned file stops the upgrade for that file and is reported (REQ-UPG-4). A new check is advisory (REQ-UPG-6). |
| 7 | Rendering test: the upgrade test repository has a base other than `https://onto.example/`. The upgrade renders the new template files with that base and reports no false local change (REQ-UPG-8). |

Also run `tools/check` before the hand-over (from Stage A0 on), and record its result and the commit that it ran on in `repository_checks`. No step needs a CI service (Governance REQ-CI-1). Never skip the Git hooks (`--no-verify`). Record each acceptance condition, its command, and its result in `build-state.yaml` (plan REQ-RUN-6). Only the owner can defer a condition.

## 5. Stop and ask the owner when

- an answer of the interview is missing or does not validate;
- a command fails two times for the same cause;
- this runbook and the plan disagree, or a specification is wrong or incomplete (propose a fix for a working set);
- the work needs a path outside the allowed paths, or a value that no input, decision, or specification gives.

## 6. Owner actions

- Create the template repository. Make the publication credentials available in the session (environment variable, Git credential helper, container login).
- After the merge of Stage A11, merge the integration branch into the release branch (settings `integration_branch` and `release_branch`).
- Say "publish" after you review the release notes and the self-test results.

## 7. Done

Set `status: review` and open the pull request (or, with `review_mode: local`, tell the owner that the stage branch is ready). The owner merges it into the integration branch only after the review recommends the merge. The stage is `done` when the owner merges it. The next stage in the order is **none: Track A is complete**.
