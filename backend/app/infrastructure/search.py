from elasticsearch import Elasticsearch

from app.core.config import get_settings
from app.domain.models import LogEvent


class LogSearchIndex:
    def __init__(self) -> None:
        settings = get_settings()
        self.enabled = settings.search_index_enabled
        self.client = Elasticsearch(settings.elasticsearch_url, request_timeout=1)
        self.index_name = "log-events"

    def index_log(self, event: LogEvent, service_name: str) -> None:
        if not self.enabled:
            return
        document = {
            "id": str(event.id),
            "service": service_name,
            "timestamp": event.timestamp.isoformat(),
            "level": event.level,
            "message": event.message,
            "trace_id": event.trace_id,
            "span_id": event.span_id,
            "attributes": event.attributes,
            "anomaly_score": event.anomaly_score,
        }
        try:
            self.client.index(index=self.index_name, id=str(event.id), document=document)
        except Exception:
            # Local development should keep ingesting even when Elasticsearch is booting.
            return
