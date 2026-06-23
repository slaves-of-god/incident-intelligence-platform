# Final Showcase Guide

## Recruiter Pitch

Incident Intelligence Platform is an AI-assisted observability product that ingests logs, detects anomalies, correlates incidents, generates root-cause hypotheses, recommends remediation, and produces postmortem reports. It demonstrates full-stack engineering, system design, API security, testability, and production-thinking without overbuilding the demo.

## Demo Walkthrough

1. Start the stack with `docker compose up --build`.
2. Open the dashboard at `http://localhost:3000/dashboard`.
3. Click **Bootstrap demo data** to ingest sample logs, score anomalies, and correlate incidents.
4. Review health metrics, anomaly trend analytics, severity distribution, and service dependency graph.
5. Filter correlated incidents by text, severity, and status.
6. Open an incident detail page to show AI confidence, category, evidence summary, timeline, and remediation recommendations.
7. Generate markdown and PDF postmortem reports.

## System Design Story

```mermaid
sequenceDiagram
  participant Producer as Log Producer
  participant API as FastAPI
  participant DB as PostgreSQL
  participant Search as Elasticsearch
  participant AI as AI Facade
  participant UI as Next.js

  Producer->>API: POST /ingest/logs/batch
  API->>DB: Persist log events
  API->>Search: Index searchable logs
  UI->>API: POST /anomalies/analyze
  API->>DB: Score recent events
  UI->>API: POST /incidents/correlate
  API->>DB: Create incident + timeline
  UI->>API: GET /incidents/{id}
  API->>AI: Generate RCA metadata
  AI-->>API: Confidence, category, remediation
  API-->>UI: Incident detail
```

## What To Highlight In Interviews

- Clean backend layering: routers, schemas, services, repositories, domain models.
- AI layer is deterministic, explainable, and covered by tests.
- Security hardening includes role-protected read endpoints and explicit security review docs.
- Dashboard includes trend analytics, dependency graph, incident filtering, and timeline visualization.
- Tests cover backend unit logic, API integration flows, and frontend analytics helpers.
- Documentation clearly distinguishes demo-ready features from production next steps.

## Suggested Screenshots

- Dashboard top metrics and anomaly trend chart.
- Service dependency graph.
- Incident workbench filters.
- Incident detail AI confidence and recommendations.
- Markdown or PDF postmortem export.

Save screenshots in `screenshots/` before pushing if you want GitHub visitors to see the UI without running Docker.

## Verification Commands

```bash
cd backend
pytest

cd ../frontend
npm run test -- --run
npm run typecheck
```

## Repository Polish Checklist

- Keep the README concise and recruiter-oriented.
- Link the production, security, scalability, and showcase docs.
- Mention demo credentials only as local-only credentials.
- Avoid claiming real production deployment unless one exists.
- Keep future roadmap items separate from completed features.
