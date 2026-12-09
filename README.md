# DevOps Engineer Assessment

Starter implementation for the DevOps Engineer Candidate Assessment.

## Phase 1: Application and containerization

### Prerequisites
- Python 3.12+
- Docker Desktop with Docker Compose
- Git

### Run locally with Python
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8080
```

Open:
- http://localhost:8080/
- http://localhost:8080/health
- http://localhost:8080/metrics

Run tests:
```powershell
python -m pytest -q
```

### Run with Docker Compose
```powershell
docker compose up --build -d
docker compose ps
docker compose logs -f app
```

Stop:
```powershell
docker compose down
```

## Remaining assessment work
CI/CD, Terraform/AWS EC2, Kubernetes, full observability stack, Linux health automation,
architecture diagram, cost estimate, and final evidence will be added in subsequent phases.

## AI assistance
AI assistance is used for scaffolding and explanations. All commands, configuration, and
deployment behavior will be tested and reviewed by the candidate before submission.
