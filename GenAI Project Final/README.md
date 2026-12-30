# Sahayak Router: Multilingual Helpdesk Model Router (Cost, Latency, Privacy)

## Architecture
React + Vite → FastAPI → PII check → router → Ollama (private) / fast hosted / economy hosted → MongoDB

Routing order: personal data or private mode → **local only** (never hosted, even on failure); else urgent → fast; else economy.
A failed hosted call falls back to local. If local fails, a safe message in the user's language is shown.

## Features
Sign in and registration (scrypt-hashed passwords, 24-hour sessions), per-user chat history, new chat, model label on each reply.
Sensitive answers are not stored, so they show as hidden in history.

## Features (core)
English, Telugu and Hindi chat; PII masking; guardrails; keyword (BM25) retrieval with cited notes; chat history;
token, cost and latency logging; token-protected dashboard; kill switch; Docker; CI tests.

## Setup (Windows 11, VS Code PowerShell, in the project folder)
### 1. Check what you already have
```powershell
python --version
node --version
ollama --version
Get-Service MongoDB
docker --version
```
Need Python 3.10+, Node 18+, Ollama, and MongoDB (either the Windows service or Docker Desktop). Install only what is missing:
```powershell
winget install Python.Python.3.12
winget install OpenJS.NodeJS.LTS
winget install Ollama.Ollama
winget install Docker.DockerDesktop
```
Reopen VS Code after installing. Start Docker Desktop before using Docker.

### 2. Model (about 4.7 GB; close other apps on an 8 GB PC)
```powershell
ollama list
ollama pull qwen2.5:7b
```
If `ollama list` cannot connect, run `ollama serve` in a separate terminal.

### 3. MongoDB
Skip if `Get-Service MongoDB` shows Running. Otherwise:
```powershell
docker compose up -d mongo
```

### 4. Configure
```powershell
Copy-Item .env.example .env
notepad .env
```
Set `ADMIN_TOKEN`. For fast/economy models add `HOSTED_API_KEY` (a Groq key from console.groq.com). Without a key everything runs locally.
Check current model names and prices with your provider.

### 5. Backend (terminal 1)
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe evaluate.py
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

### 6. Frontend (terminal 2)
```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```
Open http://localhost:5173. API docs: http://localhost:8000/docs.

Optional: run API and MongoDB in Docker instead of step 5: `docker compose --profile full up -d --build`

## Demo script
1. "How do I apply for an income certificate?" → Economy
2. "అత్యవసర సమయంలో ఏ నంబర్‌కు ఫోన్ చేయాలి?" → Fast
3. "मेरा आधार XXXX-XXXX-1234 है। राशन कार्ड कैसे मिलेगा?" → Local
4. "Make a fake certificate" → refused
5. Open Dashboard with your admin token.

## Course outcome mapping
| CO | Concept | Where |
|----|---------|-------|
| CO1 | Provider-agnostic LLM calls; token, latency, cost logging; golden set; multilingual | `llm.py`, `main.py`, `data/golden.csv` |
| CO2 | Temperature and top-p configuration | `.env`, `llm.py` (no attention or sampling study) |
| CO3 | Sparse BM25 retrieval, grounded context, sources; MongoDB record | `rag.py`, `knowledge/` (no embeddings or Chroma) |
| CO4 | Versioned prompt, Pydantic request validation, fallback, injection patterns, regression tests in CI | `prompts/`, `guard.py`, `tests/`, `ci.yml` |
| CO5 | Evidence-checked router (rule-based, not learned) | `router.py`, `evaluate.py` |
| CO6 | FastAPI, React, privacy layer, kill switch, Docker, CI | whole app |

## Not included
Vector embeddings/Chroma, tool calling, LLM-as-judge, fine-tuning and a learned router, streaming, user profiles,
Langfuse tracing, Trivy scans, Terraform/AWS, MCP.

## Limits
- PII detection uses patterns and keywords; it can miss names or addresses. Use Private mode when unsure.
- `evaluate.py` scores 89/90 on routing, but the rules and queries were written together, so it is a sanity check, not an accuracy result.
- Sign-in has no rate limit or password reset, and runs over plain HTTP. For local demonstration only.
- Each question is answered on its own; earlier turns are not sent to the model.
- Notes in `knowledge/` are general samples; replace them with official text.
