from sqlalchemy.orm import Session

from app.domain.models import Service
from app.infrastructure.repositories.base import SqlAlchemyRepository


class ServiceRepository(SqlAlchemyRepository[Service]):
    model = Service

    def __init__(self, db: Session) -> None:
        super().__init__(db)

    def get_or_create(self, name: str, owner_team: str = "platform", tier: int = 2) -> Service:
        service = self.db.query(Service).filter(Service.name == name).one_or_none()
        if service is not None:
            return service
        return self.add(Service(name=name, owner_team=owner_team, tier=tier))

