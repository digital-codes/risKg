## 1. SQL Error Fixes

- [ ] 1.1 Fix column name error in sql/01_create_schema.sql (subject_id → subject_entity_id)
- [ ] 1.2 Fix table name casing in sql/01_create_schema.sql (use lowercase without double quotes)
- [ ] 1.3 Fix materialized view table names in sql/01_create_schema.sql (remove double quotes, use lowercase)
- [ ] 1.4 Remove invalid REFRESH statements from sql/01_create_schema.sql
- [ ] 1.5 Fix table name casing in sql/02_initial_data.sql (use lowercase without double quotes)
- [ ] 1.6 Fix table name casing in docs/tutorial.md (use lowercase without double quotes)
- [ ] 1.7 Fix table name casing in docs/risKg-ideas.md (use lowercase without double quotes)
- [ ] 1.8 Fix table name casing in openspec/changes/*.md (use lowercase without double quotes)

## 2. Validation

- [ ] 2.1 Validate SQL queries in sql/ directory against PostgreSQL database
- [ ] 2.2 Validate SQL queries in docs/ directory against PostgreSQL database
- [ ] 2.3 Validate SQL queries in openspec/ directory against PostgreSQL database
- [ ] 2.4 Test SQL queries with existing database
- [ ] 2.5 Test SQL queries with edge cases
- [ ] 2.6 Test SQL queries with large datasets

## 3. Documentation

- [ ] 3.1 Document all SQL errors and fixes in docs/
- [ ] 3.2 Document all SQL queries with correct table name casing in docs/
- [ ] 3.3 Document all SQL queries with correct column names in docs/
- [ ] 3.4 Document all SQL queries with correct REFRESH statements in docs/
- [ ] 3.5 Document all SQL queries with correct materialized views in docs/
- [ ] 3.6 Document all SQL queries with correct index creation in docs/