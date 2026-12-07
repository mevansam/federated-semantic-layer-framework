# Open Items Read-out

## Deferred corrections, deferred scope, and gaps

| Item | Value |
|---|---|
| Document | Open items read-out |
| Version | 4.2 |
| Status | Draft for review |
| Scope | The work that version 4.2 of the specification set leaves open: peer-review corrections that are deferred or only partly done, deferred build scope, and gaps in companion documents. Open decisions are in the decision register. |
| Writing standard | ASD-STE100 Simplified Technical English |

---

## 1. How to use this read-out

Each item has an owner and the earliest track, stage, or phase that needs it:

| Track or phase | Plan |
|---|---|
| Track A, Stages A0 to A11 | [Bootstrap build plan](./bootstrap-build-plan.md) |
| Phase 0 | [Adopter phase guide](./adopter-phase-guide.md), or the Phase 0 build of a domain pack, for example [financial services](./domains/financial-services/phase-0-build.md) |
| Phase 1 and later | The plan of each enterprise, from the phase plan template of the adopter phase guide |

"Needed by" is the earliest stage or phase that cannot complete without the item. This read-out does not set dates, durations, or service levels. Program leadership sets durations (P-14).

When an item is closed, remove it from this read-out in the next version of the set. When closing it needs a decision, record the decision in the [decision register](./decisions.md).

**Summary**

| Group | Section | Open items |
|---|---|---|
| Decisions, questions, parameters, and placeholders | 2 | See the [decision register](./decisions.md) |
| Peer-review corrections deferred or partly done | 3 | 21 |
| Scope deferred to later phases | 4 | 10 |
| Gaps in companion documents and evidence | 5 | 10 |

---

## 2. Decisions, questions, parameters, and placeholders

The [decision register](./decisions.md) is the only list of decisions. Its Section 2 lists the framework records that need the framework owner. Its Section 4 lists the enterprise decisions of each phase and stage. This read-out does not copy those records.

---

## 3. Peer-review corrections deferred or partly done

Findings B1 to m20 come from the peer review of set 12022026-0900. Findings DEF-01 to DEF-10 and R1 to R5 come from the peer review of set 12022026-1302 (`grok-peer-review.md` in that folder). Version 3.1 applies all blockers (B1 to B5) and all major findings (M1 to M13) of the first review. Version 3.2 applies DEF-01 to DEF-10 and R1, R2, and R5 of the second review in the specifications. Some corrections need more work outside the specifications, or are only partly done. The table lists them. A correction that is fully done is not in the table.

| Finding | What the specifications do | What remains | Owner | Needed by |
|---|---|---|---|---|
| B1 | Decision register; unique numbers; statuses synchronized | File an ODR for each confirmed decision. The register shows "To file". | Standards governance team | Phase 0 Stage 1 |
| M2, M8, M9, M11 | Runtime rules written in the Ontology Design Specification (Sections 11.4, 11.6 to 11.8, 14.7, 19) | Each enterprise changes its runtime platform. For financial services, pack Section 8 lists the changes to the runtime design (PD v2.2) and the MVP backlog. | AI platform lead of the enterprise | Phase 1 |
| M3 | REQ-CTX-14, REQ-CTXG-4, isolation test | Prove it on real output variants. No variant is in Phase 0. | Data providers | Phase 1 (output variants) |
| M4 | REQ-CTX-15 (SHOULD); V-38 advisory finding | Decide whether the advisory finding becomes blocking after experience with real variants | Data classification owner; council | Phase 1 |
| M7 | Profile rule in V-13 and the test rules; Q19 decided | Measure the share of modules outside OWL 2 EL in Track A, and give the data to the enterprises for P-20. | Framework owner | Track A, Stage A2 |
| M9 | REQ-TAX-20; P-23 | Set P-23 after a baseline on recorded questions. Change the runtime intent step (PD). | AI platform lead | Phase 1 |
| M12 | V-40 and REQ-LOS-6 | Run V-40 on the first real provider samples. Decide whether the data profile is published to consumers. | Data providers; platform team | Phase 1 |
| M13 | D-22 (decided), P-22, risk row, metric row | Build the measurement: a recorded question set, the catch rate and false-alarm rate of each OBQC rule, and a retry baseline without OBQC repair. Set P-22. | AI platform lead | Phase 1 |
| m9 | README defines `{name}` (pattern variable) and `{{...}}` (value to fill) | Some older examples still mix the two forms. Normalize them in the next editorial pass. | Document owners | Phase 1 |
| m12 | Not done (optional) | Decide whether to keep one variant module for each variant or one variants module for each binding. The current design keeps one folder for each variant. | Data providers; standards governance team | Phase 1 (output variants) |
| m14 | New and changed text uses short sentences | Do one editorial pass of the older long sentences in the two large specifications. | Document owners | Phase 1 |
| m19 | REQ-UC-1 to REQ-UC-3 | Each enterprise answers Q17, creates the register, and does the first maturity self-assessment at the end of Phase 0. | Council of the enterprise | End of Phase 0 |
| m20 | REQ-LIN-1 | Answer Q18. When yes, define the audit record fields in the runtime design. | Business owners; AI platform lead | Phase 1 |
| DEF-01, DEF-02 | Fast profile by the kind of claim (Test Section 11); OWL 2 profile split (Ontology Section 9.3, D-30, V-41); D-T3, D-30, and Q19 decided | Build and measure in Track A. | Framework owner | Track A, Stage A2 |
| R1 | Aggregation (D-28) and rule output order (D-29), decided | Build the executors and V-29 in Track A. | Framework owner | Track A, Stages A2 and A3 |
| R2 | Identity resolution pattern in REQ-TLV-5 and the PH-10 guidance | Each enterprise decides PH-10 with its data providers. | Standards governance team of the enterprise | Phase 0, Stage 3 |
| R4 | WP-G15 (authoring converters) | Build `onto-convert` in Track A. | Framework owner | Track A, Stage A3 |
| Datatypes (version 3.2) | `xsd:date` approved outside the OWL 2 datatype map; reasoner input transformation; V-42 (D-31, decided) | Test the transformation with the selected reasoners in Track A. | Framework owner | Track A, Stage A2 |
| Version 4.0 | Framework domain-neutral; financial-services content in the pack; two tracks; common tooling layer; all framework records decided in the framework decision review of 2026-12-03 | Do one editorial pass of the framework examples that still use financial-services terms (they are marked as examples from the pack). | Framework owner | Track A, Stage A0 |
| Version 4.1 | Agent skills and agents design specification; Stage A10 of the bootstrap build plan; D-45 to D-49 decided | The framework owner sets the names of the template repository and the image registry at the first release (D-49). Confirm the discovery folders of Claude Code, the two Grok Build apps (formerly Cursor), and GitHub Copilot again before Stage A10 starts, because vendors change them. For the Grok Build terminal app, confirm whether it reads `.agents/skills/` of the project, and the format of `.grok/agents/`. | Framework owner | Track A, Stage A10 |
| Version 4.2 | Corrections of the peer review of version 4.1 (see `v4.2-change-log.md` of set 12032026-2207). The `nav:` shapes of M6 are in Ontology Appendix I. | (1) Supply the release, URL, and checksum of the FIBO and Commons releases (`TBD-BEFORE-STAGE-A9`, REQ-PACK-1). (2) Set the value of `{framework-base}` before Stage A4 (D-50). (3) Measure the start time of the JVM runner on the fixture in Stage A2 (REQ-JVM-6). (4) Confirm the default rounding mode of formula outputs, `round half even` (Ontology Appendix H.2, step 5). (5) Confirm the draft definitions of `crv:path`, `crv:trigger`, `crv:severity`, `crv:effect`, and `crv:OutputBinding` (Ontology Appendix G).  | Framework owner | Track A, Stages A2 to A4, A9, and A11 (bootstrap build plan Section 3, owner inputs). `docs/build/framework-inputs.yaml` records each value, and the coding agent asks for it in the interview of the stage (bootstrap build plan Section 4.1). |
---

## 4. Scope deferred to later phases

Track A builds every tool of the common tooling layer. Phase 0 of an enterprise sets up the foundation. These capabilities need enterprise content or enterprise systems, so they wait for Phase 1 or later:

| Capability | Work packages and checks | Depends on | Earliest phase |
|---|---|---|---|
| Request-context schemes of the enterprise | WP-O4 step 8; V-36 | PH-19 | 1 |
| Output variants of real tools | WP-O6; V-37, V-38; P-21 | Context schemes | 1 |
| Data-concept mappings to ontology terms and data model elements | WP-O4 steps 6 and 7; V-20 on these sets | P-18; PH-18; first canonical terms | 1 |
| Rule and hint catalogs of the enterprise | WP-O7; V-08 to V-11, V-28, V-29, V-31 | PH-09; first rule owners | 1 |
| Enterprise adapters | Adapter parts of WP-G1, G3, G4, G9, G10, G11, G12, G13 | Q33; enterprise systems | 1 |
| First enterprise release | WP-G11 with the enterprise adapters | P-01, P-02, P-08 | 1 |
| Enterprise triple store | WP-G13 adapter | P-17 | 1 |
| Workflow integration with enterprise work tracking and messaging | WP-G9 adapters | P-06 | 2 |
| AI-assisted detection | WP-G7 LLM adapter; P-11 | Enterprise model gateway | 3 |
| Documentation portal hosting | WP-G12 adapter | Release publication | 3 |

## 5. Gaps in companion documents and evidence

| # | Gap | Why it matters | Owner | Needed by |
|---|---|---|---|---|
| G-1 | The financial-services runtime design (PD v2.2) does not have the changes of pack Section 8.1, the call envelope (Ontology REQ-TLV-13), the as-of date from the request (REQ-TLV-15), or the merge rules across sub-domains (REQ-LOS-7). | The runtime and the ontology contract differ until PD is updated. | AI platform lead of an enterprise that uses the pack | Phase 1 |
| G-2 | The financial-services MVP backlog does not have the changes of pack Section 8.2. | Backlog stories build the wrong versions. | Product owner of the platform | Phase 1 |
| G-3 | PD v2.2 and the MVP backlog still contain availability and latency figures and a delivery timeline that nobody committed. | Uncommitted numbers read as commitments. Replace them with parameters. | AI platform lead; program leadership | Phase 1 |
| G-4 | The domain owners of the candidate financial-services domains (pack Table 5-1) are not confirmed (PH-05). | Ownership is hard to move later. | Council of the enterprise | Phase 1 |
| G-6 | Track A has not started. The bootstrap-build template does not exist. | No enterprise can start Phase 0. | Framework owner | Track A |
| G-7 | Some corrections rest on recent research: one preprint on the false alarms of OBQC rules, and benchmarks of ontology-based query answering. The results come from other data and other models. | D-22, V-40, and REQ-TAX-20 rely on these results. | AI platform lead of each enterprise | Phase 1 (measure on own recorded questions, P-22) |
| G-8 | The first enterprise use cases are not in a register (REQ-UC-1). | The ontology can grow without a business reason. | Council of the enterprise | Phase 1 |
| G-9 | The draft definitions of the neutral core do not exist yet. | Enterprises confirm them in Phase 0 (PH-08). | Framework owner | Track A, Stage A4 |
| G-10 | Only one domain pack exists. The retail sample is an illustration, not a pack. | Enterprises in other industries do Phase 0 without a pack. | Framework owner | After Track A |
| G-11 | The license of the machine-readable files of the OMG Commons Ontology Library release that the financial-services pack pins is not confirmed. FIBO states the MIT license. | A pack release needs the license of each pinned release (Governance REQ-LIC-4). | Framework owner | Track A, Stage A11 |
---

## 6. Source documents

- [Decision register](./decisions.md)
- [Bootstrap build plan](./bootstrap-build-plan.md)
- [Adopter phase guide](./adopter-phase-guide.md)
- [Financial-services pack](./domains/financial-services/fs-domain-spec.md)
- [Ontology Design Specification](./ontology-design-spec.md), Section 23
- [Governance and Tooling Design Specification](./governance-tooling-design-spec.md), Sections 23 and 25
- Peer review of set 12022026-0900 (`peer-review.md` in that folder)
- Peer review of set 12022026-1302 (`grok-peer-review.md` in that folder)
