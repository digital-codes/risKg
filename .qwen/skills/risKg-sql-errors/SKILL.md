---
name: risKg-sql-errors
description: Fix SQL errors in risKg SQL scripts (column names, table casing, REFRESH statements)
source: auto-skill
extracted_at: '2026-05-31T18:38:45.144Z
---

# risKg SQL Errors Skill

This skill helps fix SQL errors in risKg SQL scripts. SQL errors include:
- Column name errors (e.g., `subject_id` → `subject_entity_id`)
- Table name casing errors (e.g., `Paper` → `paper` for PostgreSQL lowercase)
- Materialized view issues (e.g., invalid REFRESH statements)

## Prerequisites

- PostgreSQL database `riski_agentic` running
- Write permissions to the database (e.g., database owner or superuser)
- Existing OParl tables in the database (the scripts assume tables like `paper`, `person`, `body`, etc. exist)

## Files to Fix

1. **sql/01_create_schema.sql**
   - Fix column name: `st.subject_id` → `st.subject_entity_id`
   - Fix table name casing: `\"Paper\"` → `paper`, `\"Person\"` → `person`
   - Fix materialized view table names: remove double quotes, use lowercase
   - Remove invalid REFRESH statements

2. **sql/02_initial_data.sql**
   - Fix table name casing: `\"Paper\"` → `paper`, `\"Person\"` → `person`

3. **docs/tutorial.md**
   - Fix table name casing: `Paper` → `paper`, `Person` → `person`

4. **openspec/changes/*.md`
   - Fix table name casing: `Paper` → `paper`, `Person` → `person`

## Running the Scripts

```bash
# Connect with write permissions (use your database credentials)
psql -h localhost -U <username> -d riski_agentic -f sql/01_create_schema.sql
psql -h localhost -U <username> -d riski_agentic -f sql/02_initial_data.sql
```

## Domain Configuration

All references use the risKg domain: `https://ris-ki.de/ris`

The domain is configured in `src/riskg_config.py`:
- `RISKG_BASE_URI = "https://ris-ki.de/ris"`

## Troubleshooting

### Permission Denied
If you get "permission denied for schema public":
- Run the script with a user with write permissions (database owner or superuser)
- Or grant permissions to the user: `GRANT ALL PRIVILEGES ON SCHEMA public TO <username>`

### Table Already Exists
If you get "relation already exists":
- The tables are already created, skip the schema creation script
- Only run the initial data script to populate the data

### Table Not Found
If you get "relation does not exist":
- Ensure the existing OParl tables are in the database
- The scripts assume tables like `paper`, `person`, `body`, etc. exist

## More Information

For more information about the Knowledge Graph modules, see the Python module documentation.