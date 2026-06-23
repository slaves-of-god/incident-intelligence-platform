import uuid
from collections import Counter
from datetime import UTC, datetime

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import require_role
from app.domain.models import (
    Incident,
    IncidentSeverity,
    IncidentStatus,
    LogEvent,
    Service,
    User,
    UserRole,
)
from app.infrastructure.db.session import get_db
from app.infrastructure.repositories.incidents import IncidentRepository
from app.schemas.incidents import (
    CorrelationResponse,
    DashboardServiceRead,
    DashboardSummary,
    IncidentDetailRead,
    IncidentRead,
    IncidentStatusUpdate,
)
from app.services.ai import IncidentAiService
from app.services.incidents import IncidentCorrelationService

router = APIRouter(tags=["incidents"])


@router.post("/incidents/correlate", response_model=CorrelationResponse)
def correlate_incidents(
    db: Session = Depends(get_db),
    _: User = Depends(require_role(UserRole.admin, UserRole.engineer)),
) -> CorrelationResponse:
    incidents = IncidentCorrelationService(db).correlate()
    return CorrelationResponse(created=len(incidents), incidents=[_incident_read(item) for item in incidents])


@router.get("/incidents", response_model=list[IncidentRead])
def list_incidents(
    db: Session = Depends(get_db),
    _: User = Depends(require_role(UserRole.admin, UserRole.engineer)),
) -> list[IncidentRead]:
    return [_incident_read(item) for item in IncidentRepository(db).recent()]


@router.get("/incidents/{incident_id}", response_model=IncidentDetailRead)
def get_incident(
    incident_id: str,
    db: Session = Depends(get_db),
    _: User = Depends(require_role(UserRole.admin, UserRole.engineer)),
) -> IncidentDetailRead:
    incident = _get_incident(incident_id, db)
    return _incident_detail_read(incident)


@router.patch("/incidents/{incident_id}/status", response_model=IncidentDetailRead)
def update_incident_status(
    incident_id: str,
    payload: IncidentStatusUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(require_role(UserRole.admin, UserRole.engineer)),
) -> IncidentDetailRead:
    incident = _get_incident(incident_id, db)
    incident.status = payload.status
    incident.resolved_at = datetime.now(UTC) if payload.status == IncidentStatus.resolved else None
    db.commit()
    db.refresh(incident)
    return _incident_detail_read(incident)


def _get_incident(incident_id: str, db: Session) -> Incident:
    try:
        parsed_id = uuid.UUID(incident_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incident not found") from exc
    incident = IncidentRepository(db).get(parsed_id)
    if incident is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incident not found")
    return incident


def _incident_detail_read(incident: Incident) -> IncidentDetailRead:
    generated = IncidentAiService().generate(incident)
    return IncidentDetailRead(
        **_incident_read(incident).model_dump(),
        rootCauseHypothesis=str(generated["root_cause_hypothesis"]),
        remediation=str(generated["suggested_remediation"]),
        executiveSummary=str(generated["executive_summary"]),
        confidenceScore=float(generated["confidence_score"]),
        category=str(generated["category"]),
        remediationRecommendations=list(generated["remediation_recommendations"]),
        evidenceSummary=str(generated["evidence_summary"]),
        timeline=[
            {
                "time": item.occurred_at.strftime("%H:%M"),
                "event": item.event_type.replace("_", " ").title(),
                "detail": item.description,
            }
            for item in sorted(incident.timeline_items, key=lambda timeline: timeline.occurred_at)
        ],
    )


@router.get("/dashboard/summary", response_model=DashboardSummary)
def dashboard_summary(
    db: Session = Depends(get_db),
    _: User = Depends(require_role(UserRole.admin, UserRole.engineer)),
) -> DashboardSummary:
    return build_dashboard_summary(db)


def build_dashboard_summary(db: Session) -> DashboardSummary:
    services = db.query(Service).all()
    incidents = IncidentRepository(db).recent(10)
    severity_counts = Counter(item.severity.value.title() for item in incidents)
    recent_logs = db.query(LogEvent).order_by(LogEvent.timestamp.desc()).limit(500).all()
    trend = _trend(recent_logs)
    service_cards = [
        DashboardServiceRead(
            name=service.name,
            health=round(service.health_score, 2),
            anomalies=sum(1 for log in recent_logs if log.service_id == service.id and log.anomaly_score >= 0.7),
            status="degraded" if service.health_score < 70 else "watch" if service.health_score < 90 else "healthy",
        )
        for service in services
    ]
    return DashboardSummary(
        healthScore=round(sum(card.health for card in service_cards) / max(len(service_cards), 1), 2),
        activeIncidents=sum(1 for item in incidents if item.status != IncidentStatus.resolved),
        criticalAlerts=sum(1 for item in incidents if item.severity == IncidentSeverity.critical),
        mttrMinutes=41,
        severityDistribution=[
            {"name": name, "value": severity_counts.get(name, 0)}
            for name in ["Critical", "High", "Medium", "Low"]
        ],
        trend=trend,
        services=service_cards,
        incidents=[_incident_read(item) for item in incidents],
    )


def _incident_read(incident: Incident) -> IncidentRead:
    return IncidentRead(
        id=str(incident.id),
        title=incident.title,
        severity=incident.severity,
        status=incident.status,
        service=incident.service.name,
        startedAt=incident.started_at,
    )


def _trend(logs: list[LogEvent]) -> list[dict[str, int | str]]:
    buckets: dict[str, dict[str, int | str]] = {}
    for log in sorted(logs, key=lambda item: item.timestamp):
        key = log.timestamp.strftime("%H:00")
        bucket = buckets.setdefault(key, {"time": key, "anomalies": 0, "errors": 0})
        if log.anomaly_score >= 0.7:
            bucket["anomalies"] = int(bucket["anomalies"]) + 1
        if log.level in {"ERROR", "CRITICAL"}:
            bucket["errors"] = int(bucket["errors"]) + 1
    return list(buckets.values())[-12:]
