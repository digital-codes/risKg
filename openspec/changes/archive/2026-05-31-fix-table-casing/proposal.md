## Why

Most PostgreSQL tables in the `riski_agentic` database have uppercase table names (e.g., `Paper`, `Meeting`, `Person`). However, the SQL queries in risKg are using unquoted table names, which PostgreSQL treats as lowercase by default. This causes query failures because PostgreSQL's unquoted identifiers are case-insensitive and automatically converted to lowercase. To fix this, SQL queries must use properly quoted identifiers (double quotes) to match the actual uppercase table names.

This is now critical because the existing `2026-05-31-kg-setup` change created SQL files with table references that will fail when executed against the database.

## What Changes

### New Capabilities
- `quoted-identifiers`: New capability for proper PostgreSQL identifier quoting in SQL queries

### Modified Capabilities
- `sql-queries`: Existing SQL queries in `sql/` directory need modification to use double-quoted uppercase table names

## Impact

- **Affected code**: `sql/01_create_schema.sql`, `sql/02_initial_data.sql`, `src/kg/query.py`, `src/kg/migration.py`
- **Dependencies**: PostgreSQL database connection (existing dependencies maintained)
- **Breaking changes**: None - this is a bug fix
- **Performance**: No performance impact