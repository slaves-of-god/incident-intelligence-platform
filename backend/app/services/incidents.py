from collections import Counter, defaultdict
from datetime import UTC, datetime
from statistics import mean

from sqlalchemy.orm import Session

from app.domain.models import (
    Incident,
    IncidentSeverity,
    IncidentStatus,
    IncidentTimeline,
    LogEvent,
    Service,
)
from app.infrastructure.repositories.incidents import IncidentRepository
from app.infrastructure.repositories.log_events import LogEventRepository


class IncidentCorrelationService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.logs = LogEventRepository(db)
        self.incidents = IncidentRepository(db)

    def correlate(self, threshold: float = 0.7) -> list[Incident]:
        candidates = [event for event in self.logs.recent(1000) if event.anomaly_score >= threshold]
        grouped: dict[str, list[LogEvent]] = defaultdict(list)
        for event in candidates:
            key = f"{event.service_id}:{event.trace_id or event.timestamp.strftime('%Y%m%d%H')}"
            grouped[key].append(event)

        created: list[Incident] = []
        for events in grouped.values():
            if len(events) < 2:
                continue
            events.sort(key=lambda item: item.timestamp)
            service = self.db.query(Service).filter(Service.id == events[0].service_id).one()
            severity = self._severity(events)
            incident = Incident(
                service_id=service.id,
                title=f"{service.name} anomaly cluster with {len(events)} related failures",
                severity=severity,
                status=IncidentStatus.investigating,
                started_at=events[0].timestamp,
                root_cause_hypothesis=self._hypothesis(events, service),
                remediation=self._remediation(events, service),
                executive_summary=self._summary(events, service),
            )
            self.db.add(incident)
            self.db.flush()
            self._timeline(incident, events)
            created.append(incident)
        self.db.commit()
        return created

    def _severity(self, events: list[LogEvent]) -> IncidentSeverity:
        levels = Counter(event.level for event in events)
        if levels["CRITICAL"] or len(events) >= 20:
            return IncidentSeverity.critical
        if levels["ERROR"] >= 3:
            return IncidentSeverity.high
        if levels["WARN"] >= 2:
            return IncidentSeverity.medium
        return IncidentSeverity.low

    def _hypothesis(self, events: list[LogEvent], service: Service) -> str:
        frequent_terms = Counter(word.lower().strip(".,:;") for event in events for word in event.message.split())
        signal = ", ".join([term for term, _ in frequent_terms.most_common(3)])
        return (
            f"Related failures in {service.name} share trace or time-window proximity. "
            f"The strongest message signals are {signal}, suggesting a localized dependency or rollout issue."
        )

    def _remediation(self, events: list[LogEvent], service: Service) -> str:
        levels = {event.level for event in events}
        if "CRITICAL" in levels:
            return f"Page the {service.owner_team} owner, freeze deploys, and roll back the latest risky change."
        return f"Inspect recent deploys for {service.name}, compare dependency latency, and add temporary rate limits."

    def _summary(self, events: list[LogEvent], service: Service) -> str:
        average = mean([event.anomaly_score for event in events])
        return (
            f"{service.name} produced {len(events)} correlated anomalous logs with an average score of "
            f"{average:.2f}. Impact is currently isolated to service tier {service.tier}."
        )

    def _timeline(self, incident: Incident, events: list[LogEvent]) -> None:
        self.db.add_all(
            [
                IncidentTimeline(
                    incident_id=incident.id,
                    occurred_at=events[0].timestamp,
                    event_type="cluster_started",
                    description="First anomalous event detected in correlated cluster.",
                    evidence={"log_id": str(events[0].id)},
                ),
                IncidentTimeline(
                    incident_id=incident.id,
                    occurred_at=datetime.now(UTC),
                    event_type="hypothesis_generated",
                    description="Root-cause hypothesis and remediation generated from event cluster.",
                    evidence={"event_count": len(events)},
                ),
            ]
        )

