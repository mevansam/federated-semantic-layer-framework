# Runbook: Stage A2: Module checks, the test runner, and the mapping runner

| Item | Value |
|---|---|
| Plan | [bootstrap-build-plan.md – Stage A2](../bootstrap-build-plan.md#stage-a2-module-checks-the-test-runner-and-the-mapping-runner) (the plan wins when this runbook disagrees) |
| Depends on | A4 |
| Branch | From the setting `stage_branch_pattern` of `build-settings.yaml`, with `{stage}` = `a2` and `{slug}` = `checks` (for example `build/a2-checks`). Start it from the integration branch. |
| Pull request | Into the integration branch (setting `integration_branch`), when `review_mode` is `pull-request`. Title: `Stage A2: Module checks, the test runner, and the mapping runner` |
| Allowed paths | `bootstrap-build/source/`, and `docs/build/build-state.yaml`, `docs/build/framework-inputs.yaml`, `docs/build/build-settings.yaml` |

**Purpose.** Build the JVM runner, `onto-check module`, the closure builder, `onto-map`, `onto-diff`, `onto-test`, and `onto-scaffold`.

**Note.** Stage A2 also runs the checks of the Stage A4 modules (V-07, V-13, V-14, V-41, V-42).

## 1. Interview

Ask one question at a time. Give the recommended answer first. Record each answer before the next question.

| # | Question | Recommended answer | Why the stage needs it | Record in | Validate |
|---|---|---|---|---|---|
| 1 | Do you want the start time of the JVM runner reported to you before the stage continues? | No. The agent records the measured time in the build state and proposes an update of the open items read-out in a working set. | The open items read-out asks for the measurement (REQ-JVM-6). It does not block the stage. | build-state: `inputs.jvm_start_report` | `yes` or `no`. |

## 2. Read

Read only these sections:

- [Governance Appendix I (JVM runner protocol)](../governance-tooling-design-spec.md#appendix-i-jvm-runner-protocol)
- [Governance Section 12 (check catalog, Table 12-1)](../governance-tooling-design-spec.md#12-validation-checks)
- [Governance Section 8 (change classes)](../governance-tooling-design-spec.md#8-versioning-and-change-classification)
- [Ontology Section 11 (tools, REQ-TLV-12 to REQ-TLV-16)](../ontology-design-spec.md#11-tool-vocabulary-tlv)
- [Ontology Section 13 (modeling standards, profiles, datatypes)](../ontology-design-spec.md#13-modeling-standards)
- [Ontology Appendix H.5 (mapping functions)](../ontology-design-spec.md#appendix-h-machine-formats-of-the-template)
- [Test Design Specification (test kinds, Section 11 reasoning profiles)](../test-design-spec.md#1-purpose-and-scope)
- [Ontology Part E (templates for onto-scaffold)](../ontology-design-spec.md#15-canonical-domain-ontology-template)

## 3. Checkpoints

Commit after each checkpoint passes (`git commit -s`), and record it in the build state.

| # | Checkpoint | Build | Command |
|---|---|---|---|
| 1 | Toolkit components and JVM runner | Add ROBOT with ELK and HermiT, `owlrl`, Oxigraph, and Morph-KGC to the image and the lock file, with exact versions; regenerate the notices; pass the license check (plan REQ-RUN-5). Then the JVM runner and its Python wrapper in `source/libs/jvm/` (REQ-JVM-1 to REQ-JVM-7). Measure its start time. | `bootstrap-build/scripts/accept a2 jvm` |
| 2 | Closure builder | EL closure and full closure (REQ-PROF-5); datatype transformation of the reasoner input (REQ-DT-3). | `bootstrap-build/scripts/accept a2 closure` |
| 3 | onto-check module | Every module-level check of Table 12-1 (V-01 to V-09, V-12 to V-20, V-25 to V-32, V-34, V-35, V-37 to V-42), with V-13 and V-26 as the plan states. | `bootstrap-build/scripts/accept a2 checks` |
| 4 | onto-map | YARRRML to RML Turtle, the call envelope, V-40, digests, the function list with tests, and the mapping test suite. | `bootstrap-build/scripts/accept a2 map` |
| 5 | onto-diff | The change classes of Governance Section 8. | `bootstrap-build/scripts/accept a2 diff` |
| 6 | onto-test and onto-scaffold | Every test kind except `rule`, the reasoning profile rules, inherited tests (V-34); `onto-scaffold` with the templates of Part E. | `bootstrap-build/scripts/accept a2 test_scaffold` |

## 4. Acceptance

Each condition comes from the plan. Write one test for each condition in `bootstrap-build/source/tests/acceptance/a2/`, and name the condition number in the test. Run all of them with `bootstrap-build/scripts/accept a2`.

| # | Condition (from the plan) |
|---|---|
| 1 | Each check fails on a prepared invalid module and passes on the valid version. |
| 2 | The prepared defects include an inconsistent module. |
| 3 | The prepared defects include a module outside OWL 2 EL that the fast profile would pass. |
| 4 | The prepared defects include a characteristics part with a subclass axiom. |
| 5 | The prepared defects include a data property with a datatype outside the OWL 2 datatype map and Table 13-1. |
| 6 | The prepared defects include a module with `xsd:date` ranges and literals that a full reasoner must accept. |
| 7 | The prepared defects include a tool descriptor with no schema digest. |
| 8 | The prepared defects include a recorded tool definition with a different digest. |
| 9 | The prepared defects include a description with an instruction to the model. |
| 10 | The prepared defects include a production module that imports a `test_only` module. |
| 11 | The prepared defects include a sample payload with a literal of the wrong datatype, and one with two values of a functional property. |
| 12 | The prepared defects include an output variant that gives a property outside the tool contract, and two variants that tie for one request context. |
| 13 | The prepared defects include a rule output dependency cycle. |
| 14 | The prepared defects include a mapping that takes provenance from the payload instead of the call envelope, and one that uses a function outside the function list. |
| 15 | The YARRRML form and the RML Turtle form of each prepared mapping give the same triples. |
| 16 | Morph-KGC passes the mapping test suite. |
| 17 | The modules of Stage A4 pass V-01, V-02, V-07, V-13, V-14, V-41, and V-42 with `onto-check module`. |
| 18 | The main parts of the core and the RTV are in OWL 2 EL. |
| 19 | The tests of the JVM wrapper start the runner and run one request of each operation. |
| 20 | A dead runner is started once more, and a second failure exits with code 2 (REQ-JVM-6, REQ-JVM-7). |
| 21 | No CLI starts a JVM tool in another way. |
| 22 | The test framework tests T-TF-1 to T-TF-23 give their expected results. |

Also run the repository checks before the hand-over: the commands of the CI workflows of this repository (`.github/workflows/`), for example `python -m pytest tools -q` and `python tools/catalog-generator/generate_catalog.py --check`. Record each acceptance condition, its command, and its result in `build-state.yaml` (plan REQ-RUN-6). Only the owner can defer a condition.

## 5. Stop and ask the owner when

- an answer of the interview is missing or does not validate;
- a command fails two times for the same cause;
- this runbook and the plan disagree, or a specification is wrong or incomplete (propose a fix for a working set);
- the work needs a path outside the allowed paths, or a value that no input, decision, or specification gives.

## 6. Done

Set `status: review` and open the pull request (or, with `review_mode: local`, tell the owner that the stage branch is ready). The owner merges it into the integration branch only after the review recommends the merge. The stage is `done` when the owner merges it. The next stage in the order is **A3**.
