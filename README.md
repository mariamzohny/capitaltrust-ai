# CapitalTrust AI — Website + Original Multi-Agent Engine

A premium, responsive financial intelligence dashboard powered by **Next.js + TypeScript** with an **optional, private FastAPI adapter** to the original Python LangGraph agents.

## What's included

| Area | What's ready |
|---|---|
| Overview | Market metrics, historical chart, pipeline, sampled stock table |
| Market Intelligence | 3-day EGX sample, ticker selector, stock history, performance chart, search, CSV export |
| Agent Studio | Workflow explainer, secure interface to start/query/resume an actual Python LangGraph workflow |
| Report Center | Real report display and TXT export **after Python backend connection** |
| Architecture | Diagram and technical stack |
| API | `/api/market`, `/api/health`, plus password-gated server-side workflow proxies |
| Python backend | FastAPI adapter integrating your existing `workflow_graph.py` |
| Original engine | Your original `deliverables/` Python code, schemas, CBE guidelines, EGX dataset, notebook |

**Important:** The website deploys on Vercel in **historical-data demo mode immediately**. The model execution, review and HITL controls are **not mocked**: they are disabled until you connect a running Python backend. This avoids misrepresenting fake LLM outputs as real work.

## Folder layout

```text
CapitalTrust_Website_Ready/
├── web/                  # Next.js app — THIS is the Vercel Root Directory
│   ├── app/              # Dashboard and API routes
│   ├── lib/              # Historical dataset and secure Python proxy
│   ├── public/           # Favicon
│   ├── package.json
│   └── .env.example
├── backend/              # OPTIONAL privately hosted Python FastAPI service
│   ├── main.py
│   ├── requirements.txt
│   └── .env.example
├── engine/deliverables/  # Your original agent-based project
├── .gitignore
└── README.md
```

## Option A — Deploy the dashboard on Vercel (recommended first)

### A1. Run locally

Install Node.js 20+ (prefer Node.js 22 LTS). In VS Code, open the **`web`** directory in a terminal:

```powershell
cd web
npm install
npm run dev
```

Then open **http://localhost:3000**.

You can explore all dashboards, change historical dates, search tickers, view price charts, and download CSV files *without any API keys*.

### A2. Upload to GitHub

1. Create a **new GitHub repository** called `capitaltrust-ai-web`.
2. Upload the contents of this ZIP, keeping `web/`, `backend/` and `engine/` directories.
3. **Never upload real `.env`, `.env.local`, Groq or Langfuse keys, `.venv`, `node_modules`, `.sqlite`, or Chroma cache.**
4. Check that GitHub has the `web/package.json` file.

### A3. Publish on Vercel

1. Open https://vercel.com/new and choose **Import Git Repository**.
2. Select `capitaltrust-ai-web`.
3. **Root Directory: `web`** — very important.
4. Framework Preset: **Next.js** (auto-detected).
5. For the public **demo site**, **leave environment variables empty**.
6. Click **Deploy**.

The home page, data tables, charts and site architecture should appear on the deployed URL. Agent Studio clearly says that live AI is not connected.

### A4. If Vercel says it cannot find `package.json`

You selected the wrong project root. Set Vercel **Root Directory** to `web` rather than repository root.

## Option B — Connect your real AI agents (advanced, private setup)

Your Python AI engine uses Groq, RAG embeddings/Chroma, a subprocess-based MCP integration, and SQLite checkpoints. For dependable runs, **host FastAPI separately on a persistent Python service** with enough RAM, background execution time, and durable disk. Do not assume heavy model startup or SQLite persistence works reliably inside normal Vercel Functions.

### B1. Prepare local Python backend

Use Python 3.12, from the main project directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend/requirements.txt
```

Create **`backend/.env`** (do not commit):

```dotenv
CAPITALTRUST_API_TOKEN=your-long-random-private-server-token
GROQ_API_KEY=your-real-groq-key
LANGFUSE_PUBLIC_KEY=your-public-key
LANGFUSE_SECRET_KEY=your-secret-key
LANGFUSE_BASE_URL=https://cloud.langfuse.com
CAPITALTRUST_DB_PATH=./capitaltrust.sqlite
```

Run from the main project directory:

```powershell
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/health` to check backend connectivity. `/workflow/*` routes require the private `X-API-Token` header.

**Important:** The original `analyst_agent.py` loads a `.env` from the project root. This package's backend loads `backend/.env` before importing the agent, so those settings are available through environment variables.

### B2. Connect your website locally

Create **`web/.env.local`**:

```dotenv
BACKEND_URL=http://127.0.0.1:8000
BACKEND_API_TOKEN=your-long-random-private-server-token
STUDIO_ACCESS_CODE=choose-another-private-password-at-least-12-characters
```

Restart `npm run dev`. Navigate to **AI Agent Studio**, enter the private studio access code, then select **Run real analysis**.

**A live run is NOT guaranteed to approve:** the Reviewer may reject the report after the configured revision limit. If it approves, the run enters `PENDING_HUMAN_APPROVAL`; you can accept/reject through the dashboard. `PUBLISHED` only describes a LangGraph state, not actual publication to customers.

### B3. Connect after deploying

1. Host the Python service on your chosen persistent container/VM platform, with HTTPS and durable storage.
2. Configure the Python backend's private environment variables there.
3. In Vercel → Project → Settings → Environment Variables, add:
   - `BACKEND_URL` = the HTTPS URL of your private Python API
   - `BACKEND_API_TOKEN` = the same long private token used by FastAPI
   - `STUDIO_ACCESS_CODE` = a **different** strong access code that only you know
4. Redeploy the Vercel project.

The Next.js API routes validate `STUDIO_ACCESS_CODE` before forwarding actions to FastAPI. The browser never receives your Groq key or backend service token.

**Security notice:** This is a student/demo access-code gate, **not full multi-user login/role-based authorization**, IP-based rate limiting, or anti-abuse infrastructure. Do not expose the real AI execution endpoints to unrestricted public traffic. Store the access code privately, rotate it if shared, and set usage limits on your model provider. Human approvals are demonstration-level only.

## Data and compliance

- Source: original `engine/deliverables/data/egx_daily_summaries.csv`, **March 5–7, 2024**, 8 stock tickers per day.
- **Not live market data.** Daily percentage change is `(Close - Open) / Open × 100`.
- **USD/EGP 47.85 is an explicitly mocked MCP test value**, not a current quote.
- The original CBE guidelines are supplied with the project. Check redistribution rights before publishing any third-party document.
- The current engine may download local embedding model weights on first run.
- Generated reports require independent financial review; this is not an investment advisory service.

## Diagnostics

- Website health: `/api/health` (`backendConfigured` indicates configured **not necessarily reachable**)
- Market API: `/api/market`
- Python health: `GET /health`
- Frontend TypeScript: `cd web && npm run lint`
- Production frontend build: `cd web && npm run build`
- Backend Python syntax: `python -m compileall backend engine/deliverables/src`

## Developer

**Mariam Mohamed** — AI / Machine Learning Developer.

Portfolio project based on the Sprints Advanced AI & Machine Learning Track, with the existing LangGraph Evaluator–Optimizer implementation adapted to a web interface.
