## Context

PostgreSQL treats unquoted identifiers as case-insensitive and automatically converts them to lowercase. When tables are created with uppercase names (e.g., `Paper`, `Meeting`, `Person`), any SQL queries that reference these tables without proper quoting will fail because PostgreSQL will look for lowercase table names.

Example of failing query:
```sql
SELECT * FROM paper;
```

The correct query should be:
```sql
SELECT * FROM "Paper";
```

This is the root cause of the SQL query failures in risKg. The `riski_agentic` database has existing tables with uppercase names (e.g., `Paper`, `Meeting`, `Person`, `Body`, `Organization`, `LegislativeTerm`, `AgendaItem`, `File`, `Consultation`, `Membership`, `Location`, `System`).

## Goals / Non-Goals

**Goals:**
- Update all SQL queries in risKg to use properly double-quoted uppercase table names
- Ensure all new SQL queries use correct table name casing
- Maintain compatibility with existing database schema
- Provide guidance for future SQL query development

**Non-Goals:**
- This is not a schema migration (no database changes required)
- This is not a performance optimization (no performance impact expected)
- This is not a feature addition (only fixing existing SQL queries)

## Decisions

### Key Design Decisions

1. **Double-quote all table names**: All table names will be double-quoted in SQL queries to match the existing uppercase table names in the PostgreSQL database.

2. **Use SQL dialect compatibility**: Use PostgreSQL SQL dialect for all queries to ensure compatibility with the existing database schema.

3. **Provide migration script**: Create a migration script to update all SQL queries with correct table name casing.

4. **Add validation**: Add validation in the query generation to ensure all table names are properly quoted.

5. **Documentation**: Document the table name casing rules for future SQL query development.

### Alternatives Considered

1. **Alternative: Rename tables to lowercase** (not chosen)
   - This would require schema changes, which is out of scope for this change
   - Reason for not choosing: This would require schema changes, which is out of scope for this change

2. **Alternative: Configure PostgreSQL to treat unquoted identifiers as case-sensitive** (not chosen)
   - This would require database configuration changes, which is out of scope for this change
   - Reason for not choosing: This would require database configuration changes, which is out of scope for this change

3. **Alternative: Use a SQL query builder library** (not chosen)
   - This would require adding a new dependency
   - Reason for not choosing: This would require adding a new dependency, which is out of scope for this change

## Risks / Trade-offs

1. **Risk: SQL query failures** → **Mitigation**: Use double-quoted table names in all SQL queries

2. **Risk: Query performance** → **Mitigation**: No performance impact expected (this is a bug fix)

3. **Risk: Migration complexity** → **Mitigation**: Provide migration script to update all SQL queries with correct table name casing

## Migration Plan

**Deployment Steps:**
1. Review all SQL queries in risKg for table name casing issues
2. Update all SQL queries with double-quoted table names
3. Validate SQL queries against the `riski_agentic` database
4. Deploy the updated SQL queries
5. Monitor SQL query execution for any issues

**Rollback Strategy:**
- Keep a backup of the original SQL queries before applying changes
- If issues are detected, revert to the original SQL queries

**Testing Strategy:**
1. Test all SQL queries against the `riski_agentic` database
2. Test SQL queries with various input parameters
3. Test SQL queries with edge cases

## Open Questions

1. **Should we use a SQL query builder library?**
   - Using a SQL query builder library could help prevent SQL injection attacks, but it would require adding a new dependency
   - This change is focused on fixing existing SQL queries, not adding new dependencies
   - For future work, consider using a SQL query builder library like SQLAlchemy or Django ORM

2. **Should we create a separate module for SQL query generation?**
   - Creating a separate module for SQL query generation could help separate concerns and improve maintainability
   - This change is focused on fixing existing SQL queries, not creating new modules
   - For future work, consider creating a separate module for SQL query generation

3. **Should we create a separate module for SQL query generation with validation?**
   - Creating a separate module for SQL query generation with validation could help ensure SQL query correctness
   - This change is focused on fixing existing SQL queries, not creating new modules
   - For future work, consider creating a separate module for SQL query generation with validation