"""Pytest fixtures for the test suite.

Provides an in‑memory SQLite database for SQLAlchemy sessions, ensuring no
writes reach the production PostgreSQL instance.
"""

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Assuming the project uses a SQLAlchemy Base declared somewhere (e.g., src.kg.base)
# Import the Base to create tables in the in‑memory database.
try:
    from src.kg import Base  # type: ignore
except ImportError:
    Base = None  # Fallback if Base is not defined; tests must handle this.


@pytest.fixture(scope="function")
def db_session():
    """Create a new SQLite in‑memory session for each test function."""
    engine = create_engine("sqlite:///:memory:")
    if Base is not None:
        Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.close()
    engine.dispose()
