# Open Items Read-out

## Deferred corrections, deferred build scope, and gaps for the build phases after Phase 0

| Item | Value |
|---|---|
| Document | Open items read-out |
| Version | 3.2 |
| Status | Draft for review |
| Scope | The work that version 3.2 of the specification set leaves open: peer-review corrections that are deferred or only partly done, deferred build scope, and gaps in companion documents. Open decisions are in the decision register. |
| Writing standard | ASD-STE100 Simplified Technical English |

---

## 1. How to use this read-out

Each item has an owner and the earliest phase that needs it. The phases are the roadmap phases of the Governance Tooling Design Specification (Section 23.2):

| Phase | Name | Plan |
|---|---|---|
| 0 | Foundations | [Build Phase 0](./build-phase-0.md) |
| 1 | First domains | Not yet written |
| 2 | Federation at scale | Not yet written |
| 3 | Intelligent governance | Not yet written |
| 4 | Optimization | Not yet written |

"Needed by" is the earliest stage or phase that cannot complete without the item. This read-out does not set dates, durations, or service levels. Program leadership sets durations (P-14).

When an item is closed, remove it from this read-out in the next version of the set. When closing it needs a decision, record the decision in the [decision register](./decisions.md).

**Summary**

| Group | Section | Open items |
|---|---|---|
| Decisions, questions, parameters, and placeholders | 2 | See the [decision register](./decisions.md) |
| Peer-review corrections deferred or partly done | 3 | 14 |
| Build scope deferred to later phases | 4 | 12 |
| Gaps in companion documents and evidence | 5 | 8 |

---

## 2. Decisions, questions, parameters, and placeholders

The [decision register](./decisions.md) is the only list of design decisions, questions, parameters, and placeholders. Its section "Pending decisions" lists every record that is Open or Needs review, sorted by criticality, with the owner and the phase that needs it. This read-out does not copy those records.

---

## 3. Peer-review corrections deferred or partly done

Findings B1 to m20 come from the peer review of set 12022026-0900. Findings DEF-01 to DEF-10 and R1 to R5 come from the peer review of set 12022026-1302 (`grok-peer-review.md` in that folder). Version 3.1 applies all blockers (B1 to B5) and all major findings (M1 to M13) of the first review. Version 3.2 applies DEF-01 to DEF-10 and R1, R2, and R5 of the second review in the specifications. Some corrections need more work outside the specifications, or are only partly done. The table lists them. A correction that is fully done is not in the table.

| Finding | What the specifications do | What remains | Owner | Needed by |
|---|---|---|---|---|
| B1 | Decision register; unique numbers; statuses synchronized | File an ODR for each confirmed decision. The register shows "To file". | Standards governance team | Phase 0 Stage 1 |
| M2, M8, M9, M11 | Runtime rules written in the Ontology Design Specification (Sections 11.4, 11.6 to 11.8, 14.7, 19) | Change the runtime design (PD v2.2) and the MVP backlog. Governance Section 25.1 lists the changes. | AI platform lead | Phase 1 |
| M3 | REQ-CTX-14, REQ-CTXG-4, isolation test | Prove it on real output variants. No variant is in Phase 0. | Data providers | Phase 1 (output variants) |
| M4 | REQ-CTX-15 (SHOULD); V-38 advisory finding | Decide whether the advisory finding becomes blocking after experience with real variants | Data classification owner; council | Phase 1 |
| M6 | View format, REQ-PV-1 to REQ-PV-3, `view` graph kind | Write the SHACL shape of the `nav:` vocabulary that rejects OWL axioms in a view. Answer Q-O14. | Standards governance team | Phase 1 |
| M7 | Profile rule in V-13 and the test rules | Answer Q19. Measure the share of modules outside OWL 2 EL, and set P-20 with that data. | Platform team | Phase 0 Stage 2 |
| M9 | REQ-TAX-20; P-23 | Set P-23 after a baseline on recorded questions. Change the runtime intent step (PD). | AI platform lead | Phase 1 |
| M12 | V-40 and REQ-LOS-6 | Run V-40 on the first real provider samples. Decide whether the data profile is published to consumers. | Data providers; platform team | Phase 1 |
| M13 | D-22 (proposed), P-22, risk row, metric row | Build the measurement: a recorded question set, the catch rate and false-alarm rate of each OBQC rule, and a retry baseline without OBQC repair. Set P-22. | AI platform lead | Phase 1 |
| m9 | README defines `{name}` (pattern variable) and `{{...}}` (value to fill) | Some older examples still mix the two forms. Normalize them in the next editorial pass. | Document owners | Phase 1 |
| m12 | Not done (optional) | Decide whether to keep one variant module for each variant or one variants module for each binding. The current design keeps one folder for each variant. | Data providers; standards governance team | Phase 1 (output variants) |
| m14 | New and changed text uses short sentences | Do one editorial pass of the older long sentences in the two large specifications. | Document owners | Phase 1 |
| m19 | REQ-UC-1 to REQ-UC-3 | Answer Q17. Create the register. Do the first maturity self-assessment at the end of Phase 0. | Council | End of Phase 0 |
| m20 | REQ-LIN-1 | Answer Q18. When yes, define the audit record fields in the runtime design. | Business owners; AI platform lead | Phase 1 |
| DEF-01, DEF-02 | Fast profile by the kind of claim (Test Section 11); OWL 2 profile split of the RTV and the Entity Schemas (Ontology Section 9.3, D-30, V-41); D-T3 and Q19 revised | Accept D-T3 and D-30. Answer Q19. | Platform team; standards governance team | Phase 0 Stage 2 |
| R1 | Aggregation (D-28) and rule output order (D-29) written into CRV 1.2, Section 11.6, and V-29 | Accept D-28 before Stage 3 and D-29 before the rule executors. Build the executors and V-29 (WP-G4, WP-G5). | Standards governance team | Phase 0 Stage 3 (D-28); Phase 1 (D-29) |
| R2 | Identity resolution pattern in REQ-TLV-5 and the PH-10 guidance | Decide PH-10 with the data providers. | Standards governance team; data providers | Phase 0 Stage 0 |
| R3 | Q26 opened; Section 11.6 step 2 says that the merge is open | Answer Q26 before the first question at canonical scope over more than one sub-domain. | Domain owners; AI platform lead | Phase 1 |
| R4 | WP-G15 (authoring converters) added to Phase 1 | Build WP-G15 before business owners join. | Platform team | Phase 1 |
| Datatypes (found in version 3.2) | `xsd:date` approved outside the OWL 2 datatype map; reasoner input transformation; V-42 (D-31) | Accept D-31. Test the transformation with the selected reasoners in WP-G2. | Standards governance team; platform team | Phase 0 Stage 2 |

---

## 4. Build scope deferred to later phases

Build Phase 0 keeps a small scope. These capabilities are designed in the specifications and are deferred:

| Capability | Work packages and checks | Depends on | Earliest phase |
|---|---|---|---|
| Request-context schemes | WP-O4 step 8; V-36 | PH-19; D-24 | 1 |
| Output variants and response shapes | WP-G4 step 7; WP-O6; V-37, V-38; P-21 | Context schemes; D-26 | 1 |
| Data-concept mappings to ontology terms and data model elements | WP-O4 steps 6 and 7; V-20 on these sets | P-18; PH-18; first canonical terms | 1 |
| Rule and hint retrieval | WP-G4 steps 3 and 5; V-28, V-31 | First rule catalogs | 1 |
| Formula checks and generators | WP-G4 step 4; WP-G5; V-10, V-11, V-29 | PH-09 (function library) | 1 |
| Fixture end-to-end test of rules and formulas | WP-O8 step 5 | WP-G5; retrieval test runner | 1 |
| Other test executors and gates | WP-G14 steps 6 (other kinds) to 8; V-33, V-35 | P-19 | 1 |
| Authoring converters and readable pull requests | WP-G15 | WP-G3; WP-G5 | 1 |
| Integration pipeline and enterprise release | WP-G6, WP-G11; V-21 to V-24 | P-01, P-02, P-08 | 1 |
| Graph build and load | WP-G13; GL-01 to GL-17; query pack | P-17; WP-G6 | 1 |
| Conflict detection and workflow integration | WP-G7, WP-G9 | WP-G6; P-06 | 2 |
| Impact analysis and AI-assisted detection | WP-G8; P-11 | WP-G6 | 3 |
| Documentation portal | WP-G12 | WP-G11 | 3 |

---

## 5. Gaps in companion documents and evidence

| # | Gap | Why it matters | Owner | Needed by |
|---|---|---|---|---|
| G-1 | The runtime design (PD v2.2) does not have the changes of Governance Section 25.1: TLV tool selection, variant order, digest check, deterministic intent, jurisdiction, OBQC as a secondary control, entitlement boundary, audit fields. | The runtime and the ontology contract differ until PD is updated. | AI platform lead | Phase 1 |
| G-2 | The MVP backlog does not have the changes of Governance Section 25.2 (CRV 1.2, TLV 1.1, the WP-G3 checks, V-40). | Backlog stories build the wrong versions. | Product owner of the platform | Phase 1 |
| G-3 | PD v2.2 and the MVP backlog still contain availability and latency figures and a delivery timeline that nobody committed. | Uncommitted numbers read as commitments. Replace them with parameters. | AI platform lead; program leadership | Phase 1 |
| G-4 | The domain owner names of Ontology Table 15-2 are proposed, not confirmed (decision register PH-05). | Ownership is hard to move later. | Council | Phase 1 |
| G-5 | REQ-GM-1 to REQ-GM-3 (governance metadata model) wait for owner confirmation (decision register Q25). | The registry design of WP-G1 uses them. | Standards governance team | Phase 0 Stage 1 |
| G-6 | No Phase 1 plan exists. | Deferred scope (Section 4) has no order or acceptance conditions. | Program leadership | End of Phase 0 |
| G-7 | Some corrections rest on recent research: one preprint on the false alarms of OBQC rules, and benchmarks of ontology-based query answering. The results come from other data and other models. | D-22, V-40, and REQ-TAX-20 rely on these results. | AI platform lead | Phase 1 (measure on own recorded questions, P-22) |
| G-8 | The first enterprise use cases are not in a register (REQ-UC-1). | The ontology can grow without a business reason. | Council | Phase 1 |

---

## 6. Source documents

- [Decision register](./decisions.md)
- [Build Phase 0](./build-phase-0.md)
- [Ontology Design Specification](./ontology-design-spec.md), Section 23
- [Governance and Tooling Design Specification](./governance-tooling-design-spec.md), Sections 23 and 25
- Peer review of set 12022026-0900 (`peer-review.md` in that folder)
