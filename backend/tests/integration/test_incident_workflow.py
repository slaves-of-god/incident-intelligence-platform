from datetime import UTC, datetime

from app.domain.models import Incident, IncidentSeverity, IncidentStatus, Service


def _token(client) -> str:
    response = client.post(
        "/api/v1/auth/login",
        json={"email": "admin@example.com", "password": "admin123"},
    )
    return str(response.json()["access_token"])


def test_demo_bootstrap_creates_dashboard_data(client):
    response = client.post(
        "/api/v1/demo/bootstrap",
        headers={"Authorization": f"Bearer {_token(client)}"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["acceptedLogs"] == 32
    assert body["analyzedEvents"] >= 32
    assert body["createdIncidents"] >= 1
    assert body["activeIncidents"] >= 1
    assert body["services"]
    assert body["incidents"]


def test_dashboard_requires_authentication(client):
    assert client.get("/api/v1/dashboard/summary").status_code == 401

    response = client.get(
        "/api/v1/dashboard/summary",
        headers={"Authorization": f"Bearer {_token(client)}"},
    )

    assert response.status_code == 200
    assert "healthScore" in response.json()


def test_incident_detail_includes_ai_metadata(client, db_session):
    service = Service(name="payments", owner_team="platform", tier=1)
    db_session.add(service)
    db_session.flush()
    incident = Incident(
        service_id=service.id,
        title="Payment gateway dependency timeout",
        severity=IncidentSeverity.high,
        status=IncidentStatus.investigating,
        started_at=datetime.now(UTC),
        root_cause_hypothesis=None,
        remediation=None,
        executive_summary=None,
    )
    db_session.add(incident)
    db_session.commit()

    response = client.get(
        f"/api/v1/incidents/{incident.id}",
        headers={"Authorization": f"Bearer {_token(client)}"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["category"] == "dependency"
    assert 0 < body["confidenceScore"] <= 1
    assert body["remediationRecommendations"]


def test_incident_status_update_sets_resolution_time(client, db_session):
    service = Service(name="orders", owner_team="platform", tier=1)
    db_session.add(service)
    db_session.flush()
    incident = Incident(
        service_id=service.id,
        title="Orders API failures",
        severity=IncidentSeverity.high,
        status=IncidentStatus.investigating,
        started_at=datetime.now(UTC),
    )
    db_session.add(incident)
    db_session.commit()

    response = client.patch(
        f"/api/v1/incidents/{incident.id}/status",
        headers={"Authorization": f"Bearer {_token(client)}"},
        json={"status": "resolved"},
    )

    assert response.status_code == 200
    assert response.json()["status"] == "resolved"
    db_session.refresh(incident)
    assert incident.resolved_at is not None
