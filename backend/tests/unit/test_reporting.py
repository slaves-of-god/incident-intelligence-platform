from datetime import UTC, datetime

from app.domain.models import Incident, IncidentSeverity, IncidentStatus, IncidentTimeline, Service
from app.services.reporting import ReportingService


def test_markdown_report_contains_key_sections(db_session):
    service = Service(name="identity", owner_team="platform", tier=1)
    db_session.add(service)
    db_session.flush()
    incident = Incident(
        service_id=service.id,
        title="Identity login errors",
        severity=IncidentSeverity.high,
        status=IncidentStatus.investigating,
        started_at=datetime.now(UTC),
        root_cause_hypothesis="OAuth dependency latency.",
        remediation="Fail open cached keys and retry dependency calls.",
        executive_summary="Login errors increased for enterprise users.",
    )
    db_session.add(incident)
    db_session.flush()
    db_session.add(
        IncidentTimeline(
            incident_id=incident.id,
            occurred_at=datetime.now(UTC),
            event_type="detected",
            description="Error rate crossed baseline.",
        )
    )
    db_session.commit()

    markdown = ReportingService(db_session).markdown(incident)

    assert "# Postmortem: Identity login errors" in markdown
    assert "## Root-Cause Hypothesis" in markdown
    assert "OAuth dependency latency." in markdown
    assert "Confidence:" in markdown
    assert "## Remediation Checklist" in markdown
