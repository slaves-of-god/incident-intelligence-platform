import os
import tempfile
import uuid
from collections.abc import Generator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

test_db_path = Path(tempfile.gettempdir()) / f"incident_intelligence_test_{uuid.uuid4().hex}.db"

os.environ["DATABASE_URL"] = f"sqlite+pysqlite:///{test_db_path.as_posix()}"
os.environ["SECRET_KEY"] = "test-secret"
os.environ["SEARCH_INDEX_ENABLED"] = "false"

from app.domain.models import Base  # noqa: E402
from app.infrastructure.db.session import (  # noqa: E402
    SessionLocal,
    engine,
    init_db,
    seed_demo_users,
)
from app.main import app  # noqa: E402


@pytest.fixture(autouse=True)
def database() -> Generator[None, None, None]:
    Base.metadata.drop_all(bind=engine)
    init_db()
    seed_demo_users()
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="session", autouse=True)
def cleanup_database_file() -> Generator[None, None, None]:
    yield
    engine.dispose()
    if test_db_path.exists():
        test_db_path.unlink()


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
