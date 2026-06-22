import os
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient

os.environ["DATABASE_URL"] = "sqlite+pysqlite:///./test_incident_intelligence.db"
os.environ["SECRET_KEY"] = "test-secret"

from app.infrastructure.db.session import SessionLocal, init_db, seed_demo_users  # noqa: E402
from app.main import app  # noqa: E402


@pytest.fixture(scope="session", autouse=True)
def database() -> Generator[None, None, None]:
    init_db()
    seed_demo_users()
    yield


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


@pytest.fixture
def db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

