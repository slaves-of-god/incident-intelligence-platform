from sqlalchemy.orm import Session

from app.domain.models import LogEvent
from app.infrastructure.repositories.log_events import LogEventRepository
from app.infrastructure.repositories.services import ServiceRepository
from app.infrastructure.search import LogSearchIndex
from app.schemas.logs import LogEventCreate


class IngestionService:
    def __init__(self, db: Session, search: LogSearchIndex | None = None) -> None:
        self.db = db
        self.services = ServiceRepository(db)
        self.logs = LogEventRepository(db)
        self.search = search or LogSearchIndex()

    def ingest(self, payload: LogEventCreate) -> LogEvent:
        service = self.services.get_or_create(payload.service)
        event = self.logs.add(
            LogEvent(
                service_id=service.id,
                timestamp=payload.timestamp,
                level=payload.level,
                message=payload.message,
                trace_id=payload.trace_id,
                span_id=payload.span_id,
                attributes=payload.attributes,
            )
        )
        self.search.index_log(event, service.name)
        return event

    def ingest_batch(self, events: list[LogEventCreate]) -> list[LogEvent]:
        persisted = [self.ingest(event) for event in events]
        self.db.commit()
        return persisted

