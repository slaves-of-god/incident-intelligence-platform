from collections import Counter

from app.domain.models import Incident


class IncidentAiService:
    """Local deterministic AI facade for portfolio demos and offline testability."""

    def generate(self, incident: Incident) -> dict[str, str | float | list[str]]:
        service = incident.service.name
        evidence = [item.description for item in incident.timeline_items]
        evidence_text = " ".join(evidence) or "No timeline evidence available yet."
        category = self._category(evidence_text, incident.title)
        confidence = self._confidence_score(incident)
        recommendations = self._recommendations(service, category, confidence)
        return {
            "root_cause_hypothesis": incident.root_cause_hypothesis
            or (
                f"{service} experienced a {category} failure pattern. "
                f"Evidence: {evidence_text}"
            ),
            "suggested_remediation": incident.remediation
            or " ".join(recommendations),
            "executive_summary": incident.executive_summary
            or f"{incident.title} affected {service}. The incident is under investigation with automated evidence collection.",
            "confidence_score": confidence,
            "category": category,
            "remediation_recommendations": recommendations,
            "evidence_summary": self._evidence_summary(incident),
        }

    def _category(self, evidence_text: str, title: str) -> str:
        signal = f"{title} {evidence_text}".lower()
        category_keywords = {
            "dependency": ["dependency", "gateway", "redis", "oauth", "timeout"],
            "deployment": ["deploy", "rollout", "revision", "migration"],
            "capacity": ["queue", "saturation", "pool", "latency", "throttle"],
            "data": ["index", "shard", "schema", "cardinality"],
        }
        scores = {
            category: sum(1 for keyword in keywords if keyword in signal)
            for category, keywords in category_keywords.items()
        }
        category, score = max(scores.items(), key=lambda item: item[1])
        return category if score else "unknown"

    def _confidence_score(self, incident: Incident) -> float:
        timeline_signal = min(len(incident.timeline_items) * 0.12, 0.36)
        alert_signal = min(len(incident.alerts) * 0.08, 0.24)
        severity_signal = {
            "critical": 0.18,
            "high": 0.14,
            "medium": 0.1,
            "low": 0.06,
        }[incident.severity.value]
        text_signal = 0.16 if incident.root_cause_hypothesis else 0.06
        return round(min(0.98, 0.28 + timeline_signal + alert_signal + severity_signal + text_signal), 2)

    def _recommendations(self, service: str, category: str, confidence: float) -> list[str]:
        baseline = [
            f"Stabilize {service} by confirming current error rate, saturation, and dependency latency.",
            "Capture owner, impact, mitigation, and follow-up action items in the postmortem.",
        ]
        by_category = {
            "dependency": f"Validate upstream dependency health and add timeout, retry, and circuit-breaker guardrails for {service}.",
            "deployment": f"Compare the incident window against recent deploys and roll back or canary the risky change for {service}.",
            "capacity": f"Inspect queue depth, connection pools, and autoscaling thresholds for {service}.",
            "data": f"Review index, schema, and high-cardinality data changes affecting {service}.",
            "unknown": f"Collect additional traces and service-level metrics before assigning final cause for {service}.",
        }
        confidence_note = (
            "Proceed with the primary mitigation while validating evidence in parallel."
            if confidence >= 0.75
            else "Treat this as a working hypothesis until more correlated evidence is collected."
        )
        return [baseline[0], by_category[category], confidence_note, baseline[1]]

    def _evidence_summary(self, incident: Incident) -> str:
        event_types = Counter(item.event_type for item in incident.timeline_items)
        if not event_types:
            return "No timeline evidence has been attached yet."
        summary = ", ".join(
            f"{count} {event_type.replace('_', ' ')}" for event_type, count in event_types.most_common()
        )
        return f"Evidence includes {summary} across the incident timeline."
