# Execution Guide - Incident Intelligence Platform

This guide provides step-by-step instructions to set up, run, test, and ingest data into the **Incident Intelligence Platform**.

---

## 📋 Prerequisites

Before running the application, ensure you have the following installed on your machine:

- **Docker Desktop** (with Docker Compose v2+) – *Recommended*
- **Python 3.12+** (for manual backend execution and pytest)
- **Node.js 18+** & **npm 10+** (for manual frontend execution and vitest)
- **Git**

---

## 🚀 Execution Method 1: Docker Compose (Recommended)

Running via Docker Compose spins up the full stack including PostgreSQL, Redis, Elasticsearch, the FastAPI Backend, and the Next.js Frontend.

### Step 1: Clone the Repository
```bash
git clone https://github.com/sudeeksh02/incident-intelligence-platform.git
cd incident-intelligence-platform
```

### Step 2: Set Up Environment Variables
Copy the example environment file:
```bash
cp .env.example .env
```

### Step 3: Build & Start Services
Launch all containers using Docker Compose:
```bash
docker compose up --build
```
*To run in detached (background) mode, append `-d`:* `docker compose up --build -d`

### Step 4: Access the Applications
- **Frontend Dashboard**: [http://localhost:3000](http://localhost:3000)
- **Backend API Interactive Docs (Swagger)**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **Backend Health Check**: [http://localhost:8000/health](http://localhost:8000/health)

---

## 🛠️ Execution Method 2: Manual Local Development

If you prefer running backend and frontend services directly on your host machine:

### Backend Setup (FastAPI)

1. Open a terminal in the `backend/` directory:
   ```bash
   cd backend
   ```

2. Create and activate a Python virtual environment:
   ```bash
   python -m venv venv
   # On Windows (PowerShell):
   .\venv\Scripts\Activate.ps1
   # On Linux/macOS:
   source venv/bin/activate
   ```

3. Install backend dependencies:
   ```bash
   pip install -e .
   pip install -e .[dev]
   ```

4. Start the FastAPI server:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```
   *The backend server will run on [http://localhost:8000](http://localhost:8000).*

### Frontend Setup (Next.js)

1. Open a new terminal in the `frontend/` directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the Next.js development server:
   ```bash
   npm run dev
   ```
   *The frontend dashboard will run on [http://localhost:3000](http://localhost:3000).*

---

## 🔑 Demo Credentials

Use these credentials to authenticate on the Login page (`http://localhost:3000/login`):

| Role | Email | Password | Permissions |
| :--- | :--- | :--- | :--- |
| **Admin** | `admin@example.com` | `admin123` | Full access, status updates, system configuration |
| **Engineer** | `engineer@example.com` | `engineer123` | View incidents, analytics, export postmortem reports |

---

## 📊 Ingesting Demo Data & Triggering AI Analysis

### Option A: From the Dashboard UI (One-Click)
1. Open [http://localhost:3000/dashboard](http://localhost:3000/dashboard).
2. Click the **"Bootstrap Demo Data"** button in the header action bar.
3. This triggers automated generation of logs, calculates anomaly scores, correlates events into incidents, and builds root-cause hypotheses with remediation recommendations.

### Option B: Via API Endpoint
Send a `POST` request to the bootstrap endpoint:
```bash
curl -X POST http://localhost:8000/api/v1/demo/bootstrap
```

### Option C: Manual Log Ingestion
Send raw log entries to the ingestion API:
```bash
curl -X POST http://localhost:8000/api/v1/logs/ingest \
  -H "Content-Type: application/json" \
  -d '[
    {
      "timestamp": "2026-07-28T12:00:00Z",
      "service": "payment-service",
      "level": "ERROR",
      "message": "Connection timeout connecting to Database Cluster node-2",
      "metadata": {"error_code": 504, "latency_ms": 5002}
    }
  ]'
```

---

## 🧪 Running Test Suites & Quality Verification

### Backend Tests (pytest)
```bash
cd backend
pytest
```
*Executes all unit tests for AI root cause analysis, anomaly detection engines, postmortem report generators, and end-to-end integration workflows.*

### Frontend Unit Tests (vitest)
```bash
cd frontend
npm test
```

### Frontend Type Safety Check
```bash
cd frontend
npm run typecheck
```

### Frontend Production Build
```bash
cd frontend
npm run build
```

---

## 📄 Generating & Exporting Reports

1. Navigate to any incident detail page (e.g., `http://localhost:3000/incidents/INC-1001`).
2. Click **"Export Postmortem"**.
3. Select your desired format:
   - **Markdown (`.md`)**: Full markdown postmortem ready for GitHub or Notion.
   - **PDF (`.pdf`)**: Formatted executive report with incident summary, timelines, and action items.

---

## ❓ Troubleshooting & FAQs

- **Port Conflict (8000 or 3000 occupied)**: Update `PORT` environment variables in `.env` or stop conflicting local processes.
- **Data Persistence**: Docker Compose binds database storage to named volumes (`postgres_data`, `redis_data`, `es_data`). To reset data completely, run `docker compose down -v`.
