from src.kg.vocabulary import VocabularyManager
from src.kg.query import QueryPlanParser
from src.kg.triplestore import TripleStore
from src.kg.migration import MigrationManager

# Connect to the database
db_connection = ...  # Your database connection

# Initialize the module components
vocabulary_manager = VocabularyManager(db_connection)
query_parser = QueryPlanParser()
triple_store = TripleStore(db_connection)
migration_manager = MigrationManager(db_connection)

# Create a concept scheme
scheme_id = vocabulary_manager.create_scheme(
    uri="https://ris-ki.de/ris/doc-types",
    title="RIS Dokumententypen",
    description="Fachliche Typen von Ratsdokumenten",
    language="de"
)

# Create a concept
concept_id = vocabulary_manager.create_concept(
    scheme_uri="https://ris-ki.de/ris/doc-types",
    uri="https://ris-ki.de/ris/doc-types#Vorlage",
    pref_label="Vorlage",
    definition="Vorlage im parlamentarischen Verfahren"
)

# Add a semantic triple
triple_id = triple_store.add_triple(
    subject_entity_type="paper",
    subject_entity_id=123,
    predicate_uri="dct:type",
    object_entity_type="concept",
    object_entity_id=456,
    confidence_score=0.95,
    provenance_source="LLM"
)

# Execute a query plan
query_plan = {
    "query_id": "uuid-v4",
    "intent": "graph_traversal",
    "constraints": {
        "max_depth": 3,
        "max_results": 100,
        "timeout_seconds": 5
    },
    "start_nodes": [
        {
            "entity_type": "paper",
            "filters": [
                {"property": "title", "operator": "contains", "value": "Fahrrad"},
                {"property": "concept_uri", "operator": "equals", "value": "https://ris-ki.de/ris/content-categories#Mobilität"}
            ]
        }
    ],
    "traversal_steps": [
        {
            "step": 1,
            "predicate_uri": "http://www.w3.org/ns/dcat#theme",
            "direction": "outbound",
            "target_entity_type": "concept"
        }
    ],
    "return_fields": [
        {"source": "paper", "field": "title"},
        {"source": "concept", "field": "pref_label"}
    ],
    "aggregations": [
        {"function": "count", "group_by": "concept_uri"}
    ]
}

result = query_parser.execute(query_plan)

# Migrate papers with concepts
papers_count = migration_manager.migrate_papers_with_concepts(
    concepts={
        'https://ris-ki.de/ris/content-categories#Mobilität': ['dct:subject']
    }
)

# Get all triples matching the specified criteria
triples = triple_store.get_triples(
    subject_entity_type="paper",
    subject_entity_id=123,
    predicate_uri="dct:type",
    object_entity_type="concept",
    object_entity_id=456,
    limit=100,
    offset=0
)

# Close the database connection
db_connection.close()

