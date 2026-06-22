from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import get_settings
from app.core.security import hash_password
from app.domain.models import Base
from app.domain.models import User, UserRole

settings = get_settings()
engine = create_engine(settings.database_url, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, expire_on_commit=False)


def init_db() -> None:
    Base.metadata.create_all(bind=engine)


def seed_demo_users() -> None:
    with SessionLocal() as db:
        if db.query(User).filter(User.email == "admin@example.com").one_or_none() is None:
            db.add(
                User(
                    email="admin@example.com",
                    full_name="Platform Admin",
                    role=UserRole.admin,
                    password_hash=hash_password("admin123"),
                )
            )
        if db.query(User).filter(User.email == "engineer@example.com").one_or_none() is None:
            db.add(
                User(
                    email="engineer@example.com",
                    full_name="Incident Engineer",
                    role=UserRole.engineer,
                    password_hash=hash_password("engineer123"),
                )
            )
        db.commit()


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
