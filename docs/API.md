# API Documentation

Interactive OpenAPI documentation is available at `/docs` when the backend is running.

## Authentication

- `POST /api/v1/auth/login` returns a JWT bearer token.
- `GET /api/v1/auth/me` returns the authenticated user profile.

## Ingestion

- `POST /api/v1/ingest/logs` accepts one log event.
- `POST /api/v1/ingest/logs/batch` accepts up to 1000 log events.
- `POST /api/v1/ingest/logs/simulate-stream` generates synthetic logs for demo ingestion.

## Anomalies

- `POST /api/v1/anomalies/analyze` scores recent logs and returns service-level anomaly metrics plus trend buckets.

## Incidents

- `POST /api/v1/incidents/correlate` clusters anomalous logs into incidents.
- `GET /api/v1/incidents` lists recent incidents.
- `GET /api/v1/incidents/{incident_id}` returns timeline, RCA, remediation, summary, confidence score, category, evidence summary, and remediation checklist.
- `PATCH /api/v1/incidents/{incident_id}/status` updates an incident lifecycle state.
- `GET /api/v1/dashboard/summary` powers the dashboard.

## Reports

- `POST /api/v1/incidents/{incident_id}/ai-summary`
- `POST /api/v1/incidents/{incident_id}/reports/markdown`
- `GET /api/v1/incidents/{incident_id}/reports/pdf`
