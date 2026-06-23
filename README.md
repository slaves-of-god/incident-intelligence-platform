# Incident Intelligence Platform

![CI](https://github.com/slaves-of-god/incident-intelligence-platform/actions/workflows/ci.yml/badge.svg)
![Backend](https://img.shields.io/badge/backend-FastAPI-009688)
![Frontend](https://img.shields.io/badge/frontend-Next.js-black)
![AI](https://img.shields.io/badge/AI-root_cause_analysis-blueviolet)

An AI-powered observability platform for ingesting logs, detecting anomalies, correlating incidents, generating root-cause hypotheses, and producing postmortem reports.

## Stack

- Frontend: Next.js 15, TypeScript, Tailwind CSS, shadcn/ui-style components, Recharts
- Backend: FastAPI, Python 3.12, Pydantic, SQLAlchemy
- Data stores: PostgreSQL, Redis, Elasticsearch
- Infrastructure: Docker, Docker Compose, GitHub Actions

## Quick Start

```bash
cp .env.example .env
docker compose up --build
```

Frontend: http://localhost:3000

Backend API: http://localhost:8000/docs

## Core Features

- JWT authentication with Admin and Engineer roles
- REST, batch, and simulated streaming log ingestion
- Statistical anomaly detection with service-level health scoring
- Incident correlation with causal-chain evidence and timeline visualization
- Dashboard with service dependency graph, trend analytics, severity distribution, filtering, and service health
- AI-assisted root-cause analysis with confidence scoring, categorization, remediation recommendations, markdown, and PDF reports
- Dockerized PostgreSQL, Redis, Elasticsearch, FastAPI, and Next.js services
- CI workflow for linting, tests, type checks, and builds

## Demo Walkthrough

1. Start the stack with `docker compose up --build`.
2. Open `http://localhost:3000/dashboard`.
3. Use **Bootstrap demo data** to seed logs, anomaly scores, and incidents.
4. Open a correlated incident to review AI confidence, category, evidence, timeline, and remediation.
5. Export markdown or PDF postmortem reports.

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [System Design](docs/SYSTEM_DESIGN.md)
- [API Documentation](docs/API.md)
- [Database Design](docs/DATABASE.md)
- [Setup Guide](docs/SETUP.md)
- [Deployment Guide](docs/DEPLOYMENT.md)
- [Folder Structure](docs/FOLDER_STRUCTURE.md)
- [Interview Notes](docs/INTERVIEW_NOTES.md)
- [Production Readiness Report](PRODUCTION_READINESS_REPORT.md)
- [Security Review](SECURITY_REVIEW.md)
- [Scalability Review](SCALABILITY_REVIEW.md)
- [Final Showcase Guide](FINAL_SHOWCASE_GUIDE.md)

## Demo Accounts

- Admin: `admin@example.com` / `admin123`
- Engineer: `engineer@example.com` / `engineer123`

Use the demo credentials only for local development.
