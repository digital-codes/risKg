## Why

The codebase currently relies on mocking in unit tests, which hampers test realism and coverage reliability. Removing mocks and using real functions with synthetic data improves test fidelity and aligns with the project policy of avoiding mocks.

## What Changes

- Eliminate all mocking sections from test code.
- Implement real helper functions that provide deterministic synthetic data for tests.
- Ensure tests do not write to PostgreSQL; use in‑memory or mock‑free data sources.
- Update documentation to reflect the new testing approach.

## Capabilities

### New Capabilities
- `real-test-functions`: Provide concrete data generation utilities for testing without mocks.

### Modified Capabilities
- `unit-testing`: Adjust requirements to prohibit mocking and require synthetic data generation.

## Impact

- Test modules will be refactored to use the new utilities.
- No changes to production code logic.
- CI pipelines may need minor adjustments for the new test utilities.
