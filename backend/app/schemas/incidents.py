from datetime import datetime

from pydantic import BaseModel

from app.domain.models import IncidentSeverity, IncidentStatus


class TimelineItemRead(BaseModel):
    time: str
    event: str
    detail: str


class IncidentRead(BaseModel):
    id: str
    title: str
    severity: IncidentSeverity
    status: IncidentStatus
    service: str
    startedAt: datetime


class IncidentDetailRead(IncidentRead):
    rootCauseHypothesis: str
    remediation: str
    executiveSummary: str
    confidenceScore: float
    category: str
    remediationRecommendations: list[str]
    evidenceSummary: str
    timeline: list[TimelineItemRead]


class IncidentStatusUpdate(BaseModel):
    status: IncidentStatus


class CorrelationResponse(BaseModel):
    created: int
    incidents: list[IncidentRead]


class DashboardServiceRead(BaseModel):
    name: str
    health: float
    anomalies: int
    status: str


class DashboardSummary(BaseModel):
    healthScore: float
    activeIncidents: int
    criticalAlerts: int
    mttrMinutes: int
    severityDistribution: list[dict[str, int | str]]
    trend: list[dict[str, int | str]]
    services: list[DashboardServiceRead]
    incidents: list[IncidentRead]
