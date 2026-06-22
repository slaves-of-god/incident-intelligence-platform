import uuid

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.api.deps import require_role
from app.domain.models import User, UserRole
from app.infrastructure.db.session import get_db
from app.infrastructure.repositories.incidents import IncidentRepository
from app.schemas.reports import AiSummaryResponse, ReportResponse
from app.services.ai import IncidentAiService
from app.services.reporting import ReportingService

router = APIRouter(prefix="/incidents/{incident_id}", tags=["reports"])


@router.post("/ai-summary", response_model=AiSummaryResponse)
def ai_summary(
    incident_id: str,
    db: Session = Depends(get_db),
    _: User = Depends(require_role(UserRole.admin, UserRole.engineer)),
) -> AiSummaryResponse:
    incident = _get_incident(incident_id, db)
    generated = IncidentAiService().generate(incident)
    return AiSummaryResponse(**generated)


@router.post("/reports/markdown", response_model=ReportResponse)
def markdown_report(
    incident_id: str,
    db: Session = Depends(get_db),
    _: User = Depends(require_role(UserRole.admin, UserRole.engineer)),
) -> ReportResponse:
    incident = _get_incident(incident_id, db)
    report = ReportingService(db).persist_markdown(incident)
    return ReportResponse(incident_id=str(incident.id), format=report.format, content=report.content)


@router.get("/reports/pdf")
def pdf_report(
    incident_id: str,
    db: Session = Depends(get_db),
    _: User = Depends(require_role(UserRole.admin, UserRole.engineer)),
) -> Response:
    incident = _get_incident(incident_id, db)
    content = ReportingService(db).pdf_bytes(incident)
    return Response(
        content=content,
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="incident-{incident.id}.pdf"'},
    )


def _get_incident(incident_id: str, db: Session):
    try:
        parsed_id = uuid.UUID(incident_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incident not found") from exc
    incident = IncidentRepository(db).get(parsed_id)
    if incident is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incident not found")
    return incident

