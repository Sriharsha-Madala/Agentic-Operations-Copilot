# Agentic Enterprise Operations Copilot

Early-stage LLM engineering portfolio project. Version 0.0.1 implements structured LLM intent classification via FastAPI. RAG, SQL, LangGraph, frontend and MCP are planned, not implemented. Sample documents are synthetic and not yet indexed.

## Run locally (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
Copy-Item .env.example .env
# Edit .env and add your API key
.\.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --reload
```

Open http://localhost:8000/docs and test POST /chat with `{"query":"Which service has the most incidents?"}`. The expected intent is DATABASE; no database query is executed yet.

## Docker

With .env configured, run `docker compose up --build`.

## Kubernetes (Minikube, optional)

```powershell
minikube start
docker build -t enterprise-copilot:0.0.1 ./backend
minikube image load enterprise-copilot:0.0.1
kubectl create secret generic copilot-secrets --from-env-file=.env
kubectl apply -f k8s/backend.yaml
kubectl port-forward service/backend 8000:8000
```

## Tests

```powershell
.\.venv\Scripts\python.exe -m pip install pytest httpx
$env:PYTHONPATH = "backend"
.\.venv\Scripts\python.exe -m pytest tests
```

## Roadmap

- v0.1: semantic RAG, PostgreSQL, read-only SQL agent, LangGraph, Streamlit, persistent deployment.
- v1.0: hybrid retrieval, analytics, configuration generation, MCP, React, CI/CD and evaluation.

Never commit .env or API keys. This starter is not production-ready.
