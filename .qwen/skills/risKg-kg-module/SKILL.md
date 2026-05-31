---
name: risKg-kg-module
description: Use the Knowledge Graph (KG) module for risKg with SKOS-based vocabularies and LLM-gestützte query generation
license: MIT
compatibility: Requires risKg project structure and PostgreSQL database
metadata:
  author: auto-skill
  generatedAt: '2026-05-31T13:24:14.884Z
---

Use the Knowledge Graph (KG) module for risKg. This module provides:
- SKOS-based vocabularies for document types, content categories, file roles
- Semantic triples for flexible semantic annotations
- LLM-gestützte query generation via JSON Query Plans (read-only, secure)
- Data migration from existing OParl PostgreSQL tables
- 3-layer architecture (LLM → Query Plan → PostgreSQL)

**Input**: Command to run or question about using the KG module.

**Example commands:**
- `kg use vocabulary` - Show vocabulary examples
- `kg use query` - Show query plan examples
- `kg use triples` - Show triple store examples
- `kg use migration` - Show migration examples
- `kg use tutorial` - Show tutorial
- `kg example` - Run the example script
- `kg help` - Show help

**Steps**

1. **Determine the user's intent**

   - If the user wants to use a specific component (vocabulary, query, triples, migration, tutorial)
   - If the user wants to see examples or run the tutorial
   - If the user has a specific question about the KG module

2. **Select the appropriate component**

   - `vocabulary` - Vocabulary management with SKOS concept schemes and concepts
   - `query` - Query plan parsing and execution with security limits
   - `triples` - Triple store management with retrieval
   - `migration` - Data migration from OParl tables to semantic layer
   - `tutorial` - Complete usage tutorial with examples

3. **Show the component's example or tutorial**

   - Show the relevant section from `docs/tutorial.md`
   - Show the relevant function from the module
   - Show the example script `src/kg/example.py`

4. **Execute the example**

   - If the user wants to run the example
   - Use the example script or the relevant function
   - Show the results

5. **Handle errors**

   - If there are errors, show the error message
   - Suggest solutions
   - Pause and ask for clarification

**Output During Usage**

```
## Using risKg KG Module

**Component:** <component-name>
**Status:** ✓ Ready

### Examples

<examples for the component>

### Usage

<usage instructions>

### Results

<results>

All examples complete. You can use the KG module for your use case.
```

**Output On Completion**

```
## Usage Complete

**Component:** <component-name>
**Status:** ✓ Complete

### Completed This Session
- [x] Vocabulary management
- [x] Query plan parsing
- [x] Triple store operations
- [x] Data migration

All components complete. You can use the KG module for your use case.
```

**Output On Error**

```
## Usage Failed

**Component:** <component-name>
**Status:** ✗ Error

### Error
<error message>

**Options:**
1. Check the error message
2. Review the usage instructions
3. Other approach

What would you like to do?
```

**Guardrails**
- Use `docs/tutorial.md` for usage instructions
- Use `src/kg/example.py` for examples
- Show relevant component examples
- Pause on errors - don't guess or proceed
- Keep examples minimal and focused
- Update examples immediately after each example
- Archive usage examples as they become obsolete
- Use exact component names and paths

**Fluid Workflow Integration**

This skill supports the "actions on a module** model:

- **Can be invoked anytime**: Before all components are done (if examples exist), after partial usage, interleaved with other actions
- **Allows component updates**: If usage reveals issues, suggest updating examples - not phase-locked, work fluidly
