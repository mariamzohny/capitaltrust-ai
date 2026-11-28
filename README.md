<div align="center">

# CapitalTrust AI

### An Agentic Financial Intelligence Platform

**From historical market data to evidence-grounded, human-reviewed financial reports.**

**Next.js · TypeScript · Python · FastAPI · LangGraph · LangChain · RAG · MCP**

[Explore Features](#features) · [System Architecture](#system-architecture) · [Getting Started](#getting-started) · [Deployment](#deployment)

</div>

---

## Overview

**CapitalTrust AI** is a full-stack financial intelligence prototype that combines an interactive market dashboard with a **real Python multi-agent analysis engine**.

Instead of trusting a single LLM response, the system uses an **Evaluator–Optimizer workflow**: an **Analyst Agent** builds a report from supplied evidence, a **Reviewer Agent** checks it, and unsuccessful drafts are returned for revision. Approved drafts can proceed to a **Human-in-the-Loop (HITL)** approval step before entering a final workflow state.

The project focuses on the Egyptian financial context, using **historical Egyptian Exchange (EGX) records**, **provided Central Bank of Egypt (CBE) reference material**, and an **MCP exchange-rate tool with explicitly mocked data**.

> **Project status:** The dashboard runs locally and can be deployed to Vercel as a historical-data demo. The full Analyst–Reviewer workflow has also been exercised locally through the FastAPI-connected website, reaching `PENDING_HUMAN_APPROVAL`. The Python backend must be hosted separately for live AI features on a public deployment.

## Features

| Feature | Implementation |
| --- | --- |
| **Financial Dashboard** | Interactive market KPIs, historical performance charts and market summaries |
| **Market Intelligence** | Browse eight EGX tickers over three sample trading dates, search securities and export CSV data |
| **AI Agent Studio** | Trigger a real LangGraph run, inspect reviewer feedback and monitor workflow state when the backend is connected |
| **Analyst Agent** | Synthesizes retrieved policy context, EGX statistics and tool responses into a structured report |
| **Reviewer Agent** | Evaluates the draft using structured Pydantic output and requests revisions when needed |
| **RAG Knowledge Base** | LangChain, Hugging Face embeddings and ChromaDB for retrieval over provided CBE material |
| **MCP Integration** | Custom Python MCP server offering a mock USD/EGP exchange-rate tool |
| **HITL & Persistence** | LangGraph `interrupt()` and SQLite checkpoints for thread-based approval and resumption |
| **Observability** | Langfuse tracing for RAG retrieval operations |
| **Secure API Boundary** | Next.js server-side proxy to an API-token-protected FastAPI service; secrets stay out of client code |

## System Architecture

```mermaid
flowchart TD
    U[User / Browser] --> UI[Next.js Dashboard & Agent Studio]
    UI -->|Historical sample| M[Market Data API]
    UI -->|Protected workflow requests| P[Next.js API Proxy]
    P -->|API token| API[Python FastAPI]
    API --> LG[LangGraph Workflow]
    LG --> A[Analyst Agent]
    A --> RAG[RAG · CBE Reference Material]
    RAG --> C[(ChromaDB)]
    A --> EGX[EGX CSV Analytics]
    A --> MCP[MCP Mock FX Tool]
    A --> D[Financial Report Draft]
    D --> R[Reviewer Agent]
    R --> Q{Approved?}
    Q -->|No · revision available| A
    Q -->|No · limit reached| X[Rejected by Reviewer]
    Q -->|Yes| H[Human Approval Gate]
    H -->|Publish| PUB[Published Workflow State]
    H -->|Reject| REJ[Rejected by Human]
    LG <-->|Checkpoints| S[(SQLite)]
    RAG -.->|Retrieval traces| L[Langfuse]
```

**Review does not equal publication.** Automated approval only allows a draft to enter the human-approval stage. `PUBLISHED` is an internal workflow status, not automatic distribution to external clients.

## Tech Stack

| Layer | Technologies |
| --- | --- |
| **Frontend** | Next.js 15, React 19, TypeScript, Recharts, Lucide Icons |
| **Backend API** | Python 3.12, FastAPI, Uvicorn, Pydantic |
| **AI Orchestration** | LangGraph, LangChain, Groq (`openai/gpt-oss-20b`) |
| **Retrieval** | ChromaDB, Hugging Face Sentence Transformers, LangChain text splitters |
| **Tools & Data** | Model Context Protocol (MCP), Pandas, historical EGX CSV |
| **Tracing & State** | Langfuse, SQLite checkpointing |
| **Web Deployment** | Vercel (Next.js frontend); separately hosted persistent Python service for AI |

## Repository Structure

```text
capitaltrust-ai/
├── web/                         # Next.js website (Vercel root directory)
│   ├── app/
│   │   ├── api/                 # Health, market and workflow proxy routes
│   │   ├── globals.css
│   │   ├── layout.tsx
│   │   └── page.tsx
│   ├── lib/                     # Market data, backend proxy and access checks
│   ├── public/
│   ├── .env.example
│   └── package.json
├── backend/
│   ├── main.py                  # Protected FastAPI adapter
│   ├── requirements.txt
│   └── .env.example
├── engine/
│   └── deliverables/
│       ├── src/                  # Analyst, Reviewer, LangGraph, RAG and MCP
│       ├── data/                 # Historical EGX CSV and provided CBE material
│       ├── schemas/              # A2A message schema
│       └── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

### Requirements

- **Node.js 20+** and npm for the website
- **Python 3.12** for the AI backend
- A **Groq API key** for real model execution
- Optional **Langfuse credentials** for retrieval tracing

### 1. Run the website

From the repository root:

```powershell
cd web
npm install
npm run dev
```

Open **http://localhost:3000**. The public-facing dashboard, historical market charts, ticker search and CSV export work **without connecting the Python backend**.

> Run only one `npm run dev` instance per project directory. A second instance can conflict with the first over Next.js's `.next` files.

### 2. Configure the Python backend

Open another terminal **at the repository root**:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
```

Create `backend/.env` from `backend/.env.example`, and populate it with your **own private values**:

```dotenv
CAPITALTRUST_API_TOKEN=replace-with-a-long-random-private-token
GROQ_API_KEY=your-groq-api-key
LANGFUSE_PUBLIC_KEY=your-langfuse-public-key
LANGFUSE_SECRET_KEY=your-langfuse-secret-key
LANGFUSE_BASE_URL=https://cloud.langfuse.com
CAPITALTRUST_DB_PATH=./capitaltrust.sqlite
```

Run the API:

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8001
```

Verify that **http://127.0.0.1:8001/health** returns a response with `"status": "up"`.

### 3. Connect the website to the AI engine

Create `web/.env.local`:

```dotenv
BACKEND_URL=http://127.0.0.1:8001
BACKEND_API_TOKEN=the-same-private-token-as-CAPITALTRUST_API_TOKEN
STUDIO_ACCESS_CODE=choose-a-separate-private-code-at-least-12-characters
```

Restart the website's **existing** development process, refresh the browser and open **AI Agent Studio**. Enter your Studio access code and choose **Run real analysis**.

Possible results include `REJECTED_BY_REVIEWER` and `PENDING_HUMAN_APPROVAL`. If the reviewer approves a draft, a human can resume the pending workflow with a publish or reject decision.

**Security:** Never commit `.env`, `.env.local`, API keys, virtual environments, SQLite databases or local ChromaDB files. The Studio code is a **prototype access gate**, not production authentication or role-based authorization.

## API Overview

| Endpoint | Purpose |
| --- | --- |
| `GET /api/health` | Website status and whether a backend URL is configured |
| `GET /api/market` | Historical EGX market sample used by the dashboard |
| `POST /api/workflow/start` | Start a protected AI workflow run |
| `GET /api/workflow/status?thread_id=...` | Retrieve saved workflow status |
| `POST /api/workflow/decision` | Submit a human workflow decision |
| `GET /health` *(Python API)* | Check that the FastAPI process is running |

> `backendConfigured: true` means the site has an API URL configured. It does **not** by itself prove the backend is reachable or that an AI run succeeded.

## Local Validation

The project has demonstrated the following during development:

- The website rendered its dashboard and historical EGX charts locally.
- Node.js successfully reached the Python API's `/health` endpoint.
- The connected Agent Studio generated a real financial report and received an **approved Reviewer verdict**.
- The LangGraph workflow reached **`PENDING_HUMAN_APPROVAL`**, showing that automated review handed the report to the human gate.
- A separate HITL test demonstrated SQLite-backed interruption and resume across Python executions.

These are **observed development results**, not claims that every run will succeed or that every publication path has been fully validated end to end. External model quotas and reviewer decisions can change the outcome.

## Data Integrity & Responsible Use

- **EGX data:** A limited historical sample covering **March 5–7, 2024**, with eight tickers per trading date. It is **not live market data**.
- **USD/EGP:** The example **47.85 EGP/USD** is a **mock MCP tool response**, not a real-time or official exchange rate.
- **CBE references:** Policy text is provided with the educational project; generated regulatory interpretations or cited circulars must be independently verified against official material.
- **Financial reports:** LLM output can contain unsupported claims even after automated review. **Human verification remains necessary**.
- **No investment advice:** This repository is a software engineering demonstration and is not a trading service or financial advisory product.

## Deployment

### Deploy the website to Vercel

1. Push this repository to GitHub.
2. Import the repository at [vercel.com/new](https://vercel.com/new).
3. Select **Next.js** as the framework and set **Root Directory** to **`web`**.
4. Use the default build settings (`npm run build`).
5. For a **public historical-data demo**, leave the private AI backend environment variables unset.
6. Deploy. The dashboard can be viewed publicly, while live AI controls remain disabled.

### Enable real AI on a deployed website

The Python service needs **separate hosting with HTTPS, sufficient memory/runtime, and durable checkpoint/vector storage**. After deploying it securely, configure the following **server-side** environment variables in Vercel:

```dotenv
BACKEND_URL=https://your-secure-python-api.example.com
BACKEND_API_TOKEN=your-private-server-to-server-token
STUDIO_ACCESS_CODE=your-private-studio-access-code
```

Redeploy after changing environment variables. **Do not point a public Vercel deployment at `localhost`**, expose Groq keys to browser code, or enable unrestricted public agent execution. Authentication, rate limiting, resource limits and secure human approvals require further hardening before production use.

## Roadmap

- [x] Historical market dashboard and CSV export
- [x] Analyst–Reviewer LangGraph workflow
- [x] RAG retrieval and MCP tool integration
- [x] Local website ↔ Python API integration
- [x] Human-approval interrupt and persistence demonstration
- [ ] Publicly hosted, persistent Python AI backend
- [ ] End-to-end automated tests for all approval outcomes
- [ ] Source-level regulatory citation verification
- [ ] Authenticated users and role-based approval controls
- [ ] Dashboard screenshots and recorded demo after deployment

## Author

**Mariam Mohamed**  
AI & Machine Learning Developer  
*Agentic AI · Multi-Agent Systems · RAG · LLM Applications · Intelligent Automation*

Developed as a portfolio project based on the **Sprints Advanced AI & Machine Learning Track**, combining an existing agentic financial analysis engine with a modern web experience.

---

<div align="center">

**CapitalTrust AI — Financial intelligence with evidence, evaluation, and human oversight.**

</div>
