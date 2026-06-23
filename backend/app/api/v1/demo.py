from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import require_role
from app.api.v1.incidents import build_dashboard_summary
from app.domain.models import User, UserRole
from app.infrastructure.db.session import get_db
from app.schemas.demo import DemoBootstrapResponse
from app.services.demo import DemoBootstrapService

router = APIRouter(prefix="/demo", tags=["demo"])


@router.post("/bootstrap", response_model=DemoBootstrapResponse)
def bootstrap_demo(
    db: Session = Depends(get_db),
    _: User = Depends(require_role(UserRole.admin, UserRole.engineer)),
) -> DemoBootstrapResponse:
    accepted_logs, analyzed_events, created_incidents = DemoBootstrapService(db).bootstrap()
    summary = build_dashboard_summary(db)
    return DemoBootstrapResponse(
        **summary.model_dump(),
        acceptedLogs=accepted_logs,
        analyzedEvents=analyzed_events,
        createdIncidents=created_incidents,
    )

