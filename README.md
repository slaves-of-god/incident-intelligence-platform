# Incident Intelligence Platform

![CI](https://github.com/sudeeksh02/incident-intelligence-platform/actions/workflows/ci.yml/badge.svg)
![Backend](https://img.shields.io/badge/backend-FastAPI-009688)
![Frontend](https://img.shields.io/badge/frontend-Next.js-black)
![AI](https://img.shields.io/badge/AI-root_cause_analysis-blueviolet)

An AI-powered observability platform for ingesting logs, detecting anomalies, correlating incidents, generating root-cause hypotheses, and producing postmortem reports.

---

## 📌 Executive Reports & Instructions

- 🚀 **[Execution & Setup Guide](EXECUTION_GUIDE.md)**: Detailed step-by-step instructions on running via Docker Compose, running tests, manual setup, and demo data ingestion.
- 📊 **[Final Project Report](FINAL_PROJECT_REPORT.md)**: Comprehensive architectural review, test verification results, features, security, and scalability assessment.

---

## Stack

- **Frontend**: Next.js 15 (App Router), TypeScript, Tailwind CSS, shadcn/ui components, Recharts
- **Backend**: FastAPI, Python 3.12, Pydantic v2, SQLAlchemy 2.0
- **Data stores**: PostgreSQL 16, Redis 7, Elasticsearch 8
- **Infrastructure**: Docker, Docker Compose, GitHub Actions CI/CD

---

## Quick Start

```bash
# Clone the repository
git clone https://github.com/sudeeksh02/incident-intelligence-platform.git
cd incident-intelligence-platform

# Copy environment template & start services
cp .env.example .env
docker compose up --build
```

- **Frontend Dashboard**: [http://localhost:3000](http://localhost:3000)
- **Backend API Docs (Swagger)**: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## Core Features

- **RBAC Authentication**: JWT authentication supporting Admin and Engineer roles.
- **Multi-Source Log Ingestion**: Ingest log events via REST API, batch endpoints, and simulated streaming.
- **Statistical Anomaly Detection**: Automatic anomaly scoring and service health index computation.
- **Incident Correlation Engine**: Dynamic causal graph generation grouping related anomalies into unified incidents.
- **Interactive Operations Dashboard**: Real-time service dependency visualizer, trend analytics, and severity filtering.
- **AI-Assisted Root-Cause Postmortems**: Automated root-cause hypothesis generation, remediation guidance, and Markdown / ReportLab PDF postmortem exports.
- **Dockerized Architecture**: Pre-configured Docker Compose stack with PostgreSQL, Redis, Elasticsearch, FastAPI, and Next.js.
- **CI/CD Pipeline**: GitHub Actions workflow running pytest, vitest, TypeScript checks, and build validation.

---

## Demo Walkthrough

1. Start the stack with `docker compose up --build`.
2. Open `http://localhost:3000/dashboard`.
3. Click **"Bootstrap demo data"** to seed logs, anomaly scores, and correlated incidents.
4. Open an incident to review AI confidence scores, category, causal evidence chain, and remediation.
5. Export Markdown or PDF postmortem reports.

---

## Documentation

- 🚀 **[Execution Guide](EXECUTION_GUIDE.md)**
- 📊 **[Final Project Report](FINAL_PROJECT_REPORT.md)**
- [Architecture Overview](docs/ARCHITECTURE.md)
- [System Design](docs/SYSTEM_DESIGN.md)
- [API Documentation](docs/API.md)
- [Database Schema](docs/DATABASE.md)
- [Setup Guide](docs/SETUP.md)
- [Deployment Guide](docs/DEPLOYMENT.md)
- [Folder Structure](docs/FOLDER_STRUCTURE.md)
- [Production Readiness Report](PRODUCTION_READINESS_REPORT.md)
- [Security Review](SECURITY_REVIEW.md)
- [Scalability Review](SCALABILITY_REVIEW.md)
- [Final Showcase Guide](FINAL_SHOWCASE_GUIDE.md)

---

## Demo Accounts

| Role | Email | Password |
| :--- | :--- | :--- |
| **Admin** | `admin@example.com` | `admin123` |
| **Engineer** | `engineer@example.com` | `engineer123` |

*Note: Use demo credentials for local development only.*
