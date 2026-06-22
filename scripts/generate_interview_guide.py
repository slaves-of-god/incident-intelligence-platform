from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "pdf" / "Incident_Intelligence_Platform_Interview_Guide.pdf"


SECTIONS = [
    (
        "Problem Statement",
        "Modern engineering teams are flooded with logs, alerts, traces, and deploy events during outages. "
        "The hard work is not only detecting a failure, but grouping related symptoms, explaining likely causes, "
        "and turning response activity into a useful postmortem. This project builds that workflow end to end.",
    ),
    (
        "Business Value",
        "The platform reduces mean time to detect, investigate, and document incidents. It improves reliability "
        "reviews by preserving evidence, standardizing timelines, and giving executives a concise summary of impact.",
    ),
    (
        "Architecture",
        "The system uses a Next.js dashboard, a FastAPI service layer, PostgreSQL for durable records, Redis for "
        "short-lived coordination, and Elasticsearch for log search. Clean Architecture separates routers, services, "
        "repositories, and domain models so the business logic remains testable.",
    ),
    (
        "Design Decisions",
        "The backend uses repository and service layers to keep FastAPI thin. The anomaly detector is deterministic "
        "and explainable. The AI layer is a facade so a real provider can be introduced without changing API contracts.",
    ),
    (
        "Database Schema",
        "Core tables include User, Service, LogEvent, Incident, IncidentTimeline, Alert, and Report. Services own log "
        "events and incidents. Incidents own timeline evidence, alerts, and generated reports.",
    ),
    (
        "API Design",
        "The API exposes JWT authentication, ingestion endpoints, anomaly analysis, incident correlation, dashboard "
        "summaries, AI summaries, and markdown/PDF report exports. Pydantic models validate all public inputs.",
    ),
    (
        "Algorithms",
        "Anomaly scoring combines log severity weights, statistical deviation from the recent baseline, and domain "
        "keyword boosts. Incident clustering groups high-scoring events by service plus trace identifier or time window.",
    ),
    (
        "Security",
        "Security controls include password hashing, JWT bearer tokens, role checks for Admin and Engineer users, "
        "environment-based secrets, typed validation, and explicit rejection of invalid credentials.",
    ),
    (
        "Scalability",
        "The next scale step is moving ingestion to Kafka or Redis Streams, processing anomalies asynchronously, "
        "partitioning Elasticsearch indices by time, and caching dashboard aggregates.",
    ),
    (
        "Testing",
        "The suite includes integration tests for authentication and unit tests for anomaly scoring and reporting. "
        "The design supports more tests because services can be exercised independently from routers.",
    ),
    (
        "Tradeoffs",
        "The statistical engine is cheap and explainable, but less powerful than a trained model. The local AI facade "
        "is deterministic for demos and tests, but production should connect it to a governed LLM service.",
    ),
    (
        "Future Work",
        "Add OpenTelemetry trace ingestion, background workers, SLO burn-rate alerts, PagerDuty/Jira integrations, "
        "LLM provider selection, audit logs, and multi-tenant service ownership.",
    ),
]

QA = [
    ("Why did you use Clean Architecture?", "To isolate business logic from frameworks and make the platform easier to test and evolve."),
    ("How are incidents correlated?", "High-anomaly logs are grouped by service and trace or time-window proximity, then summarized into an incident."),
    ("How would you productionize the AI layer?", "Use a provider adapter, prompt/version tracking, redaction, evaluation datasets, and human approval for remediation."),
    ("How does the dashboard stay fast?", "Precompute service health, cache aggregates in Redis, and query Elasticsearch for filtered log search."),
    ("What is the biggest risk?", "False positives. The mitigation is feedback loops, tuning thresholds, and adding deployment and metric context."),
]

RESUME_BULLETS = [
    "Built a full-stack AI observability platform with FastAPI, Next.js, PostgreSQL, Redis, and Elasticsearch.",
    "Implemented deterministic anomaly scoring, incident clustering, timeline generation, and postmortem exports.",
    "Designed clean architecture with repository pattern, service layer, dependency injection, tests, Docker, and CI.",
]


def add_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#64748b"))
    canvas.drawString(inch, 0.45 * inch, "Incident Intelligence Platform Interview Guide")
    canvas.drawRightString(7.5 * inch, 0.45 * inch, f"Page {doc.page}")
    canvas.restoreState()


def build_pdf() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="SectionTitle", parent=styles["Heading1"], textColor=colors.HexColor("#0f766e"), spaceBefore=14))
    styles.add(ParagraphStyle(name="Body", parent=styles["BodyText"], leading=15, spaceAfter=8))
    styles.add(ParagraphStyle(name="Small", parent=styles["BodyText"], fontSize=9, leading=12))

    doc = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=LETTER,
        rightMargin=0.75 * inch,
        leftMargin=0.75 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch,
        title="Incident Intelligence Platform Interview Guide",
    )
    story = [
        Paragraph("Incident Intelligence Platform", styles["Title"]),
        Paragraph("Interview Guide", styles["Heading2"]),
        Paragraph(
            "A production-quality portfolio project for AI-powered observability, incident response, and automated postmortems.",
            styles["Body"],
        ),
        Spacer(1, 12),
    ]
    for title, body in SECTIONS:
        story.append(Paragraph(title, styles["SectionTitle"]))
        story.append(Paragraph(body, styles["Body"]))

    story.append(PageBreak())
    story.append(Paragraph("Interview Questions and Answers", styles["SectionTitle"]))
    table_data = [[Paragraph("Question", styles["Small"]), Paragraph("Strong Answer", styles["Small"])]] + [
        [Paragraph(q, styles["Small"]), Paragraph(a, styles["Small"])] for q, a in QA
    ]
    table = Table(table_data, colWidths=[2.3 * inch, 4.2 * inch], repeatRows=1)
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0f766e")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#cbd5e1")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    story.append(table)

    story.append(Paragraph("Resume Bullet Points", styles["SectionTitle"]))
    for bullet in RESUME_BULLETS:
        story.append(Paragraph(f"- {bullet}", styles["Body"]))

    story.append(Paragraph("Real-World Impact", styles["SectionTitle"]))
    story.append(
        Paragraph(
            "In a real organization, this platform can reduce incident fatigue, improve knowledge capture, and create a shared source of truth for reliability decisions.",
            styles["Body"],
        )
    )
    doc.build(story, onFirstPage=add_footer, onLaterPages=add_footer)


if __name__ == "__main__":
    build_pdf()
    print(OUTPUT)
