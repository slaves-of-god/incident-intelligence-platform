from datetime import UTC, datetime

from app.domain.models import Incident, IncidentSeverity, IncidentStatus, IncidentTimeline, Service
from app.services.ai import IncidentAiService


def test_ai_generates_category_confidence_and_recommendations(db_session):
    service = Service(name="checkout-api", owner_team="platform", tier=1)
    db_session.add(service)
    db_session.flush()
    incident = Incident(
        service_id=service.id,
        title="Checkout timeout after cache rollout",
        severity=IncidentSeverity.critical,
        status=IncidentStatus.investigating,
        started_at=datetime.now(UTC),
        root_cause_hypothesis=None,
        remediation=None,
        executive_summary=None,
    )
    db_session.add(incident)
    db_session.flush()
    db_session.add(
        IncidentTimeline(
            incident_id=incident.id,
            occurred_at=datetime.now(UTC),
            event_type="cluster_started",
            description="Redis dependency timeout detected after rollout.",
        )
    )
    db_session.commit()

    generated = IncidentAiService().generate(incident)

    assert generated["category"] in {"dependency", "deployment"}
    assert generated["confidence_score"] >= 0.6
    assert len(generated["remediation_recommendations"]) >= 3
    assert "Evidence includes" in generated["evidence_summary"]
