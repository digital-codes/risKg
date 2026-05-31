---
name: risKg-kg-coverage
description: Use the Coverage Checker module for risKg to test knowledge graph coverage
license: MIT
compatibility: Requires risKg project structure and PostgreSQL database
metadata:
  author: auto-skill
  generatedAt: '2026-05-31T15:36:16.022Z
---

Use the Coverage Checker module for risKg. This module provides:
- Read-only coverage testing for knowledge graph entities
- Entity type and relationship type breakdown
- Multiple output formats (text, JSON, CSV)
- Graph traversal to find all reachable entities
- Coverage metrics calculation (total, unique, reachable entities)
- Edge-based reachability from knowledge graph edge

**Input**: Command to run or question about using the Coverage Checker module.

**Example commands:**
- `kg_coverage check` - Check coverage for all entities
- `kg_coverage report` - Get coverage report (text format)
- `kg_coverage report --json` - Get coverage report (JSON format)
- `kg_coverage report --csv` - Get coverage report (CSV format)
- `kg_coverage report --output path/to/file.txt` - Get coverage report and save to file
- `kg_coverage reachability` - Get reachability data
- `kg_coverage help` - Show help

**Steps**

1. **Determine the user's intent**

   - If the user wants to check coverage, get a report, get reachability data
   - If the user wants to see examples or run the example script
   - If the user has a specific question about the Coverage Checker module

2. **Select the appropriate component**

   - `check` - Check coverage for all entities
   - `report` - Get coverage report (text, JSON, CSV formats)
   - `reachability` - Get reachability data

3. **Execute the example**

   - Use the example script `src/kg_coverage/example.py`
   - Show the results

4. **Handle errors**

   - If there are errors, show the error message
   - Suggest solutions
   - Pause and ask for clarification

**Output During Usage**

```
## Using risKg KG Coverage Checker Module

**Component:** <component-name>
**Status:** ✓ Ready

### Examples

<examples for the module>

### Usage

<usage instructions>

### Results

<results>

All examples complete. You can use the Coverage Checker module for your use case.
```

**Output On Completion**

```
## Usage Complete

**Component:** <component-name>
**Status:** ✓ Complete

### Completed This Session
- [x] Check coverage for all entities
- [x] Get coverage report (text, JSON, CSV formats)
- [x] Get reachability data

All components complete. You can use the Coverage Checker module for your use case.
```

**Output On Error**

```
## Usage Failed

**Component:** <component-name)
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
- Use `src/kg_coverage/example.py` for examples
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