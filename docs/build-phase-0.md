# Build Phase 0

## Purpose

This plan defines the first build stages for the `federated-semantic-layer-framework` repository. The repository is one monorepository with folder-level code owners (Q10).

The plan uses the work packages in the Governance Tooling Design Specification, the Ontology Design Specification, and the Test Design Specification. It groups them into an initial foundation release.

Read the [Glossary](./glossary.md) for the terms and acronyms that this document uses. The [decision register](./decisions.md) lists the decisions that this plan uses. The [open items read-out](./open-items-readout.md) lists the work that this plan defers.

This document is a plan only. Do not create or change software, pipeline files, RDF modules, or generated artifacts until the user has reviewed and approved the repository design and this plan.

**Changes in version 3.2.** This version applies the corrections of the peer review of set 12022026-1302:

- Stage 0 plans D-28 (aggregation in formula inputs) for Stage 3, because CRV 1.2 includes it.
- Stage 1 creates the `governance/` folder for the configuration and the Ontology Decision Records.
- Stage 2 builds the closure builder with the EL closure and the full closure, check V-41 (OWL 2 profile split, D-30), and check V-42 with the datatype transformation for `xsd:date` (D-31). The fast profile is used on the EL closure, by the kind of claim (Test Design Specification Section 11).
- Stage 3 checks the standards modules with the standards shape set of V-02, and checks the TLV shape with its own samples. RTV 1.2 has a main part in OWL 2 EL and a characteristics part. CRV 1.2 adds aggregation; TLV 1.1 adds system-of-record claims.
- Stage 5 checks the three worked-example tool descriptors and their system-of-record claim.

**Changes in version 3.1.** This version applies the corrections of the peer review of set 12022026-0900 (Section 6 of that review):

- Stage 0 puts the decision register in force and resolves its Critical records, including the partitioning taxonomy source (PH-04) and the fixture test namespace (D-23). P-17 and P-19 no longer block Phase 0.
- Stage 2 adds the checks that the shared modules and the fixture need: V-13 with the OWL 2 EL profile test, V-14, V-26, V-27, V-39, and V-40, and the `tool` test executor.
- Stage 3 builds CRV 1.2 and TLV 1.1.
- Stage 4 defers the request-context schemes and V-36.
- Stage 5 puts the fixture in the test namespace and proves the tool order. It defers rule retrieval and formula outputs.

## Approval gate

The work is blocked until the user has reviewed:

1. [Repository Design Specification](./repository-design-spec.md);
2. [Test Design Specification](./test-design-spec.md);
3. the [decision register](./decisions.md), with the records that need review; and
4. this phase plan.

After review, record the approved scope and decisions. Do not treat silence or a draft approval as consent to build.

## Initial outcome

After approval, the initial build should provide:

- the approved repository structure;
- a registry, a governance configuration, and a decision register in force;
- a repeatable module validation pipeline, with the checks that the shared modules and the fixture need;
- initial shared ontology vocabularies (core, RTV, CRV 1.2, TLV 1.1, `ent`);
- a taxonomy hub structure with the partitioning taxonomy, and the user intent / journey task scheme and the data-concept scheme as the first lens schemes;
- the test framework core (`onto-test`), the test checks, and the static `tool` test executor;
- one worked example as a test fixture in the reserved test namespace, with a proof that it cannot enter a release; and
- documented checks and acceptance results.

The initial build does not provide production domain content, a production runtime, or a full governance platform.

## Work sequence

### Stage 0: Review and decisions

**Purpose:** Resolve scope and required decisions before implementation.

**Actions:**

1. Review the repository design, the decision register, and this plan.
2. Confirm the ownership boundaries. The monorepository model is decided (Q10).
3. Put the [decision register](./decisions.md) in force. From this point, every decision, question, parameter, and placeholder is recorded there, and only there.
4. Resolve every register record with criticality **Critical**. At version 3.2 these are:
   - the proposed decisions that Phase 0 builds on: D-21 (tool definition digest), D-23 (test namespace), D-25 (binding IRI space), and D-27 (concept-valued jurisdiction);
   - Q21 (source-control, identity, and CI services) and Q24 (first domain and the sources of its first lens taxonomies);
   - PH-01 (base IRI), PH-04 (partitioning taxonomy source), PH-10 (instance IRI policy), and PH-15 (payload mapping language). Check V-40 needs PH-10 and PH-15 to run the fixture mappings. If they are not decided, remove V-40 from Stages 2 and 5 and record it as deferred.
5. Plan the records with criticality **High** for the stage that needs them, for example D-19 and Q23 for Stage 1; D-T3, D-T4, D-30, D-31, Q-O15, Q19, and P-20 for Stage 2; and D-28 for Stage 3. The register gives the stage for each record.
6. Leave the records with criticality **Medium** or **Low** open. Phase 0 does not need them. Examples: D-22, D-24, D-26, D-29, Q26, P-17, P-19, and P-21 to P-23.
7. Record each decision as the register requires: set the status to Decided, write the final decision, add the reference to the section that specifies it, and file the ODR.

**Exit conditions:**

- The user approves the documents.
- The decision register is in force, and every Critical record is Decided, or is removed from the Phase 0 scope with a recorded reason.
- Named owners accept the proposed resource areas.
- Required values are decided or are explicitly kept out of the initial scope.
- The team records unresolved items and their owners.

Do not start Stage 1 until all exit conditions are met.

### Stage 1: Repository and governance foundation

**Specification work packages:** WP-G1 and WP-O1.

**Actions:**

1. Create the approved repository structure: `source/` for the tools, libraries, and examples, `semantic-model/` for the shared and federated resources, `governance/` for the configuration and the Ontology Decision Records, and `docs/` for the specifications and the decision register.
2. Set up repository ownership and access rules.
3. Define the registry schema and load approved owners.
4. Add the governance configuration (`governance/config/governance-parameters.yaml`) with undecided parameters marked as undecided. File an ODR in `governance/odr/` for each Decided record of the decision register.
5. Register approved namespaces and prefixes. Reserve the namespace `{base}test/` and the module prefixes that start with `t-` (REQ-NS-5).
6. Add the approved module and manifest templates. The manifest templates include `test_only` and the requirements record (`purpose`, `scope`, `intended_users`, `competency_questions`).

**Acceptance conditions:**

- Every governed area has a defined owner.
- The registry can answer the ownership and dependency queries in the Governance Tooling Design Specification.
- Every module manifest identifies its owner, version, imports, module type, and `test_only` value.
- The registry refuses a production module with a `t-` prefix or an IRI in `{base}test/`.
- A tool fails closed when it needs an undecided value. A tool does not stop because a parameter of another step is undecided (REQ-CFG-4).
- The code owner file maps each folder to its owner.

### Stage 2: First validation pipeline

**Specification work packages:** WP-G2, WP-G3, WP-G14 (steps 1 to 5, and the `tool` executor of step 6), and WP-G4 (steps 1, 2, and 6, for the fixture only).

**Actions:**

1. Select and pin the approved validation tools. Select the reasoner of the fast profile (Q19).
2. Create the shared module pipeline.
3. Implement the module checks of WP-G3:
   - V-01 to V-09, V-12, V-15, V-16, V-18, and V-30;
   - V-13 at module level on the EL closure, with the OWL 2 EL profile test. When the EL closure is outside OWL 2 EL, V-13 uses the full profile on the full closure (Test Design Specification Section 11);
   - the closure builder with the EL closure and the full closure (Ontology Design Specification REQ-PROF-5);
   - V-14 on the full closure;
   - V-41: the OWL 2 profile split;
   - V-42: datatypes, and the datatype transformation of the reasoner input (Ontology Design Specification REQ-DT-3);
   - V-26: the TLV shape, the digest compare against the recorded tool definition, and the text scan;
   - V-39: no `test_only` module and no IRI in `{base}test/` in a release candidate.
4. Implement V-27 (static input resolvability, no input cycle) with the tool index.
5. Implement V-40 (ontology and data conformance) on the recorded samples of the fixture.
6. Report check results and semantic diffs in the review workflow.
7. Check that approvals match registered owners.
8. Build steps 1 to 5 of WP-G14: the test manifest schema and check V-32, test discovery, the planner, the closure builder, the executors for `cq`, `cq-empty`, `verify`, `entail`, `not-entail`, `consistency`, and `shape`, the comparer and reporters, and inherited test collection (check V-34). The Test Design Specification Section 19 defines the steps.
9. Build the static `tool` executor of WP-G14 step 6: call order from input dependencies, output variant selection, and the digest test.

**Acceptance conditions:**

- The pipeline passes on a valid sample module.
- Each implemented check fails on a prepared invalid module. The prepared defects include the defects that WP-G3 lists: an inconsistent module, a module outside OWL 2 EL that the fast profile would pass, a tool descriptor with no schema digest, a recorded tool definition with a different digest, a description with an instruction to the model, and a production module that imports a `test_only` module.
- V-40 fails on a sample payload with a literal of the wrong datatype and on a sample payload with two values of a functional property.
- The pipeline reports the module, check, and failure clearly.
- The pipeline does not publish an enterprise release.
- The `onto-test` runner passes the tests of a valid sample module and reports a failure for a prepared invalid sample. For a closure outside OWL 2 EL, it runs a failed positive `fast` test again with the full profile (T-TF-4), and it reports `error` for a `fast` absence test (T-TF-17).
- The other executors of WP-G14 step 6, and steps 7 and 8 (V-33, V-35, the scaffolder), stay out of scope until their module types exist.

### Stage 3: Shared semantic resources

**Specification work packages:** WP-O2, and WP-O3 when its inputs are decided.

**Actions:**

1. Create candidate shared modules for the core, RTV, CRV, TLV, and `ent` vocabularies. The RTV is version 1.2.0, with a main part in OWL 2 EL and a characteristics part (D-30). The CRV is version 1.2.0: `crv:jurisdiction` is an object property whose values are jurisdiction concepts (D-27), and `crv:aggregation` names the aggregation of a multi-value input (D-28). The TLV is version 1.1.0: it has `tlv:schemaDigest` and its shape property (D-21), and the system-of-record claim terms and their shape.
2. Add a label and a definition to each class and property, from the tables of the Ontology Design Specification. Add the owner and the maturity to each module header (WP-O2 step 6).
3. Add a manifest to each module, with the requirements record (Ontology Design Specification Section 5.3).
4. Add the shape sets of V-02 by module type, with the deprecation rule (Governance Tooling Design Specification Section 8.3 and Appendix B).
5. Add external extracts and alignment modules only after the external versions and IRIs are verified (PH-02, PH-03).
6. Keep unresolved core definitions provisional and open an owner work item.

**Acceptance conditions:**

- The modules pass V-01, V-02 (standards shape set), V-07, V-13, V-14, V-41, and V-42. The main parts of the core and the RTV are in OWL 2 EL.
- The TLV shape passes its valid samples and rejects its invalid samples. Stage 5 checks the worked-example descriptors.
- Every required term has an owner and maturity.
- No placeholder is replaced with an invented value.
- No domain module depends directly on a full external standard.

Do not start WP-O3 until its release and IRI inputs are decided.

### Stage 4: Taxonomy hub foundation

**Specification work packages:** WP-G10, and WP-O4 steps 1 to 5.

**Actions:**

1. Implement only the approved taxonomy adapters.
2. Register and ingest the approved partitioning taxonomy (PH-04).
3. Register the user intent / journey task scheme and the data-concept scheme when their owners approve them (PH-17). Keep the hub open to other taxonomies.
4. Create empty reference scheme areas only for schemes with named owners (PH-12).
5. Define the navigation vocabulary (`nav:`) and its SHACL shapes.
6. Add the partition overlay only after the Enterprise Ontology Council approves its content.

**Acceptance conditions:**

- The hub preserves stable identifiers from approved sources.
- The hub can validate and diff an ingested taxonomy.
- The partition overlay contains only approved decisions.
- The taxonomy checks V-19 and V-20 pass on the approved test data.

**Deferred.** The request-context schemes (`ctx-segment`, `ctx-channel`, `ctx-jurisdiction`), WP-O4 step 8, and check V-36 move to the plan for output variants. WP-O4 steps 6 and 7 (data-concept mappings to canonical terms and data model elements) wait for P-18 and for the first canonical terms.

### Stage 5: Worked example fixture

**Specification work package:** WP-O8 (steps 1 to 4 and 6).

**Actions:**

1. Use the household wealth-planning example from the Ontology Design Specification (Section 18).
2. Put all fixture modules in the reserved test namespace `{base}test/`, with `t-` module prefixes and `test_only: true` (D-23). Split the `hh` and `hld` Entity Schemas into main parts and characteristics parts (Ontology Design Specification Section 18.4).
3. Add the test data for one household, with synthetic values.
4. Add the recorded sample payloads and the recorded tool definitions of the three tools. Compute the digest of each recorded definition and store it in the tool descriptor.
5. Add the system-of-record claim for `acct:accountId` (Ontology Design Specification Section 18.5).
6. Add a `tool` test with the expected call order of Ontology Design Specification Section 18.5.
7. Run the in-scope module checks on the fixture in every pipeline change.

**Acceptance conditions:**

- The fixture passes all blocking checks that are in scope, including V-26 on the three tool descriptors and the claim, V-27, V-39, and V-40.
- The `tool` test gives the call order CustomerProfile, then WealthPlanning, then AccountData.
- A `tool` digest test with a changed recorded definition gives no call and a context gap.
- A release candidate that includes a fixture module fails V-39.

**Deferred.** The end-to-end test of rule retrieval and formula outputs (WP-O8 step 5) needs the generators (WP-G5) and the retrieval test runner (WP-G4). It moves to the next plan.

The fixture may start when the required shared vocabulary modules are available.

## Work package dependency summary

The initial work follows these dependencies:

```text
Approval, decision register, and Stage 0 decisions
  -> WP-G1 and WP-O1
  -> WP-G2
  -> WP-G3

WP-G3
  -> WP-G14 (steps 1 to 5, then the tool executor of step 6)
  -> WP-G4 (steps 1, 2, and 6, for the fixture only)

WP-O1, WP-G3, and approved ontology inputs
  -> WP-O2 (CRV 1.2, TLV 1.1)
  -> WP-O3, when external inputs are decided

WP-G1 and WP-O1
  -> WP-G10
  -> WP-O4 (steps 1 to 5)

WP-O2, WP-G14 tool executor, and WP-G4 fixture steps
  -> WP-O8 (without step 5)
```

Do not start a work package before its dependencies are complete. Do not begin other WP-G4 steps or later tooling work in this initial build unless the user approves an expanded scope. WP-G13 (graph build and load) depends on WP-G6, so it is out of scope. WP-G14 starts after WP-G3.

## Out of scope for the initial build

- Production domain and sub-domain content.
- Production provider bindings, credentials, or live endpoints.
- Enterprise release publishing and runtime APIs (WP-G11).
- Request-context schemes and check V-36 (WP-O4 step 8).
- Output variants and their checks V-37 and V-38 (WP-G4 step 7 and WP-O6), and the response shapes of provider bindings.
- Rule and hint retrieval (V-28, V-31), formula checks (V-29), and the generators (WP-G5). The fixture end-to-end test of rules and formulas waits for them.
- Graph build and load into a triple store (WP-G13), the query pack, and the load checks GL-01 to GL-17.
- Conflict detection and AI-assisted detection.
- Full impact analysis and workflow automation.
- The coverage gate V-33 and the negative-test check V-35.
- Documentation portal and consumer integrations.
- The runtime changes of Governance Tooling Design Specification Section 25, including the OBQC measurement (D-22).
- Production deployment.

The specifications define later work packages for these capabilities. Add them only in a later approved plan. The [open items read-out](./open-items-readout.md) lists them by phase.

## Risks and controls

| Risk | Control |
|---|---|
| An undecided parameter is treated as a default | Keep it marked undecided. Stop the tool when the value is required. |
| Test content is treated as production content | Reserved test namespace, `t-` prefixes, `test_only: true`, and check V-39. Stage 5 proves the rejection. |
| A shared resource gets a domain-specific meaning | Require shared-resource owner approval. Keep domain terms in the federated area. |
| A canonical ontology includes provider details | Keep tool descriptors and mappings in provider bindings scoped to sub-domains. |
| Generated output differs from its source | Generate output in the pipeline. Do not edit generated files by hand. |
| A fast reasoner passes a module that it cannot reason about completely | The profile split keeps the EL closure in OWL 2 EL. The profile test runs before the fast profile. Outside the profile, absence claims and V-13 use the full profile, and failed positive claims run again with the full profile. Integration runs every absence claim and V-13 on the full closure. |
| Two tools compute a different digest for one tool definition | Decide the canonical digest input before Stage 2 (Q-O15). Test the digest code on the recorded definitions of the fixture. |
| The ontology and the provider data disagree, and the disagreement shows only at run time | V-40 on recorded samples before release. |
| Decision numbers or statuses drift between documents | The decision register is the authoritative list. Change it first. |
| A build starts before review | Enforce the approval gate in this plan. No implementation work starts before approval. |

## Completion criteria

The initial build is complete when:

1. The approved repository structure exists, and the decision register is in force.
2. Ownership and registry records are in place, with the test namespace reserved.
3. The in-scope module pipeline passes valid samples and rejects prepared invalid samples.
4. Approved shared modules (including CRV 1.2 and TLV 1.1) and taxonomy inputs pass their checks.
5. The worked example passes the in-scope checks, and its `tool` test gives the expected call order.
6. A release candidate that includes the fixture fails V-39.
7. No production release or deployment occurs without separate approval.
8. The team records results, known limits, and deferred work in the open items read-out.

## Source specifications

- [Decision register](./decisions.md).
- [Governance Tooling Design Specification](./governance-tooling-design-spec.md), Sections 12, 18 to 24, and Appendix B.
- [Ontology Design Specification](./ontology-design-spec.md), Sections 5, 6, 11, 18, and 22 to 24.
- [Repository Design Specification](./repository-design-spec.md).
- [Test Design Specification](./test-design-spec.md), Sections 8, 11, 12, and 17 to 20.
- [Open items read-out](./open-items-readout.md).
