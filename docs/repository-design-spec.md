# Semantic Layer Governance Repository Design Specification

## Purpose

This document defines two repository layouts:

1. the **distribution repository**, `federated-semantic-layer-framework`. It holds the framework specifications, the domain packs, and the bootstrap-build template (D-33, D-37);
2. the **enterprise repository**. An enterprise creates it from the bootstrap-build template (`onto-gov init`). It holds the governance and validation tools, the shared and federated semantic resources of the enterprise, its decisions, and its tests.

**Version 4.0.** The framework is domain-neutral, and the bootstrap-build template is the distributed base of every enterprise repository. Version 3.2 described one repository that held both the specifications and the enterprise content. This version separates them.

Read the [Glossary](./glossary.md) for the terms and acronyms that this document uses.

The enterprise repository holds:

- governance and validation tools, from the template;
- shared semantic resources: the standards vocabularies and the neutral core from the template, the core extension of the domain pack, and the enterprise extraction and alignment modules;
- domain, sub-domain, and product-domain semantic resources;
- decisions, owners, registries, and the governance configuration;
- fixtures, examples, and tests; and
- enterprise documents.

This document maps the layouts to the Governance Tooling Design Specification and the Ontology Design Specification. It does not replace their requirements.

## Distribution repository layout

```text
federated-semantic-layer-framework/
  LICENSE                           Apache License, Version 2.0 (Q32)
  NOTICE                            copyright notice: Mevan Samaratunga
  CONTRIBUTING.md                   contribution rules, with the Developer Certificate of Origin
  docs/
    README.md, glossary.md, decisions.md, open-items-readout.md
    ontology-design-spec.md, governance-tooling-design-spec.md,
    test-design-spec.md, repository-design-spec.md
    bootstrap-build-plan.md         Track A
    adopter-phase-guide.md          Track B, with the phase plan template
    domains/
      financial-services/
        fs-domain-spec.md
        phase-0-build.md
        decisions.yaml
    tmp/
      {MMDDYYYY-HHMM}/              timestamped working versions and their reviews

  bootstrap-build/                  the template; it becomes the enterprise repository
    (the enterprise repository layout below)
    packs/
      financial-services/           pack content: core extension, extraction specifications,
                                    fixture; decisions from docs/domains/financial-services/
```

Store each working version of the documents in its own timestamped folder in `docs/tmp/{MMDDYYYY-HHMM}/`, with the reviews of that version. Copy the approved version in place to `docs/` and commit it. Do not change a timestamped folder after a later version exists.

The bootstrap-build template is published as a GitHub template repository (D-37). `onto-gov init --pack <pack>` creates an enterprise repository from it and applies the pack. The `packs/` folder is not copied into the enterprise repository. Only the selected pack is applied.

A pack does not contain the files of an external ontology. It contains the pinned release identifiers and checksums. `onto-gov init` gets the releases into `vendor/` of the enterprise repository (Governance Tooling Design Specification REQ-LIC-3).

## Design rules

1. Keep tool source in `source/`. The template owns it. An enterprise changes it only through a new template version or an adapter.
2. Keep RDF source and semantic resources in `semantic-model/`.
3. Keep shared resources separate from federated domain resources.
4. Give each resource one owner.
5. Keep canonical ontologies free of tool and source-system details.
6. Store product- or service-specific provider bindings under `product-domains/` and link each binding to one or more approved sub-domain scopes.
7. Keep product-domain views separate from ontology ownership and specialization.
8. Keep authored source separate from generated output.
9. Do not invent values for undecided parameters or placeholders.
10. Include only approved resources in a release.
11. Represent intent, journey, and data-concept taxonomies as SKOS concept schemes. Do not use them as OWL class hierarchies.
12. Keep intent profiles, taxonomy mappings, canonical meanings, and provider field mappings in their separate owner-controlled areas.
13. Keep the taxonomy hub open to new sources and schemes. Treat the intent/job (customer journey) and data-concept taxonomy families as the first navigation priority, not the complete taxonomy set.

## Enterprise repository layout

```text
{enterprise-repository}/
  .github/
    workflows/            CI workflows of the template (pull request, integration, release)
    CODEOWNERS            generated from governance/owners.yaml

  docs/
    {enterprise documents and phase plans}

  governance/
    decisions.yaml        enterprise decision outcomes (source of truth)
    template.lock         template and pack versions, digests of template-owned and pack-owned files (D-44)
    catalog/
      decision-catalog.yaml   from the template; the decisions that each phase needs
    owners.yaml           owners and groups (identity reference adapter)
    config/
      governance-parameters.yaml   generated by onto-gov config build
      adapters.yaml       the adapter that each workflow uses
    odr/
      ODR-{number}.md
    work-items/           work tracking reference adapter

  registries/
    tools.yaml            tool registry reference adapter
    scopes.yaml           policy service reference adapter
    consumers.yaml        registered consumers of terms and tools, with their contract tests (REQ-GM-3)
    data-assets/          data catalog reference adapter

  inbox/
    taxonomies/           taxonomy source reference adapter
    runtime-feedback/     runtime feedback reference adapter

  vendor/                 pinned external ontology releases, with checksums

  fixtures/
    reference/            the domain-neutral reference fixture
    {pack}/               the fixture of the applied domain pack

  source/
    apps/
      cli/
      services/
    libs/
      rdf/
      validation/
      registry/
      taxonomy/
      catalog/
      graph/
      testing/
      generators/
      release/
    examples/
    tests/
      unit/
      integration/
      fixtures/
    pipelines/
    templates/

  semantic-model/
    shared/
      ontologies/
        core/
        core-{pack}/          core extension of the applied domain pack
        rtv/
        crv/
        tlv/
        ent/
        external-extracts/
        alignments/
      taxonomies/
        navigation/
          nav.ttl
          nav-shapes.ttl
        schemes/
          {scheme}/
            {version}/
              scheme.ttl
              manifest.yaml
              tests/
        partition-overlay/
        crosswalks/
        mappings/
          to-ontology/
            *.sssom.tsv
          to-data-assets/
            reviewed-mappings/
        registries/
          scheme-index.ttl
          mapping-index.ttl
      rules/
        enterprise/
      process-models/
        {process}/
          {version}/
            process.bpmn
            manifest.yaml
            tests/
      functions/
      templates/

    federated/
      domains/
        {domain}/
          process-models/
            {process}/
              {version}/
                process.bpmn
                manifest.yaml
                tests/
          taxonomies/
            schemes/
              {scheme}/
                {version}/
                  scheme.ttl
                  manifest.yaml
                  tests/
            mappings/
              to-ontology/
                *.sssom.tsv
              to-data-assets/
                reviewed-mappings/
          canonical/
            {prefix}/
              entity-schema/
              rule-schema/
              rule-catalog/
                rules/
                hints/
                linked/
                generated/
              tests/
          subdomains/
            {subdomain}/
              entity-schema/
              rule-schema/
              rule-catalog/
                rules/
                hints/
                linked/
                generated/
              tests/
      product-domains/
        {product-domain}/
          manifest.yaml
          process-models/
            {process}/
              {version}/
                process.bpmn
                manifest.yaml
                tests/
          views/
            {view}/
              view.ttl
              manifest.yaml
              tests/
            intent-profiles/
              {profile}/
                profile.ttl
                manifest.yaml
                tests/
          taxonomies/
            schemes/
              {scheme}/
                {version}/
                  scheme.ttl
                  manifest.yaml
                  tests/
          provider-bindings/
            {binding}/
              provider-binding.ttl
              manifest.yaml
              mappings/
              profiles/
              sor-claims.ttl
              samples/
              definitions/
              response-shapes/
                {variant}/
                  shape.ttl
                  manifest.yaml
                  tests/
              tests/
          tests/

  build/                  generated: graph, releases, documentation, notifications, catalog
```

The braces show names that the owner or registry must define. Do not create a directory with braces as its name.

The tree shows the target logical layout. Empty folders may not appear in version control. This design uses one monorepository with folder-level code owners. The owner decided this model (Q10 in the [decision register](./decisions.md)). A folder MAY move to its own repository later when it needs separate access control. The build plan defines when teams may add source files.

## Directory responsibilities

### `docs/`

Store the enterprise documents here: phase plans made from the template of the [adopter phase guide](./adopter-phase-guide.md), operating instructions, and forum records. The framework specifications stay in the distribution repository. The enterprise refers to the framework version that it uses (`framework_version` in the decision file).

### `governance/`

Store the decision file (`decisions.yaml`), the decision catalog of the template, the owners, the generated governance configuration (`config/governance-parameters.yaml`, Governance Tooling Design Specification Section 20.4 and Appendix E), the adapter selection (`config/adapters.yaml`), the Ontology Decision Records (`odr/ODR-{number}.md`, Section 15), and the file-based work items here. The council and the standards governance team own this folder. A decision outcome needs an accepted ODR (REQ-ODR-1).

### `registries/`, `inbox/`, `vendor/`, and `fixtures/`

These folders hold the data of the file-based reference adapters (Governance Tooling Design Specification Table 25-4), the pinned external releases, and the fixtures. When an enterprise connects an enterprise adapter, the matching folder is no longer used. The exception is `registries/consumers.yaml`: it is the source of the consumer registrations (Governance Tooling Design Specification Table 19-1) and stays in use.

Keep design specifications distinct from implementation plans. Update related documents when an approved design decision changes the layout.

### `source/`

Store governance and validation software here.

| Directory | Responsibility |
|---|---|
| `apps/cli/` | Command-line applications for local checks and controlled repository tasks |
| `apps/services/` | Governance services, when the approved scope needs them |
| `libs/` | Reusable code for RDF handling, validation, the registry, taxonomy processing, catalog adapters, generators, and releases |
| `examples/` | Small, non-production examples that explain tool use. The fixtures are in `fixtures/` at the repository root. Their modules use the reserved test namespace `{base}test/`, module prefixes that start with `t-`, and `test_only: true` (Ontology Design Specification REQ-NS-5). |
| `tests/` | Tests and test fixtures for the software |
| `pipelines/` | Reusable pipeline definitions and configuration |
| `templates/` | Templates for tool and repository outputs |

Keep a tool in an app when a user or pipeline runs it directly. Put reusable functions in a library. Do not copy the same validation logic into multiple apps.

Use `libs/catalog/` for adapters to approved metadata catalogs, including the approved enterprise data model metadata source. An adapter may read model metadata and normalize stable identifiers. It must not bypass provider bindings or provide runtime access to client data.

Use `libs/testing/` for the ontology test runner. The command `onto-test` is in `apps/cli/`. Each module keeps its tests in its own `tests/` folder. The Test Design Specification defines the test format and rules.

Use `libs/graph/` for the graph builder and loader. They build the semantic model as named graphs and load them as triples into the knowledge graph. Appendix F of the Governance and Tooling Design Specification defines the design.

### `semantic-model/shared/`

Store resources that have shared enterprise meaning here.

| Directory | Responsibility |
|---|---|
| `ontologies/core/` | Enterprise core ontology |
| `ontologies/rtv/` | Relationship-Type Vocabulary |
| `ontologies/crv/` | Common Rule Vocabulary and its shapes |
| `ontologies/tlv/` | Tool Vocabulary and its shapes |
| `ontologies/ent/` | Annotation and governance vocabulary |
| `ontologies/external-extracts/` | Versioned, approved extracts from external standards |
| `ontologies/alignments/` | Alignment axioms and mapping sets for external standards |
| `taxonomies/navigation/` | The taxonomy navigation vocabulary and its SHACL shapes |
| `taxonomies/schemes/` | Enterprise-wide and shared SKOS concept schemes, including common intent, capability, journey, and data-concept schemes |
| `taxonomies/partition-overlay/` | The approved enterprise subject-area partition overlay |
| `taxonomies/crosswalks/` | Crosswalks between taxonomy schemes |
| `taxonomies/mappings/to-ontology/` | Approved SSSOM mappings from shared taxonomy concepts to canonical ontology terms |
| `taxonomies/registries/` | Indexes for registered schemes and mapping sets across shared and federated owners |
| `rules/enterprise/` | Enterprise-level rule instances, if the owner approves them |
| `functions/` | Approved function definitions and test vectors for rule execution |
| `templates/` | RDF and manifest templates for governed modules |

Shared resources have one registered owner. Domain resources can import or reference shared resources under the dependency rules in the Ontology Design Specification.

Do not put a domain-specific term, rule, hint, tool descriptor, or provider mapping in `shared/`.

A SKOS concept scheme is a controlled vocabulary. It is not an OWL schema and it does not define business classes. Put an enterprise-wide scheme in `shared/`. Put a domain-owned scheme with its domain. Put a product-owned product catalog or journey scheme with its product domain. Register all schemes in the taxonomy hub. Do not copy a source scheme into `shared/` only to make it visible to agents.

The shared `nav:` vocabulary defines navigation metadata for intent profiles. It does not define customer intent facts or change business ontology meaning. Store crosswalks between SKOS schemes in `taxonomies/crosswalks/`. Store shared mappings from taxonomy concepts to canonical classes or properties in `taxonomies/mappings/to-ontology/`. Store domain-owned mappings with the domain whose canonical terms they target. Select a mapping relation that states the approved meaning. Do not assert identity or equivalence by default.

The intent/job (customer journey) and data-concept schemes form the first navigation path through the graph. An intent profile links a customer job or journey task to capabilities, product views, required ontology terms, data concepts, and approved scopes. Data-concept mappings then link the information subject to canonical terms and registered data model elements. The hub remains open to other taxonomy sources and schemes.

### `semantic-model/federated/domains/`

Store resources that a domain or sub-domain owner manages here.

Each domain has a canonical area. Each canonical ontology has separate Entity Schema, Rule Schema, and rule catalog areas.

Each domain may also have sub-domain areas. A sub-domain may extend its approved canonical parents. It must not redefine canonical meaning.

Keep canonical ontologies free of tool and source-system details. Store product- or service-specific provider bindings in the product-domain area. Link each binding to the approved sub-domain scope or scopes that define its terms.

Store a domain-owned data-concept scheme in `taxonomies/schemes/{scheme}/{version}/`. Store its mapping to canonical classes and properties in `taxonomies/mappings/to-ontology/`. These mappings classify and navigate terms. They do not replace the canonical Entity Schema or assert equivalence.

Store reviewed mappings from domain data concepts to data model elements in `taxonomies/mappings/to-data-assets/`. Elements may include logical semantic models, dimensions, measures, and metrics, and physical databases, schemas, tables, views, and columns when the enterprise data model metadata source exposes them. Record the stable source identifier, object type, model version or extraction time, target concept or ontology term, owner, relation, and review status. Keep data model catalog metadata in its approved source catalog. Store references and mappings here; do not copy the full data model catalog into the ontology repository.

The mapping links the ontology graph to the enterprise data model. It does not decide which system is authoritative for every definition. Record the approved source of meaning and any difference with the term owner.

Store tests with the modules they test. The tests in the domain's `tests/` directory may cover interactions across its modules.

### `semantic-model/federated/product-domains/`

Store product and service views and their provider bindings here. A product-domain view composes published terms from one or more canonical domain models. It may also reference an approved sub-domain model.

A product-domain view is a consumer view. It is not a new business subject area, canonical ontology, or sub-domain ontology. It does not own or redefine the meaning of the terms that it uses.

Use the manifest to identify the product or service owner and the canonical or sub-domain modules that the view uses. Store the view in `views/{view}/`: the manifest, an optional `view.ttl` with `nav:includesTerm` and `nav:includesScope` triples only, and tests (Ontology Design Specification Section 16.7). A view must reference published terms only. A view contains no OWL axiom.

Store product-specific intent profiles next to the view they support in `views/intent-profiles/{profile}/`. Each profile uses the shared `nav:` vocabulary and identifies one intent, relevant capabilities or product views, required published ontology terms, optional data concepts, and approved sub-domain scopes. The profile is navigation metadata. It is not a fact about a customer and it does not select tools directly. The runtime resolves tools through the provider bindings and TLV descriptors.

Store a product-owned product catalog or journey concept scheme in `taxonomies/schemes/{scheme}/{version}/`. Use a separate process model when a journey needs sequence, branching, or transitions. Do not encode process order with `skos:broader` or `skos:narrower`.

Store a process model with its accountable process owner. Use `shared/process-models/` for an enterprise process, a domain folder for a domain-owned process, or a product-domain folder for a product-specific journey. Link process tasks to intent concepts with `nav:implementsIntent`. Keep process sequence in the process model. Do not copy the sequence into the taxonomy.

Store each output variant of a tool in `provider-bindings/{binding}/response-shapes/{variant}/`. Use one folder for each variant, including the default variant. The folder has a manifest, a SHACL shape file, and tests. The manifest names the tool, the context concepts (`tlv:forContext`), and the owner. The data provider owns the folder. A variant only narrows the tool contract. It does not give access (entitlement stays outside the ontology). The shapes load into the `binding` graph kind.

Store the request-context schemes (`ctx-segment`, `ctx-channel`, `ctx-jurisdiction`) in `shared/taxonomies/schemes/` as separate SKOS concept schemes with the REFERENCE role. Each scheme has its own owner. Do not put them in the intent and journey schemes. The Ontology Design Specification (Sections 11.8, 11.9, and 14.9) defines them.

Store each provider binding as a module in `provider-bindings/{binding}/`. The module has a manifest, a Turtle file for tool descriptors, mapping files, provider profiles, system-of-record claims, and tests. Each binding must identify one or more approved sub-domain ontology scopes for its inputs and outputs. Bind to published terms in those sub-domains and their imports. Do not bind a tool directly to an unscoped canonical model.

The binding IRI is `{base}bind/{provider}/{binding}/` (Ontology Design Specification Table 5-1). The folder does not set the IRI. A binding can move to another product-domain folder without a change of IRI.

Store the recorded sample payloads of each tool in `samples/` and the recorded tool definitions (the MCP `tools/list` entry or the OpenAPI operation) in `definitions/`. Samples have synthetic values only. Check V-40 uses the samples. Check V-26 and the runtime digest check use the definitions.

Keep provider field-to-ontology mappings in the provider binding. Do not use data-taxonomy mappings as a substitute for payload mappings. A data concept may point to a dataset or data service in the approved catalog, but catalog metadata does not grant runtime access.

DCAT may describe datasets and data services. It does not define every logical or physical element in a data model. Use the approved data model catalog adapter or catalog vocabulary for that detail. A data model catalog link is discovery metadata. It is not a tool descriptor or access grant.

The registry must link each product binding and tool descriptor to one or more sub-domain scopes. A binding does not create or own ontology terms. If a product needs a new term or specialization, the responsible domain owner must approve it under the ontology governance process.

The product or service owner manages the product view and its integration context. The data provider remains accountable for its tool descriptors, mappings, profiles, and system-of-record claims. Repository location does not change ownership or approval rights.

This distinction follows the ontology design: business domains define and own canonical meaning; product families can be sub-domain specializations; product catalogs are non-owning taxonomy lenses. A product or service can use multiple canonical models without becoming their owner.

## Resource ownership

| Resource | Accountable owner |
|---|---|
| Shared ontologies and vocabularies | Standards governance team |
| Taxonomy scheme | Owner of that taxonomy |
| Partition overlay | Enterprise Ontology Council |
| Intent navigation vocabulary and shared shapes | Standards governance team |
| Intent navigation profile | Product or service owner, with taxonomy and domain-owner review |
| Process model | Accountable business process owner |
| Domain data-concept scheme and mapping | Domain taxonomy owner and canonical domain owner |
| Mapping to data model elements | Domain data owner and data catalog owner |
| Canonical domain ontology | Domain owner |
| Sub-domain ontology | Sub-domain steward |
| Product-domain view | Named product or service owner, recorded in the registry |
| Business rule instance | Business rule owner |
| Reasoning hint | Domain steward |
| Provider binding and mapping | Data provider; product or service owner manages the product integration context |
| Governance tools and pipelines | Platform team |
| Governance configuration and Ontology Decision Records (`governance/`) | Enterprise Ontology Council, with the standards governance team |
| Decision register (`docs/decisions.md`) | Standards governance team |

Use repository access controls to match these owners. A change must have approval from the owner of every affected resource. Apply additional approvals required by the Governance Tooling Design Specification.

## Source and generated files

Authored RDF, BPMN process models, manifests, mapping source, and tests are source files. Keep them reviewable and versioned with their owners' changes.

Generated artifacts are outputs of approved tools. Keep them separate from authored source. The build plan must define which generated artifacts are retained and where release artifacts are published.

Do not edit generated artifacts by hand. Change the source resource or generator, then regenerate the output.

Every file of an enterprise repository is template-owned, pack-owned, or enterprise-owned (Governance Tooling Design Specification Table 25-6). Only `onto-gov upgrade` changes template-owned and pack-owned files. A change that the enterprise needs in such a file goes to an extension point, or becomes an override with an ODR.

## Module and dependency rules

1. Give each module one owner, one namespace, and one semantic version.
2. Keep term IRIs version-independent.
3. Record module metadata in a manifest next to the RDF file.
4. Keep imports acyclic.
5. Point imports from sub-domain to canonical, canonical to shared standards, and shared standards to approved external extracts.
6. Put alignment axioms in alignment modules.
7. Keep Entity Schema modules separate from Rule Schema modules.
8. Keep taxonomy schemes as classifications. Do not model them as class hierarchies.
9. Import the Tool Vocabulary only from provider binding modules.
10. Keep rule catalogs separate from TBox modules.
11. Do not import a draft or provisional resource into a production release.
12. Product-domain views may reference published terms from canonical and approved sub-domain modules. They do not extend those modules.
13. A product-domain provider binding must reference one or more approved sub-domain scopes. It must not change the ontology dependency or ownership rules.
14. Intent profiles may reference only released SKOS concepts, published ontology terms, published product-domain views, and approved sub-domain scopes.
15. A taxonomy-to-ontology mapping does not assert identity, equivalence, or subclassing unless the ontology owner approves the axiom separately.
16. Keep journey sequence in a process model. Do not infer sequence from SKOS hierarchy.
17. A taxonomy classification does not assert a customer fact or prove that a provider has a dataset or field.
18. Only test fixtures use the namespace `{base}test/` and module prefixes that start with `t-`. A production module does not import a module with `test_only: true` (check V-39).
19. The IRI of a module does not depend on its folder. Provider bindings use the binding IRI space.

The module manifest fields and RDF requirements are defined in the Ontology Design Specification. Governance checks and release rules are defined in the Governance Tooling Design Specification.

## Alignment with the ontology design

The Ontology Design Specification (Sections 14, 16.6, and 22) defines intent and data-concept schemes, intent navigation profiles, mapping rules, and the repository locations for those resources. It places product- or service-specific provider binding files under product-domain folders. Each binding still uses approved sub-domain terms and scope. Data providers keep ownership and approval rights.

This is a file-organization change only. It does not create a new ontology layer. Canonical ontologies remain provider-neutral. Product-domain views do not own or redefine ontology terms.

The owner decided D-14 (product-domain views and binding storage). The [decision register](./decisions.md) records it. Proposed decision D-25 (binding IRI space) completes D-14. Build product-domain provider bindings when D-25 is accepted.

## Open decisions

The specifications contain decisions, parameters, and placeholders that need named owners. This repository layout does not decide them. The [decision register](./decisions.md) lists each one with its status, owner, and the phase that needs it.

These records affect the repository:

- Q29: the domain pack that `onto-gov init` applies;
- PH-01: the enterprise base IRI and namespace prefixes;
- Q21: the approved source-control, identity, and CI services;
- Q22: the build and release locations;
- Q23: the access-control groups for the folder-level code owners (the repository model is decided by Q10);
- PH-17: the first intent, journey, capability, and data-concept schemes and their owners;
- PH-18: the approved data catalog, enterprise data model metadata source, and DCAT exchange profile;
- PH-05 and PH-06: the first domains and canonical ontologies.

Record each decision by the governance process. A tool must stop when it needs an undecided value.

## Source specifications

- [Governance Tooling Design Specification](./governance-tooling-design-spec.md), Sections 17 to 22.
- [Ontology Design Specification](./ontology-design-spec.md), Sections 4 to 6, 14 to 16, and 22 to 24.
- [Test Design Specification](./test-design-spec.md), for the test folders of each module.
