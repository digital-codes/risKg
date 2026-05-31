## Why

The SQL scripts in risKg have several SQL errors that cause query failures:

1. **Column name error**: In `01_create_schema.sql` line 133, `st.subject_id` should be `st.subject_entity_id`

2. **Table name casing**: The existing OParl tables have uppercase names (e.g., `Paper`, `Person`) but the SQL queries are using lowercase (e.g., `paper`, `person`). PostgreSQL unquoted identifiers are case-insensitive but the actual table names in the database are uppercase, so we need to use double-quoted uppercase names

3. **Materialized view refresh issue**: The materialized views are being refreshed before they are created. The REFRESH statements need to be removed from the schema creation script and run separately

4. **Table name inconsistency**: The materialized views reference table names that don't match the actual table names in the database (e.g., `\"Paper\"` vs `\"paper\"`)

This is now critical because:
- The `2026-05-31-kg-setup` change created SQL files with SQL errors that will fail when executed
- The `2026-05-31-kg-coverage` change created SQL files with SQL errors that will fail when executed

## What Changes

### New Capabilities
- `sql-errors`: New capability for fixing SQL errors in risKg SQL files

### Modified Capabilities
- `sql-scripts`: Existing SQL scripts in `sql/` directory need modification:
  - Fix `01_create_schema.sql`: Correct `st.subject_id` → `st.subject_entity_id`, fix table names to match database (lowercase without double quotes)
  - Fix `02_initial_data.sql`: Fix table names to match database (lowercase without double quotes)
  - Fix materialized view table names (remove double quotes, use lowercase)
  - Remove invalid REFRESH statements from schema creation script

## Impact

- **Affected code**: `sql/01_create_schema.sql`, `sql/02_initial_data.sql`
- **Dependencies**: PostgreSQL database connection (existing dependencies maintained)
- **Breaking changes**: None - this is a bug fix
- **Performance**: No performance impact