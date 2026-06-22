from typing import Generic, TypeVar

from sqlalchemy.orm import Session

from app.domain.models import Base

ModelT = TypeVar("ModelT", bound=Base)


class SqlAlchemyRepository(Generic[ModelT]):
    model: type[ModelT]

    def __init__(self, db: Session) -> None:
        self.db = db

    def add(self, entity: ModelT) -> ModelT:
        self.db.add(entity)
        self.db.flush()
        self.db.refresh(entity)
        return entity

    def list(self, limit: int = 100, offset: int = 0) -> list[ModelT]:
        return list(self.db.query(self.model).offset(offset).limit(limit).all())

