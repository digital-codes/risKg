## Why

After setting up the knowledge graph infrastructure via the archived `2026-05-31-kg-setup` change, we need a tool to test coverage - i.e., to check how many entities (files, meetings, agenda items, etc.) are reachable from some edge of the knowledge graph.

This tool is essential for verifying that:
- The semantic layer is properly populated with data from the existing OParl tables
- All important entity types are covered and can be reached via graph traversal
- The LLM-gestützte query generation layer can access the data it needs

Without coverage testing, we risk:
- Missing data in the knowledge graph that should be reachable
- Incomplete entity linking that would affect LLM query generation
- Undetected issues with the 3-layer architecture

## What Changes

New capabilities to be added to the risKg Knowledge Graph module (`src/kg/`):

### New Capabilities
- `coverage`: New capability for testing knowledge graph coverage - tool to check how many entities are reachable from some edge of the knowledge graph

### Modified Capabilities
None (this is a new capability, not modifying existing ones)

## Impact

- **Affected code**: `src/kg/` module - new `coverage.py` module
- **Dependencies**: PostgreSQL database connection (existing dependencies maintained)
- **Breaking changes**: None (read-only tool)
- **Performance**: Minimal - read-only coverage analysis