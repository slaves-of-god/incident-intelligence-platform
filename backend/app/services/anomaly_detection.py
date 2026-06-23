from collections import defaultdict
from datetime import UTC, datetime, timedelta
from statistics import mean, pstdev

from sqlalchemy.orm import Session

from app.domain.models import LogEvent, Service
from app.infrastructure.repositories.log_events import LogEventRepository


class AnomalyDetectionService:
    level_weights = {"DEBUG": 0.1, "INFO": 0.2, "WARN": 0.55, "ERROR": 0.82, "CRITICAL": 1.0}

    def __init__(self, db: Session) -> None:
        self.db = db
        self.logs = LogEventRepository(db)

    def score_recent_events(self, lookback_minutes: int = 120) -> list[LogEvent]:
        since = datetime.now(UTC) - timedelta(minutes=lookback_minutes)
        events = [
            event
            for event in self.logs.recent(1000)
            if self._aware_timestamp(event.timestamp) >= since
        ]
        baseline = [self.level_weights.get(event.level, 0.2) for event in events]
        average = mean(baseline) if baseline else 0.0
        deviation = pstdev(baseline) if len(baseline) > 1 else 0.1

        for event in events:
            weighted = self.level_weights.get(event.level, 0.2)
            z_score = max(0.0, (weighted - average) / max(deviation, 0.1))
            keyword_boost = 0.25 if any(token in event.message.lower() for token in ["timeout", "failed", "oom", "panic"]) else 0.0
            event.anomaly_score = min(1.0, round((weighted * 0.6) + (z_score * 0.2) + keyword_boost, 3))
        self.db.commit()
        return events

    def service_scores(self, events: list[LogEvent]) -> list[dict[str, object]]:
        grouped: dict[str, list[LogEvent]] = defaultdict(list)
        services = {str(service.id): service for service in self.db.query(Service).all()}
        for event in events:
            grouped[str(event.service_id)].append(event)

        scores = []
        for service_id, items in grouped.items():
            errors = [item for item in items if item.level in {"ERROR", "CRITICAL"}]
            average_score = mean([item.anomaly_score for item in items]) if items else 0.0
            trend = "rising" if len(errors) >= max(2, len(items) // 3) else "stable"
            service = services.get(service_id)
            if service is not None:
                service.health_score = max(0.0, round(100 - (average_score * 85), 2))
            scores.append(
                {
                    "service": service.name if service else service_id,
                    "sample_size": len(items),
                    "anomaly_score": round(average_score, 3),
                    "error_rate": round(len(errors) / max(len(items), 1), 3),
                    "trend": trend,
                }
            )
        self.db.commit()
        return sorted(scores, key=lambda item: float(item["anomaly_score"]), reverse=True)

    def trend_buckets(self, events: list[LogEvent], bucket_minutes: int = 30) -> list[dict[str, object]]:
        buckets: dict[datetime, dict[str, int]] = defaultdict(lambda: {"errors": 0, "warnings": 0, "anomalies": 0})
        for event in events:
            minute = (event.timestamp.minute // bucket_minutes) * bucket_minutes
            bucket_time = event.timestamp.replace(minute=minute, second=0, microsecond=0)
            if event.level in {"ERROR", "CRITICAL"}:
                buckets[bucket_time]["errors"] += 1
            if event.level == "WARN":
                buckets[bucket_time]["warnings"] += 1
            if event.anomaly_score >= 0.7:
                buckets[bucket_time]["anomalies"] += 1
        return [{"timestamp": key, **value} for key, value in sorted(buckets.items())]

    def _aware_timestamp(self, timestamp: datetime) -> datetime:
        if timestamp.tzinfo is None:
            return timestamp.replace(tzinfo=UTC)
        return timestamp
