## 1. Setup

- [x] 1.1 Create `tests/utils` package with `__init__.py`
- [x] 1.2 Add `data.py` module providing synthetic data generator functions
- [x] 1.3 Configure test settings to use SQLite in‑memory database for SQLAlchemy

## 2. Implement Synthetic Data Utilities

- [x] 2.1 Implement `create_test_user()` returning a `User` model instance with default attributes
- [x] 2.2 Implement additional generators as needed (e.g., `create_test_document()`) following the same pattern
- [x] 2.3 Ensure generators do not commit to any database session

## 3. Refactor Tests to Use Real Functions

- [x] 3.1 Identify all test files currently using `unittest.mock` or `patch`
- [x] 3.2 Replace mocks with calls to the new synthetic data utilities
- [x] 3.3 Remove `import mock` statements and related dependencies

## 4. CI / Test Suite Adjustments

- [x] 4.1 Update CI configuration to set the `TEST_ENV=sqlite` variable
- [x] 4.2 Verify that the entire test suite runs against the in‑memory database without failures
- [ ] 4.3 Ensure coverage thresholds are still met
