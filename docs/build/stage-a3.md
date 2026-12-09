# Runbook: Stage A3: Generators and authoring converters

| Item | Value |
|---|---|
| Plan | [bootstrap-build-plan.md – Stage A3](../bootstrap-build-plan.md#stage-a3-generators-and-authoring-converters) (the plan wins when this runbook disagrees) |
| Depends on | A2 |
| Branch | From the setting `stage_branch_pattern` of `build-settings.yaml`, with `{stage}` = `a3` and `{slug}` = `generators` (for example `build/a3-generators`). Start it from the integration branch. |
| Pull request | Into the integration branch (setting `integration_branch`), when `review_mode` is `pull-request`. Title: `Stage A3: Generators and authoring converters` |
| Allowed paths | `bootstrap-build/source/`, and `docs/build/build-state.yaml`, `docs/build/framework-inputs.yaml`, `docs/build/build-settings.yaml` |

**Purpose.** Build `onto-gen` and `onto-convert`, the `rule` test kind, and checks V-10 and V-11.

## 1. Interview

Ask one question at a time. Give the recommended answer first. Record each answer before the next question.

| # | Question | Recommended answer | Why the stage needs it | Record in | Validate |
|---|---|---|---|---|---|
| 1 | Do you confirm `round half even` as the default rounding mode of formula outputs? | Yes. It is the rounding mode of the formula contract in Ontology Appendix H.2, step 5. | The generators write the rounding mode into each formula contract. | framework-inputs: `rounding_mode` | `round half even`, or another mode of the FEEL rounding functions that the owner states. |

## 2. Read

Read only these sections:

- [Ontology Appendix H.2 and H.3 (artifact schemas)](../ontology-design-spec.md#appendix-h-machine-formats-of-the-template)
- [Ontology Section 10.5 (inputs, operands, and formulas)](../ontology-design-spec.md#105-inputs-operands-and-formulas)
- [Ontology Appendix H.4 (enterprise FEEL subset)](../ontology-design-spec.md#h4-enterprise-feel-subset-version-1)
- [Governance Appendix I (JVM runner)](../governance-tooling-design-spec.md#appendix-i-jvm-runner-protocol)
- [Governance WP-G5](../governance-tooling-design-spec.md#wp-g5-generators)
- [Governance WP-G14](../governance-tooling-design-spec.md#wp-g14-test-framework)
- [Governance WP-G15](../governance-tooling-design-spec.md#wp-g15-authoring-converters)

## 3. Checkpoints

Commit after each checkpoint passes (`git commit -s`), and record it in the build state.

| # | Checkpoint | Build | Command |
|---|---|---|---|
| 1 | onto-gen | Add FEEL-Scala and DMN-Scala to the image and the lock file, with exact versions; regenerate the notices; pass the license check (plan REQ-RUN-5). Then SHACL, DMN, formula contracts, and transition tables, with the schemas of Appendices H.2 and H.3 and the rounding mode of the inputs. | `bootstrap-build/scripts/accept a3 gen` |
| 2 | onto-convert | Spreadsheet and form templates, and readable pull request tables. | `bootstrap-build/scripts/accept a3 convert` |
| 3 | rule test kind, V-10, V-11 | The `rule` test kind through the JVM runner; V-10 and V-11. | `bootstrap-build/scripts/accept a3 rules` |

## 4. Acceptance

Each condition comes from the plan. Write one test for each condition in `bootstrap-build/source/tests/acceptance/a3/`, and name the condition number in the test. Run all of them with `bootstrap-build/scripts/accept a3`.

| # | Condition (from the plan) |
|---|---|
| 1 | The acceptance conditions of WP-G5 and WP-G15. |
| 2 | V-10 fails on a rule test with a wrong expected result. |
| 3 | V-11 finds a hand-edited generated file. |

Also run the repository checks before the hand-over: the commands of the CI workflows of this repository (`.github/workflows/`), for example `python -m pytest tools -q` and `python tools/catalog-generator/generate_catalog.py --check`. Record each acceptance condition, its command, and its result in `build-state.yaml` (plan REQ-RUN-6). Only the owner can defer a condition.

## 5. Stop and ask the owner when

- an answer of the interview is missing or does not validate;
- a command fails two times for the same cause;
- this runbook and the plan disagree, or a specification is wrong or incomplete (propose a fix for a working set);
- the work needs a path outside the allowed paths, or a value that no input, decision, or specification gives.

## 6. Done

Set `status: review` and open the pull request (or, with `review_mode: local`, tell the owner that the stage branch is ready). The owner merges it into the integration branch only after the review recommends the merge. The stage is `done` when the owner merges it. The next stage in the order is **A5**.
