# Tasks for Knowledge Graph Setup (kg-setup)

## Overview
This document lists the implementation tasks for the knowledge graph infrastructure for risKg.

## Tasks

### Phase 1: Foundation (Week 1-4)

#### 1.1 Schema Creation
- [x] Create `semantic_triples` table with constraints and indexes
- [x] Create `concept_schemes` table
- [x] Create `concepts` table with SKOS hierarchy support
- [x] Create `entity_concepts` table for entity-concept links
- [x] Create `registered_ontologies` table for external ontologies
- [x] Create `uri_mappings` table for URI mappings
- [x] Create `oparl_semantic_mapping` table for OParl mappings
- [x] Create materialized views (`mv_paper_enriched`, `mv_person_roles`)
- [ ] Test schema with test data
- [ ] Optimize indexes
- [ ] Document schema in schema.md

#### 1.2 Ontology Registration
- [ ] Register DCAT-AP
- [ ] Register Dublin Core Terms
- [ ] Register FOAF
- [ ] Register W3C ORG
- [ ] Register GND
- [ ] Register EU Vocabularies
- [ ] Register OWL Time
- [ ] Register SKOS
- [ ] Test ontology registration
- [ ] Document ontologies in ontologies.md

#### 1.3 Base Vocabularies
- [ ] Create `https://ris-ki.de/ris/doc-types` concept scheme
- [ ] Create `https://ris-ki.de/ris/content-categories` concept scheme
- [ ] Create `https://ris-ki.de/ris/file-roles` concept scheme
- [ ] Create `https://ris-ki.de/ris/procedure-types` concept scheme
- [ ] Create `https://ris-ki.de/ris/decision-status` concept scheme
- [ ] Import at least 20 concepts per scheme
- [ ] Test vocabularies with test data
- [ ] Document vocabularies in vocabularies.md

#### 1.4 LLM Query Plan Schema
- [ ] Define LLM query plan schema
- [ ] Define supported query patterns
- [ ] Define security limits
- [ ] Define query plan examples
- [ ] Test LLM query plan schema
- [ ] Document LLM query plan schema in llm-quer.md

### Phase 2: Data Migration (Week 5-8)

#### 2.1 Entity Concept Linking
- [ ] Link existing Papers with Content Categories
- [ ] Link existing Papers with Document Types
- [ ] Link existing Meeting with Content Categories
- [ ] Link existing Meeting with Document Types
- [ ] Ensure 80% of Papers have ≥ 1 topic
- [ ] Test entity concept linking
- [ ] Document entity concept linking in entity-concepts.md

#### 2.2 Triple Creation
- [ ] Migrate Paper–Meeting relationships
- [ ] Migrate Paper–File relationships
- [ ] Migrate Paper–AgendaItem relationships
- [ ] Migrate Person–Membership relationships
- [ ] Migrate Organization–Membership relationships
- [ ] Ensure all File–AgendaItem relationships migrated
- [ ] Test triple creation
- [ ] Document triple creation in triples.md

#### 2.3 GND Integration
- [ ] Add `gnd_id` column to `person` table
- [ ] Add `gnd_id` column to `body` table
- [ ] Register GND ontology
- [ ] Create mappings for GND relations
- [ ] Enrich 50% of people with GND URIs
- [ ] Test GND integration
- [ ] Document GND integration in gnd-integration.md

#### 2.4 Quality Checks
- [ ] Implement plausibility checks
- [ ] Check for inconsistencies
- [ ] Report inconsistencies
- [ ] Fix inconsistencies
- [ ] Ensure ≤ 5% inconsistent triples
- [ ] Document quality checks in quality-checks.md

### Phase 3: Query Layer (Week 9-12)

#### 3.1 Query Plan Parser
- [ ] Implement JSON plan parser
- [ ] Support all 5 patterns
- [ ] Test query plan parser
- [ ] Document query plan parser in query-plan-parser.md

#### 3.2 Security Limits
- [ ] Implement depth limit
- [ ] Implement result limit
- [ ] Implement timeout
- [ ] Test security limits
- [ ] Document security limits in security.md

#### 3.3 CTE Generators
- [ ] Implement recursive traversal
- [ ] Support 3 traversal patterns
- [ ] Test CTE generators
- [ ] Document CTE generators in cte-generators.md

#### 3.4 LLM Prompt Engineering
- [ ] Define LLM prompt engineering
- [ ] Define query plan schema
- [ ] Test LLM prompts
- [ ] Document LLM prompts in llm-prompts.md

### Phase 4: Extension (Week 13+)

#### 4.1 DCAT-AP Export
- [ ] Implement DCAT-AP export
- [ ] Validate DCAT-AP export
- [ ] Test DCAT-AP export
- [ ] Document DCAT-AP export in dcat-ap-export.md

#### 4.2 Full-Text Search
- [ ] Implement full-text search
- [ ] Test full-text search
- [ ] Document full-text search in full-text-search.md

#### 4.3 Inference Rules
- [ ] Implement inference rules
- [ ] Test inference rules
- [ ] Document inference rules in inference-rules.md

#### 4.4 Monitoring
- [ ] Implement monitoring
- [ ] Test monitoring
- [ ] Document monitoring in monitoring.md

## Notes
- This document is a work in progress.
- This document is a work in progress.

## See Also
- [Design](design.md)
- [Proposal](proposal.md)