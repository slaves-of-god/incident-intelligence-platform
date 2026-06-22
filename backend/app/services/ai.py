from app.domain.models import Incident


class IncidentAiService:
    """Local deterministic AI facade for portfolio demos and offline testability."""

    def generate(self, incident: Incident) -> dict[str, str]:
        service = incident.service.name
        evidence = [item.description for item in incident.timeline_items]
        evidence_text = " ".join(evidence) or "No timeline evidence available yet."
        return {
            "root_cause_hypothesis": incident.root_cause_hypothesis
            or f"{service} experienced a correlated failure pattern. Evidence: {evidence_text}",
            "suggested_remediation": incident.remediation
            or f"Stabilize {service}, compare recent deploys, inspect dependencies, and add rollback guardrails.",
            "executive_summary": incident.executive_summary
            or f"{incident.title} affected {service}. The incident is under investigation with automated evidence collection.",
        }

