import uuid
from datetime import datetime

from sqlalchemy.orm import Session

from app.domain.models import LogEvent
from app.infrastructure.repositories.base import SqlAlchemyRepository


class LogEventRepository(SqlAlchemyRepository[LogEvent]):
    model = LogEvent

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def list_for_service(self, service_id: uuid.UUID, since: datetime | None = None) -> list[LogEvent]:
        query = self.db.query(LogEvent).filter(LogEvent.service_id == service_id)
        if since is not None:
            query = query.filter(LogEvent.timestamp >= since)
        return list(query.order_by(LogEvent.timestamp.asc()).all())

    def recent(self, limit: int = 500) -> list[LogEvent]:
        return list(self.db.query(LogEvent).order_by(LogEvent.timestamp.desc()).limit(limit).all())

