# Security Review

## Scope

Reviewed authentication, authorization, secrets, API exposure, dependency posture, data handling, and frontend/backend trust boundaries.

## Findings

| Severity | Finding | Status | Recommendation |
| --- | --- | --- | --- |
| High | Incident read and dashboard endpoints were public | Fixed | Endpoints now require Admin or Engineer JWT roles |
| High | Demo credentials exist in documentation and fallback config | Accepted for demo | Keep only for local demos; disable seeded users in production |
| Medium | Default `SECRET_KEY` is unsafe for production | Documented | Require a strong secret through deployment configuration |
| Medium | No rate limiting on auth or ingestion endpoints | Open | Add API gateway or middleware rate limits |
| Medium | Startup database creation bypasses migrations | Open | Add Alembic and migration checks in CI |
| Low | npm audit reports transitive vulnerabilities | Open | Review with `npm audit`, upgrade safe packages, avoid forced breaking upgrades without regression testing |

## Authorization Model

```mermaid
sequenceDiagram
  participant U as User
  participant UI as Next.js UI
  participant API as FastAPI
  participant Auth as Auth Dependency
  participant DB as Database

  U->>UI: Open dashboard
  UI->>API: POST /auth/login
  API-->>UI: JWT access token
  UI->>API: GET /dashboard/summary + Bearer token
  API->>Auth: Validate token and role
  Auth-->>API: Admin or Engineer
  API->>DB: Read incident summary
  API-->>UI: Dashboard payload
```

## Positive Security Signals

- Passwords are hashed with Passlib instead of stored as plaintext.
- Role checks are centralized through FastAPI dependencies.
- Ingestion, anomaly analysis, incident mutation, reports, and dashboard reads are authenticated.
- Frontend demo credentials are explicitly labeled as local development only.

## Production Hardening Checklist

- Rotate `SECRET_KEY` and store it in a managed secret store.
- Disable seeded demo users outside local and CI environments.
- Add rate limits for login, ingestion, and report generation.
- Add request body size limits for batch ingestion.
- Add security headers at the edge: HSTS, CSP, frame protections, and referrer policy.
- Add dependency scanning gates to CI once current transitive findings are triaged.
