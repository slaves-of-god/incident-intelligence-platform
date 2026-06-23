# Scalability Review

## Current Design

The platform uses FastAPI for ingestion and incident APIs, PostgreSQL for durable relational data, Elasticsearch for search-oriented log indexing, Redis as an infrastructure dependency, and Next.js for the dashboard. The design is appropriate for a portfolio system and demonstrates the right extension points for production scale.

```mermaid
flowchart TB
  Producers["Services / Jobs / Infra"] --> Ingest["Ingestion API"]
  Ingest --> Queue["Future Queue Buffer"]
  Queue --> Scoring["Anomaly Workers"]
  Scoring --> Correlation["Incident Correlation"]
  Correlation --> DB["PostgreSQL"]
  Correlation --> Search["Elasticsearch"]
  UI["Next.js Dashboard"] --> API["FastAPI Read APIs"]
  API --> DB
  API --> Search
```

## Scalability Strengths

- Ingestion accepts single, batch, and simulated stream events.
- Incident correlation is isolated in a service class, making it easy to move to workers later.
- Search indexing is abstracted behind infrastructure code.
- Dashboard summary response is compact and typed.
- AI analysis is deterministic and local, avoiding external latency in the demo path.

## Bottlenecks

| Area | Bottleneck | Production Direction |
| --- | --- | --- |
| Ingestion | Synchronous scoring/indexing path | Add Redis Streams, Kafka, or Celery workers |
| Correlation | In-process clustering over recent logs | Partition by service and time window |
| Dashboard | Recomputes summary from recent rows | Add cached materialized summaries |
| Database | No migrations or partitioning | Add Alembic and time-based partitions for logs |
| Search | Single Elasticsearch service in Compose | Add managed cluster, index lifecycle policies, and aliases |

## Scaling Roadmap

1. Add asynchronous ingestion buffer for burst handling.
2. Move anomaly scoring and correlation into background workers.
3. Cache dashboard summaries with short TTLs.
4. Add database indexes and retention policies for log-heavy tables.
5. Introduce Elasticsearch index lifecycle management for old logs.
6. Add horizontal API replicas behind a load balancer.

## Interview Talking Point

The project intentionally keeps the demo synchronous and understandable while preserving clean seams for queue-backed ingestion, worker-based scoring, cached read models, and managed search infrastructure.
