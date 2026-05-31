## Context

The current testing strategy uses mocking to replace database interactions and other dependencies. This leads to tests that do not exercise real code paths, reducing confidence in coverage and potentially hiding integration issues. The project policy explicitly forbids mocking in unit tests, favoring real function calls with synthetic data.

## Goals / Non-Goals

**Goals:**
- Remove all mocking from test suites.
- Provide deterministic synthetic data generators for tests.
- Ensure tests never write to the PostgreSQL database.
- Maintain or improve test coverage and execution speed.

**Non-Goals:**
- Refactor production code beyond what is required for testing.
- Introduce new external testing libraries.

## Decisions

- **Synthetic Data Utilities**: Implement a `tests/utils/data.py` module containing functions that return in‑memory model instances and fixture data. This avoids needing a live database.
- **In‑Memory SQLite for SQLAlchemy**: Configure the test environment to use SQLite in memory via SQLAlchemy's `create_engine('sqlite:///:memory:')` for any ORM interactions.
- **No Mock Libraries**: Do not import `unittest.mock` or third‑party mocking frameworks in test code.
- **Dependency Injection**: Where functions currently receive a `Session` object, pass the in‑memory session from the test utilities.

## Risks / Trade-offs

- **Risk**: Synthetic data may not capture all edge cases of real database state → Mitigation: cover edge cases explicitly in data generators.
- **Risk**: Switching to SQLite may expose ORM incompatibilities → Mitigation: run a quick integration test against a temporary PostgreSQL container in CI.
