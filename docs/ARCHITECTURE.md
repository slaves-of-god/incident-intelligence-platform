# Architecture

## System Context

```mermaid
flowchart LR
  Engineers["Engineers and Admins"] --> Web["Next.js Dashboard"]
  Web --> API["FastAPI API"]
  Producers["Apps, Jobs, Infra"] --> Ingest["Log Ingestion API"]
  Ingest --> API
  API --> Postgres["PostgreSQL"]
  API --> Redis["Redis"]
  API --> Elastic["Elasticsearch"]
  API --> AI["AI Analysis Layer"]
  AI --> Reports["Markdown and PDF Reports"]
```

## Clean Architecture

```mermaid
flowchart TB
  API["API Routers"] --> Services["Service Layer"]
  Services --> Repositories["Repository Interfaces and SQLAlchemy Implementations"]
  Repositories --> Domain["Domain Models"]
  Repositories --> DataStores["PostgreSQL, Elasticsearch, Redis"]
  Services --> AI["AI Facade"]
  Services --> Reports["Report Generator"]
```

The backend keeps framework code at the edge. Routers validate requests and delegate orchestration to services. Services contain anomaly detection, incident correlation, AI synthesis, and reporting rules. Repositories isolate persistence concerns.

## Key Flows

1. Logs arrive through single, batch, or simulated stream endpoints.
2. Events are persisted to PostgreSQL and indexed in Elasticsearch.
3. The anomaly engine scores events with severity weights, z-score style deviation, and keyword boosts.
4. The incident engine clusters anomalous events by service and trace or time window.
5. The AI facade generates root-cause hypotheses, confidence scores, categories, remediation checklists, evidence summaries, and executive summaries.
6. Reports are exported as markdown or PDF.

## Dashboard Intelligence

The frontend layers recruiter-visible operational views on top of the API payload:

- Service dependency graph for blast-radius discussion.
- Incident trend analytics for anomaly and error-volume review.
- Search, severity, and status filters for triage workflows.
- Incident timeline visualization for interview storytelling.
