## Context

The SQL scripts in risKg have several SQL errors that cause query failures:

1. **Column name error**: In `01_create_schema.sql` line 133, `st.subject_id` should be `st.subject_entity_id`

2. **Table name casing**: The existing OParl tables have uppercase names (e.g., `Paper`, `Person`) but the SQL queries are using lowercase (e.g., `paper`, `person`). PostgreSQL unquoted identifiers are case-insensitive but the actual table names in the database are uppercase, so we need to use double-quoted uppercase names

3. **Materialized view refresh issue**: The materialized views are being refreshed before they are created. The REFRESH statements need to be removed from the schema creation script and run separately

4. **Table name inconsistency**: The materialized views reference table names that don't match the actual table names in the database (e.g., `\"Paper\"` vs `\"paper\"`)

This is now critical because:
- The `2026-05-31-kg-setup` change created SQL files with SQL errors that will fail when executed
- The `2026-05-31-kg-coverage` change created SQL files with SQL errors that will fail when executed

## Goals / Non-Goals

**Goals:**
- Fix SQL errors in risKg SQL files (01_create_schema.sql, 02_initial_data.sql)
- Correct table name casing in SQL queries (use lowercase without double quotes)
- Remove invalid REFRESH statements from schema creation script
- Ensure SQL scripts can be executed without errors

**Non-Goals:**
- This is not a schema migration (no database changes required)
- This is not a performance optimization (no performance impact expected)
- This is not a feature addition (only fixing SQL errors)
- This is not a security fix (no security impact expected)
- This is not a domain change (the risKg domain remains as `https://ris-ki.de/ris`)

## Decisions

### Key Design Decisions

1. **Correct column names**: All `st.subject_id` references will be changed to `st.subject_entity_id` to match the actual table schema

2. **Use lowercase table names**: All table names will be lowercase without double quotes to match the actual table names in the database (PostgreSQL default)

3. **Remove materialized view refresh**: The REFRESH statements will be removed from the schema creation script and run separately (if needed) after the views are created

4. **No domain changes**: The risKg domain remains `https://ris-ki.de/ris` (no changes to domain references)

### Alternatives Considered

1. **Alternative: Use double-quoted uppercase table names** (not chosen)
   - This would require all table names to be double-quoted (e.g., `\"Paper\"`, `\"Person\"`)
   - Reason for not choosing: This would require all table names to be double-quoted, which is more complex and less portable

2. **Alternative: Change database table names to lowercase** (not chosen)
   - This would require database changes, which is out of scope for this change
   - Reason for not choosing: This would require database changes, which is out of scope for this change

3. **Alternative: Add database schema changes** (not chosen)
   - This would require schema changes, which is out of scope for this change
   - Reason for not choosing: This would require schema changes, which is out of scope for this change

## Risks / Trade-offs

1. **Risk: SQL errors** → **Mitigation**: Fix SQL errors in SQL scripts (column names, table names, REFRESH statements)

2. **Risk: Query performance** → **Mitigation**: No performance impact expected (this is a bug fix)

3. **Risk: Migration complexity** → **Mitigation**: Provide migration script to update all SQL queries with correct table name casing

## Migration Plan

**Deployment Steps:**
1. Review all SQL queries in risKg for SQL errors
2. Fix all SQL queries with correct column names
3. Fix all SQL queries with correct table name casing
4. Remove invalid REFRESH statements from schema creation script
5. Validate SQL queries against the `riski_agentic` database
6. Deploy the updated SQL queries
7. Monitor SQL query execution for any issues

**Rollback Strategy:**
- Keep a backup of the original SQL queries before applying changes
- If issues are detected, revert to the original SQL queries

**Testing Strategy:**
1. Test all SQL queries against the `riski_agentic` database
2. Test SQL queries with various input parameters
3. Test SQL queries with edge cases

## Open Questions

1. **Should we use double-quoted table names?**
   - Using double-quoted table names could help with table name casing issues
   - This is a complex change that requires careful consideration
   - For now, use lowercase table names (PostgreSQL default)

2. **Should we add database schema changes?**
   - Adding database schema changes could help with SQL errors
   - This is a complex change that requires careful consideration
   - For now, fix SQL errors in SQL scripts without database changes

3. **Should we add domain changes?**
   - Adding domain changes could help with SQL errors
   - This is a complex change that requires careful consideration
   - For now, no domain changes (risKg domain remains `https://ris-ki.de/ris`)