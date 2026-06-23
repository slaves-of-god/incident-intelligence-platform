# System Design

## Design Goals

- Correlate anomalous logs into actionable incidents.
- Keep the demo deterministic, explainable, and testable.
- Show realistic production seams without adding unnecessary distributed-system complexity.
- Provide a recruiter-friendly path from dashboard to incident detail to postmortem report.

## Component Diagram

```mermaid
flowchart TB
  Frontend["Next.js Frontend"] --> API["FastAPI API"]
  API --> Auth["JWT Role Authorization"]
  API --> Ingestion["Ingestion Service"]
  API --> Anomaly["Anomaly Detection Service"]
  API --> Incident["Incident Correlation Service"]
  API --> Reporting["Reporting Service"]
  Incident --> AI["AI Incident Facade"]
  Ingestion --> DB["PostgreSQL"]
  Ingestion --> ES["Elasticsearch"]
  Anomaly --> DB
  Incident --> DB
  Reporting --> DB
```

## Key Tradeoffs

- Synchronous workflows keep the demo easy to run; production would move ingestion, scoring, and correlation to workers.
- Deterministic AI outputs improve testability; production could swap the facade for an LLM-backed implementation.
- Static dependency graph hints show system thinking without introducing a full topology service.
- SQLite-compatible tests keep CI lightweight while Docker Compose documents the production-shaped stack.
