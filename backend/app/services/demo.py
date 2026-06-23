from datetime import UTC, datetime, timedelta

from sqlalchemy.orm import Session

from app.schemas.logs import LogEventCreate
from app.services.anomaly_detection import AnomalyDetectionService
from app.services.incidents import IncidentCorrelationService
from app.services.ingestion import IngestionService


class DemoBootstrapService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def bootstrap(self) -> tuple[int, int, int]:
        events = self._events()
        persisted = IngestionService(self.db).ingest_batch(events)
        analyzed = AnomalyDetectionService(self.db).score_recent_events(240)
        created = IncidentCorrelationService(self.db).correlate()
        return len(persisted), len(analyzed), len(created)

    def _events(self) -> list[LogEventCreate]:
        now = datetime.now(UTC).replace(second=0, microsecond=0)
        scenarios = [
            ("checkout-api", "trace-checkout-cache", "Redis timeout failed after cache key rollout"),
            ("payments", "trace-payment-gateway", "Payment gateway dependency timeout failed"),
            ("identity", "trace-identity-oauth", "OAuth token refresh failed for enterprise login"),
            ("search", "trace-search-index", "Search index shard warning latency increased"),
        ]
        events: list[LogEventCreate] = []
        for service_index, (service, trace_id, failure_message) in enumerate(scenarios):
            base_time = now - timedelta(minutes=80 - (service_index * 12))
            for index in range(8):
                if index in {3, 4, 5, 6}:
                    level = "CRITICAL" if service_index == 0 and index == 5 else "ERROR"
                    message = failure_message
                elif index == 7:
                    level = "WARN"
                    message = f"{service} retry queue depth rising"
                else:
                    level = "INFO"
                    message = f"{service} request completed"
                events.append(
                    LogEventCreate(
                        service=service,
                        timestamp=base_time + timedelta(minutes=index * 2),
                        level=level,
                        message=message,
                        trace_id=trace_id,
                        span_id=f"span-{service_index}-{index}",
                        attributes={"source": "demo-bootstrap", "sequence": index},
                    )
                )
        return events

