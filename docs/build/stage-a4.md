# Runbook: Stage A4: Standards content

| Item | Value |
|---|---|
| Plan | [bootstrap-build-plan.md – Stage A4](../bootstrap-build-plan.md#stage-a4-standards-content) (the plan wins when this runbook disagrees) |
| Depends on | A1 |
| Branch | From the setting `stage_branch_pattern` of `build-settings.yaml`, with `{stage}` = `a4` and `{slug}` = `standards` (for example `build/a4-standards`). Start it from the integration branch. |
| Pull request | Into the integration branch (setting `integration_branch`), when `review_mode` is `pull-request`. Title: `Stage A4: Standards content` |
| Allowed paths | `bootstrap-build/semantic-model/`, `bootstrap-build/source/templates/`, `bootstrap-build/source/tests/acceptance/a4/`, and `docs/build/build-state.yaml`, `docs/build/framework-inputs.yaml`, `docs/build/build-settings.yaml` |

**Purpose.** Create the standards vocabularies (RTV, CRV, TLV, `ent`, `nav`) under `{framework-base}`, the draft neutral core, the SHACL meta-shapes, and the module templates.

**Note.** Stage A4 runs before Stage A2. Its acceptance uses RDFLib and pySHACL of the toolkit image directly. Stage A2 runs the other checks of these modules.

## 1. Interview

Ask one question at a time. Give the recommended answer first. Record each answer before the next question.

| # | Question | Recommended answer | Why the stage needs it | Record in | Validate |
|---|---|---|---|---|---|
| 1 | What is the value of `{framework-base}`, the IRI root of the framework vocabularies (D-50)? | An IRI that the framework owner controls for the life of the framework, for example a persistent identifier service, so that the IRIs never change. | Stage A4 writes this value into every IRI of RTV, CRV, TLV, `ent`, and `nav`. A later change is a breaking change for every enterprise. | framework-inputs: `framework_base` | An absolute `https` IRI that ends with `/`, that is not `https://onto.example/`, and that the owner confirms is under their control. |
| 2 | Do you confirm the draft definitions of `crv:path`, `crv:trigger`, `crv:severity`, `crv:effect`, and `crv:OutputBinding` now, or at Stage A11? | At Stage A11. Stage A4 builds them as drafts from Ontology Appendix G. | The definitions do not change the structure of the vocabulary. They must be final only for the release. | framework-inputs: `crv_draft_definitions` | `now` with any changed text, or `at A11`. |

## 2. Read

Read only these sections:

- [Ontology Section 5.1 (base IRI, D-50)](../ontology-design-spec.md#51-base-iri)
- [Ontology Appendix A (CRV)](../ontology-design-spec.md#appendix-a-common-rule-vocabulary-12-turtle)
- [Ontology Appendix B (RTV)](../ontology-design-spec.md#appendix-b-relationship-type-vocabulary-12-turtle)
- [Ontology Appendix C (TLV)](../ontology-design-spec.md#appendix-c-tool-vocabulary-12-turtle-and-shacl)
- [Ontology Appendix D (annotation and governance vocabulary, `ent`)](../ontology-design-spec.md#appendix-d-annotation-and-governance-vocabulary-turtle)
- [Ontology Appendix G (labels and definitions)](../ontology-design-spec.md#appendix-g-labels-and-definitions-of-the-standards-vocabularies)
- [Ontology Appendix I (nav shapes)](../ontology-design-spec.md#appendix-i-taxonomy-navigation-vocabulary-turtle-and-shacl)
- [Ontology Section 7 (neutral core, Table 7-1)](../ontology-design-spec.md#7-enterprise-core)
- [Governance Appendix B (SHACL meta-shapes)](../governance-tooling-design-spec.md#appendix-b-shacl-meta-shapes)
- [Ontology Part E and Appendix E (templates)](../ontology-design-spec.md#appendix-e-module-manifest-templates)

## 3. Checkpoints

Commit after each checkpoint passes (`git commit -s`), and record it in the build state.

| # | Checkpoint | Build | Command |
|---|---|---|---|
| 1 | RTV | `rtv.ttl` and `rtv-characteristics.ttl` from Appendix A, with Appendix G labels and definitions. | `bootstrap-build/scripts/accept a4 rtv` |
| 2 | CRV | `crv.ttl` from Appendix B. | `bootstrap-build/scripts/accept a4 crv` |
| 3 | TLV | `tlv.ttl`, `tlv-shapes.ttl`, and the valid and invalid samples of the TLV shape. | `bootstrap-build/scripts/accept a4 tlv` |
| 4 | ent and nav | `ent.ttl`, the `nav:` vocabulary, and its shapes (Appendix I). | `bootstrap-build/scripts/accept a4 ent_nav` |
| 5 | Neutral core | `core.ttl` with the classes of Table 7-1, draft definitions, Provisional maturity, and the token `{base}` (REQ-UPG-8). | `bootstrap-build/scripts/accept a4 core` |
| 6 | Meta-shapes and templates | The SHACL meta-shapes of Governance Appendix B; the module and manifest templates of Part E and Appendix E. | `bootstrap-build/scripts/accept a4 templates` |

## 4. Acceptance

Each condition comes from the plan. Write one test for each condition in `bootstrap-build/source/tests/acceptance/a4/`, and name the condition number in the test. Run all of them with `bootstrap-build/scripts/accept a4`.

| # | Condition (from the plan) |
|---|---|
| 1 | Each file parses with the pinned RDFLib. |
| 2 | pySHACL validates the modules against the meta-shapes of Governance Appendix B (V-01 and V-02, standards shape set) and finds no violation. |
| 3 | The TLV shape passes its valid samples and rejects its invalid samples. |

Also run the repository checks before the hand-over: the commands of the CI workflows of this repository (`.github/workflows/`), for example `python -m pytest tools -q` and `python tools/catalog-generator/generate_catalog.py --check`. Record each acceptance condition, its command, and its result in `build-state.yaml` (plan REQ-RUN-6). Only the owner can defer a condition.

## 5. Stop and ask the owner when

- an answer of the interview is missing or does not validate;
- a command fails two times for the same cause;
- this runbook and the plan disagree, or a specification is wrong or incomplete (propose a fix for a working set);
- the work needs a path outside the allowed paths, or a value that no input, decision, or specification gives.

## 6. Done

Set `status: review` and open the pull request (or, with `review_mode: local`, tell the owner that the stage branch is ready). The owner merges it into the integration branch only after the review recommends the merge. The stage is `done` when the owner merges it. The next stage in the order is **A2**.
