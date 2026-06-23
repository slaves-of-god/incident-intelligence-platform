from io import BytesIO

from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer
from sqlalchemy.orm import Session

from app.domain.models import Incident, Report
from app.services.ai import IncidentAiService


class ReportingService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.ai = IncidentAiService()

    def markdown(self, incident: Incident) -> str:
        generated = self.ai.generate(incident)
        recommendations = "\n".join(
            f"- {item}" for item in generated["remediation_recommendations"]
        )
        timeline = "\n".join(
            f"- {item.occurred_at.isoformat()} - {item.event_type}: {item.description}"
            for item in sorted(incident.timeline_items, key=lambda entry: entry.occurred_at)
        )
        return f"""# Postmortem: {incident.title}

## Executive Summary
{generated["executive_summary"]}

## Root-Cause Hypothesis
{generated["root_cause_hypothesis"]}

Confidence: {generated["confidence_score"]}
Category: {generated["category"]}
Evidence: {generated["evidence_summary"]}

## Suggested Remediation
{generated["suggested_remediation"]}

## Remediation Checklist
{recommendations}

## Timeline
{timeline or "- Timeline evidence pending."}

## Impact
Affected service: {incident.service.name}
Severity: {incident.severity.value}
Status: {incident.status.value}
"""

    def persist_markdown(self, incident: Incident) -> Report:
        content = self.markdown(incident)
        report = Report(incident_id=incident.id, format="markdown", content=content)
        self.db.add(report)
        self.db.commit()
        self.db.refresh(report)
        return report

    def pdf_bytes(self, incident: Incident) -> bytes:
        markdown = self.markdown(incident)
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=LETTER, title=f"Postmortem {incident.id}")
        styles = getSampleStyleSheet()
        story = []
        for line in markdown.splitlines():
            if line.startswith("# "):
                story.append(Paragraph(line[2:], styles["Title"]))
            elif line.startswith("## "):
                story.append(Spacer(1, 12))
                story.append(Paragraph(line[3:], styles["Heading2"]))
            elif line.strip():
                story.append(Paragraph(line, styles["BodyText"]))
        doc.build(story)
        return buffer.getvalue()
