# Interview Preparation Notes

## How To Explain The Project

This platform reduces incident response time by turning raw logs into correlated incidents, likely root causes, remediation suggestions, and postmortem reports. It demonstrates full-stack engineering, backend architecture, observability domain knowledge, and production delivery practices.

## Design Decisions

- Clean Architecture keeps business logic independent from FastAPI.
- Repository Pattern makes persistence testable and swappable.
- Statistical anomaly detection is explainable and deterministic.
- The AI layer is wrapped behind a service facade so a real LLM provider can be added without changing API contracts.
- Docker Compose gives a reproducible local environment.

## Common Questions

**Why not only use an LLM?** Deterministic anomaly scoring and clustering create grounded evidence before summary generation.

**How would this scale?** Move ingestion to Kafka or Redis Streams, process anomalies asynchronously, shard Elasticsearch by time, and cache dashboard aggregates.

**How is security handled?** JWT auth, role checks, input validation, secret-based configuration, and no demo credentials in production.

**What are the tradeoffs?** Statistical scoring is explainable and cheap, but misses nuanced semantic failures. A hybrid ML/LLM pipeline would improve precision over time.

