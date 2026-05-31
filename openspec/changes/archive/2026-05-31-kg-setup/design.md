# Knowledge Graph Setup (kg-setup) - Design

## Overview
This change establishes the knowledge graph infrastructure for risKg by adding semantic layers on top of the existing OParl PostgreSQL database, enabling LLM-gestützte query generation without replacing the original data model.

## 1. Architecture (3-layer model)

```
┌─────────────────────────────────────────────────────────────┐
│                    Anfragelage (LLM)                        │
│         Natürlichsprachliche Eingabe → Query Plan           │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────┐
│                  Übersetzungsschicht              │
│         Query Plan → Parameterisierte SQL-CTE      │
└─────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────┐
│              Wissensgraph-Schicht                │
│    Triples + Ontologie + Vokabulare + Tabellen   │
└─────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────┐
│                Basis-Datenschicht                 │
│      Body, Paper, File, Meeting, AgendaItem       │
└─────────────────────────────────────────────────────┘
```

### Design Principles
- **Reused before developed**: Prioritize EU and DE standards (DCAT-AP, GND, FOAF)
- **Structure and content separation**: Document type ≠ Content category ≠ File role
- **Extensibility**: SKOS concept schemes for controlled vocabularies
- **Read focus**: No write permissions for end users, performance-optimized
- **LLM security**: Query Plan instead of direct SQL generation

## 2. Database Schema

### 2.1 Core Triples Table (for flexible semantics)
These tables complement your existing tables, not replace them.

```sql
-- Semantic triples for additional relationships
CREATE TABLE semantic_triples (
    id BIGSERIAL PRIMARY KEY,
    subject_entity_type VARCHAR(100) NOT NULL,  -- 'paper', 'meeting', 'body'
    subject_entity_id BIGINT NOT NULL,          -- FK zu bestehender Tabelle
    predicate_uri VARCHAR(500) NOT NULL,        -- URI des Prädikats
    object_value TEXT,                          -- Literal-Wert (falls vorhanden)
    object_entity_type VARCHAR(100),            -- 'paper', 'person', 'topic'
    object_entity_id BIGINT,                    -- Referenz zu anderer Entität
    confidence_score FLOAT DEFAULT 1.0,         -- Für LLM-generierte Fakten
    provenance_source VARCHAR(200),             -- Woher stammt diese Information?
    created_at TIMESTAMP DEFAULT NOW(),

    CONSTRAINT chk_object_either_value_or_ref CHECK (
        (object_value IS NOT NULL AND object_entity_id IS NULL) OR
        (object_value IS NULL AND object_entity_id IS NOT NULL)
    )
);

-- Critical indexes for graph traversal
CREATE INDEX idx_triples_subject ON semantic_triples(subject_entity_type, subject_entity_id);
CREATE INDEX idx_triples_predicate ON semantic_triples(predicate_uri);
CREATE INDEX idx_triples_object_ref ON semantic_triples(object_entity_type, object_entity_id);
CREATE INDEX idx_triples_composite ON semantic_triples(subject_entity_type, subject_entity_id, predicate_uri);
```

### 2.2 Vocabularies (SKOS-based)
```sql
-- Concept schemes (corresponds to SKOS ConceptScheme)
CREATE TABLE concept_schemes (
    uri VARCHAR(500) PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    language CHAR(2) DEFAULT 'de',
    version VARCHAR(20),
    created_at TIMESTAMP DEFAULT NOW()
);

-- Concepts (corresponds to SKOS Concept)
CREATE TABLE concepts (
    id BIGSERIAL PRIMARY KEY,
    scheme_uri VARCHAR(500) REFERENCES concept_schemes(uri),
    uri VARCHAR(500) UNIQUE,
    pref_label VARCHAR(255) NOT NULL,
    alt_labels JSONB, -- Array von Alternativbegriffen
    definition TEXT,
    broader_concept_id BIGINT REFERENCES concepts(id),
    narrower_concepts JSONB, -- Array von child-URIs
    related_concepts JSONB,  -- Assoziative Beziehungen
    in_scheme BOOLEAN DEFAULT TRUE,
    deprecated BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Links entities to concepts
CREATE TABLE entity_concepts (
    entity_type VARCHAR(100) NOT NULL,
    entity_id BIGINT NOT NULL,
    concept_uri VARCHAR(500) NOT NULL,
    relation_type VARCHAR(50) DEFAULT 'skos:subject', -- 'skos:subject', 'dct:type', etc.
    confidence_score FLOAT DEFAULT 1.0,
    PRIMARY KEY (entity_type, entity_id, concept_uri, relation_type)
);

CREATE INDEX idx_entity_concepts ON entity_concepts(entity_type, entity_id);
CREATE INDEX idx_concept_entities ON entity_concepts(concept_uri);
```

### 2.3 Ontology Reference Tables
```sql
-- Registered ontologies and vocabularies
CREATE TABLE registered_ontologies (
    uri VARCHAR(500) PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    namespace VARCHAR(200) NOT NULL,
    version VARCHAR(20),
    provider VARCHAR(200), -- z.B. "EU Publications Office", "DNB"
    status VARCHAR(20) DEFAULT 'active', -- 'active', 'deprecated', 'draft'
    documentation_url TEXT,
    last_verified DATE,
    notes TEXT
);

-- Mapping between local and external URIs
CREATE TABLE uri_mappings (
    local_uri VARCHAR(500) PRIMARY KEY,
    external_uri VARCHAR(500) NOT NULL,
    mapping_type VARCHAR(50) DEFAULT 'owl:equivalentClass', -- 'owl:equivalentClass', 'skos:closeMatch', etc.
    confidence FLOAT DEFAULT 1.0,
    verified_by VARCHAR(100),
    verified_at TIMESTAMP
);
```

### 2.4 Mappings for Existing OParl Tables
```sql
-- Mapping between OParl objects and semantic URIs
CREATE TABLE oparl_semantic_mapping (
    oparl_object_type VARCHAR(100) NOT NULL, -- 'Body', 'Paper', 'Meeting', etc.
    oparl_property VARCHAR(200) NOT NULL,    -- z.B. 'type', 'category'
    target_predicate_uri VARCHAR(500) NOT NULL, -- z.B. 'dct:type', 'dct:subject'
    target_value_type VARCHAR(50) NOT NULL,  -- 'concept', 'literal', 'external_uri'
    transformation_rule TEXT,                 -- Optional: JSON-Rule für Transformation
    priority INT DEFAULT 1,
    PRIMARY KEY (oparl_object_type, oparl_property)
);

-- Example entries:
-- Body → org:Organization
-- Paper → dct:type (with ris:DocumentType concept)
-- Paper → dct:subject (with ris:ContentCategory concept)
-- Meeting → time:Instant (with OWL Time)
```

### 2.5 Materialized Views for Frequent Queries
```sql
-- Documents with all semantic tags
CREATE MATERIALIZED VIEW mv_paper_enriched AS
SELECT
    p.id as paper_id,
    p.title,
    p.created_at,
    ec.concept_uri as topic_uri,
    c.pref_label as topic_label,
    ec.relation_type,
    st.predicate_uri as additional_predicate,
    st.object_value as predicate_value
FROM paper p
LEFT JOIN entity_concepts ec ON ec.entity_type = 'paper' AND ec.entity_id = p.id
LEFT JOIN concepts c ON c.uri = ec.concept_uri
LEFT JOIN semantic_triples st ON st.subject_entity_type = 'paper' AND st.subject_entity_id = p.id;

-- Persons with roles and affiliations
CREATE MATERIALIZED VIEW mv_person_roles AS
SELECT
    per.id as person_id,
    per.name,
    ec.concept_uri as role_uri,
    c.pref_label as role_label,
    ec2.concept_uri as organization_uri,
    c2.pref_label as organization_label
FROM person per
LEFT JOIN entity_concepts ec ON ec.entity_type = 'person' AND ec.entity_id = per.id AND ec.relation_type = 'ris:role'
LEFT JOIN concepts c ON c.uri = ec.concept_uri
LEFT JOIN entity_concepts ec2 ON ec2.entity_type = 'person' AND ec2.entity_id = per.id AND ec2.relation_type = 'org:memberOf'
LEFT JOIN concepts c2 ON c2.uri = ec2.concept_uri;

-- Regular refresh
REFRESH MATERIALIZED VIEW CONCURRENTLY mv_paper_enriched;
REFRESH MATERIALIZED VIEW CONCURRENTLY mv_person_roles;
```

## 3. Vocabularies Strategy

### 3.1 External Reference Ontologies (Prioritized)
| Ontology | URI-Namespace | Use Case | Status |
|----------|--------------|----------|---------|
| DCAT-AP | http://www.w3.org/ns/dcat# | Catalog metadata | ⭐ Priority 1 |
| Dublin Core Terms | http://purl.org/dc/terms/ | General metadata | ⭐ Priority 1 |
| FOAF | http://xmlns.com/foaf/0.1/ | People | ⭐ Priority 1 |
| W3C ORG | http://www.w3.org/ns/org# | Organizations | ⭐ Priority 1 |
| GND (DNB) | https://d-nb.info/standards/elementset/gnd# | Normalized entities | ⭐ Priority 2 |
| EU Vocabularies | http://publications.europa.eu/resource/authority/ | Controlled lists | ⭐ Priority 2 |
| Schema.org | http://schema.org/ | General terms | ⭐ Priority 2 |
| OWL Time | http://www.w3.org/2006/time# | Time expressions | ⭐ Priority 3 |
| SKOS | http://www.w3.org/2004/02/skos/core# | Vocab structure | ⭐ Priority 1 |

### 3.2 Local Domain Ontology (Extensible)
**Namespace:** https://ris-ki.de/ris/ontology#

Classes:
├── ris:DocumentType (Document type)
│   ├── ris:Vorlage
│   ├── ris:Antrag
│   ├── ris:Änderungsantrag
│   ├── ris:Niederschrift
│   ├── ris:Beschluss
│   └── ris:Anfrage
│
├── ris:ContentCategory (Content category)
│   ├── ris:Haushalt
│   ├── ris:Finanzen
│   ├── ris:Mobilität
│   ├── ris:Bildung
│   ├── ris:Klima
│   ├── ris:Soziales
│   ├── ris:Bauen
│   └── ris:Digitalisierung
│
└── ris:FileRole (File role)
    ├── ris:Hauptdokument
    ├── ris:Anlage
    ├── ris:Sammeldokument
    ├── ris:Beschlussauszug
    └── ris:ÖffentlicheFassung

### 3.3 Initial SKOS Setup (Concept Schemes)
```sql
-- Initialize concept schemes
INSERT INTO concept_schemes (uri, title, description, language) VALUES
('https://ris-ki.de/ris/doc-types', 'RIS Document Types', 'Fachliche Typen von Ratsdokumenten', 'de'),
('https://ris-ki.de/ris/content-categories', 'RIS Content Categories', 'Thematische Einordnung von Ratsinhalten', 'de'),
('https://ris-ki.de/ris/file-roles', 'RIS File Roles', 'Rollen von Dateien innerhalb von Dokumenten', 'de'),
('https://ris-ki.de/ris/procedure-types', 'RIS Procedure Types', 'Art des parlamentarischen Verfahrens', 'de'),
('https://ris-ki.de/ris/decision-status', 'RIS Decision Status', 'Status von Entscheidungen/Vorlagen', 'de');
```

## 4. Integration with Existing Tables

### 4.1 Mapping for OParl Properties to Semantic Properties
```sql
-- Mappings between OParl properties and semantic properties
INSERT INTO oparl_semantic_mapping (oparl_object_type, oparl_property, target_predicate_uri, target_value_type) VALUES
('Paper', 'type', 'dct:type', 'concept'),
('Paper', 'category', 'dct:subject', 'concept'),
('Meeting', 'type', 'dct:type', 'concept'),
('Meeting', 'category', 'dct:subject', 'concept'),
('Person', 'role', 'org:role', 'concept'),
('Person', 'memberOf', 'org:memberOf', 'concept'),
('Organization', 'type', 'org:Organization', 'concept'),
('Organization', 'memberOf', 'org:memberOf', 'concept');

-- Examples:
-- Paper → dct:type (with ris:DocumentType concept)
-- Paper → dct:subject (with ris:ContentCategory concept)
-- Meeting → time:Instant (with OWL Time)
-- Person → org:role (with ris:FileRole concept)
-- Organization → org:Organization (with ris:Organization concept)
```

## 5. Data Migration Strategy

### Phase 1: Foundation (Week 1-4)
| Task | Description | Success Criteria |
|------|-------------|------------------|
| Schema creation | Create triples, concepts, concept schemes tables | All tables created, indexes optimized |
| Ontology registration | Register external ontologies in `registered_ontologies` | At least 5 external ontologies registered |
| Base vocabularies | Create SKOS concept schemes for DocTypes, Categories, Roles | At least 20 concepts per scheme |
| Mapping table | Map OParl object types to semantic properties | All OParl object types mapped |
| LLM query plan schema | Define LLM query plan schema | LLM generates valid query plans |

### Phase 2: Data Migration (Week 5-8)
| Task | Description | Success Criteria |
|------|-------------|------------------|
| Entity concept linking | Link existing data with concepts | 80% of papers have ≥ 1 topic |
| Triple creation | Migrate dependencies to `semantic_triples` | All File-AgendaItem relationships migrated |
| GND integration | Enrich people/organizations with GND IDs | 50% of people have GND URI |
| Quality check | Plausibility checks for consistency | ≤ 5% inconsistent triples |

### Phase 3: Query Layer (Week 9-12)
| Task | Description | Success Criteria |
|------|-------------|------------------|
| Query plan parser | Translate JSON plans to SQL | All 5 patterns supported |
| Security limits | Implement depth, limit, timeout | No query >5s, depth ≤3 |
| CTE generators | Prepare recursive traversal | 3 traversal patterns tested |
| LLM prompt engineering | Define LLM query plan schema | LLM generates valid query plans |

### Phase 4: Extension (Week 13+)
| Task | Description | Success Criteria |
|------|-------------|------------------|
| DCAT-AP export | RDF/Turtle for open data | Validated DCAT-AP.de output |
| Full-text search | pgvector for semantic search | Top 10 results <2s |
| Inference rules | Resolve subclass relationships | owl:subClassOf correctly handled |
| Monitoring | Query performance, usage dashboard | Metrics dashboard |