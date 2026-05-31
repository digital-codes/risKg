## ADDED Requirements

### Requirement: Real test data utilities
The system SHALL provide deterministic synthetic data generation functions for unit tests, eliminating the need for mocking external dependencies.

#### Scenario: Generate user entity
- **WHEN** the test calls `create_test_user()` from `tests.utils.data`
- **THEN** the function returns a SQLAlchemy `User` model instance populated with realistic default values and without persisting to the database.

### Requirement: In‑memory database usage
The test environment SHALL configure SQLAlchemy to use an SQLite in‑memory database for any ORM operations, ensuring no writes to the production PostgreSQL instance.

#### Scenario: Perform query in test
- **WHEN** a test runs a query against the in‑memory session
- **THEN** the query executes against SQLite and returns expected results without affecting external databases.
