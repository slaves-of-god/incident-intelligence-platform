# Setup Guide

## Prerequisites

- Docker Desktop
- Python 3.12
- Node.js 22

## Local Docker

```bash
cp .env.example .env
docker compose up --build
```

## Backend Development

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install ".[dev]"
uvicorn app.main:app --reload
```

## Frontend Development

```bash
cd frontend
npm install
npm run dev
```

## Demo Workflow

1. Login as `admin@example.com` with `admin123`.
2. Simulate log ingestion through `/api/v1/ingest/logs/simulate-stream`.
3. Run `/api/v1/anomalies/analyze`.
4. Run `/api/v1/incidents/correlate`.
5. Open `/dashboard`.

