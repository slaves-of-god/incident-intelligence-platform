from datetime import UTC, datetime

from app.domain.models import LogEvent, Service
from app.services.anomaly_detection import AnomalyDetectionService


def test_anomaly_detection_scores_error_keywords(db_session):
    service = Service(name="checkout-api", owner_team="payments", tier=1)
    db_session.add(service)
    db_session.flush()
    db_session.add_all(
        [
            LogEvent(
                service_id=service.id,
                timestamp=datetime.now(UTC),
                level="INFO",
                message="request completed",
            ),
            LogEvent(
                service_id=service.id,
                timestamp=datetime.now(UTC),
                level="CRITICAL",
                message="payment dependency timeout failed",
            ),
        ]
    )
    db_session.commit()

    events = AnomalyDetectionService(db_session).score_recent_events()

    critical = next(event for event in events if event.level == "CRITICAL")
    assert critical.anomaly_score >= 0.7

