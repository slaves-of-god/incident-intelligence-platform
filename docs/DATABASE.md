# Database Design

## ER Diagram

```mermaid
erDiagram
  User {
    uuid id PK
    string email
    string full_name
    enum role
    string password_hash
    datetime created_at
  }
  Service {
    uuid id PK
    string name
    string owner_team
    int tier
    float health_score
  }
  LogEvent {
    uuid id PK
    uuid service_id FK
    datetime timestamp
    string level
    text message
    string trace_id
    string span_id
    json attributes
    float anomaly_score
  }
  Incident {
    uuid id PK
    uuid service_id FK
    string title
    enum severity
    enum status
    datetime started_at
    datetime resolved_at
    text root_cause_hypothesis
    text remediation
    text executive_summary
  }
  IncidentTimeline {
    uuid id PK
    uuid incident_id FK
    datetime occurred_at
    string event_type
    text description
    json evidence
  }
  Alert {
    uuid id PK
    uuid incident_id FK
    string name
    enum severity
    datetime fired_at
    json payload
  }
  Report {
    uuid id PK
    uuid incident_id FK
    string format
    text content
    datetime created_at
  }

  Service ||--o{ LogEvent : emits
  Service ||--o{ Incident : affects
  Incident ||--o{ IncidentTimeline : contains
  Incident ||--o{ Alert : triggers
  Incident ||--o{ Report : produces
```

PostgreSQL stores durable operational records. Elasticsearch provides log search and filtering. Redis is reserved for streaming buffers, rate limits, background queue coordination, and short-lived dashboard caches.

