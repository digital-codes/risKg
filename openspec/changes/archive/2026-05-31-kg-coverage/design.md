## Context

After setting up the knowledge graph infrastructure via the archived `2026-05-31-kg-setup` change, we need a tool to test coverage. This tool will check how many entities (files, meetings, agenda items, etc.) are reachable from some edge of the knowledge graph.

The knowledge graph infrastructure includes:
- Semantic triples table (`semantic_triples`)
- Concept schemes and concepts tables (`concept_schemes`, `concepts`)
- Entity concepts table (`entity_concepts`)
- Registered ontologies table (`registered_ontologies`)
- OParl semantic mapping table (`oparl_semantic_mapping`)

The coverage tool is essential for verifying that:
- The semantic layer is properly populated with data from the existing OParl tables
- All important entity types are covered and can be reached via graph traversal
- The LLM-gestützte query generation layer can access the data it needs

Without coverage testing, we risk:
- Missing data in the knowledge graph that should be reachable
- Incomplete entity linking that would affect LLM query generation
- Undetected issues with the 3-layer architecture

## Goals / Non-Goals

**Goals:**
- Create a read-only tool to test knowledge graph coverage
- Check how many entities (files, meetings, agenda items, etc.) are reachable from some edge of the knowledge graph
- Identify gaps in data coverage across the knowledge graph
- Support verification of semantic layer population from OParl tables

**Non-Goals:**
- This is a read-only coverage testing tool, not a data migration tool
- This tool does not modify any data in the knowledge graph
- This tool does not implement LLM query generation (only tests coverage)
- This tool does not implement fulltext search or inference rules

## Decisions

### Key Design Decisions

1. **Read-only coverage testing**: The coverage tool will be read-only, meaning it will not modify any data in the knowledge graph. This is a testing tool, not a data migration tool.

2. **Graph traversal-based coverage**: The tool will use graph traversal algorithms to check coverage, meaning it will traverse the knowledge graph to find all reachable entities.

3. **Entity type coverage reporting**: The tool will report coverage by entity type, meaning it will report how many files, meetings, agenda items, etc. are reachable.

4. **Edge-based reachability**: The tool will check reachability from some edge of the knowledge graph, meaning it will start from some edge of the knowledge graph and traverse to find all reachable entities.

5. **Minimal external dependencies**: The tool will have minimal external dependencies, meaning it will use only the existing kg module dependencies (PostgreSQL connection, Python standard library).

### Alternatives Considered

1. **Alternative: Data sampling-based coverage** (not chosen)
   - This would involve sampling data from the knowledge graph and calculating coverage from the sample
   - Reason for not choosing: Sampling would not provide accurate coverage metrics for the entire knowledge graph

2. **Alternative: Schema-based coverage** (not chosen)
   - This would involve checking coverage based on schema definitions
   - Reason for not choosing: Schema definitions may not reflect actual data coverage accurately

3. **Alternative: Full knowledge graph dump-based coverage** (not chosen)
   - This would involve dumping the entire knowledge graph and calculating coverage from the dump
   - Reason for not choosing: This would be more resource-intensive and time-consuming than graph traversal-based coverage

## Risks / Trade-offs

1. **Risk: Performance impact** → **Mitigation**: The tool will be read-only, meaning it will not modify any data in the knowledge graph. This minimizes performance impact.

2. **Risk: Incomplete coverage** → **Mitigation**: The tool will use comprehensive graph traversal to find all reachable entities, ensuring complete coverage analysis.

3. **Risk: Resource usage** → **Mitigation**: The tool will be designed for efficiency, using streaming and pagination to handle large datasets.

## Migration Plan

**Deployment Steps:**
1. No deployment required (read-only tool)
2. No rollback required (no data changes)
3. No database migrations required (no schema changes)

**Rollback Strategy:**
- Not applicable (read-only tool)

**Testing Strategy:**
1. Test with existing data in the PostgreSQL database
2. Test with known coverage patterns
3. Test with edge cases
4. Test with large datasets

## Open Questions

1. **What entities should be covered?**
   - Should the tool cover all entities in the knowledge graph?
   - Should the tool focus on specific entity types (files, meetings, agenda items)?

2. **What metrics should be reported?**
   - Should the tool report total entities, unique entities, reachable entities?
   - Should the tool report coverage by entity type, coverage by relationship type?

3. **What edges should be used as starting points?**
   - Should the tool start from a specific edge of the knowledge graph?
   - Should the tool start from multiple edges of the knowledge graph?