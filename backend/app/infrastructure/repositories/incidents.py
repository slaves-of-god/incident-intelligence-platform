import uuid

from sqlalchemy.orm import Session

from app.domain.models import Incident
from app.infrastructure.repositories.base import SqlAlchemyRepository


class IncidentRepository(SqlAlchemyRepository[Incident]):
    model = Incident

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def get(self, incident_id: uuid.UUID) -> Incident | None:
        return self.db.query(Incident).filter(Incident.id == incident_id).one_or_none()

    def recent(self, limit: int = 50) -> list[Incident]:
        return list(self.db.query(Incident).order_by(Incident.started_at.desc()).limit(limit).all())

