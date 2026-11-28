 <div align="center">

# CapitalTrust AI
### Agentic Financial Intelligence Platform

**Transforming Financial Data into Intelligent, Evidence-Grounded Insights**

A full-stack Agentic AI platform combining **Multi-Agent Systems, Retrieval-Augmented Generation (RAG), LangGraph, MCP, and Human-in-the-Loop workflows** to deliver structured and reviewable financial intelligence.

**Next.js • Python • FastAPI • LangGraph • LangChain • Groq • ChromaDB • MCP**

[🌐 Live Website](/https://capitaltrust-ai.vercel.app/) 
</div>

---

## About the Project

**CapitalTrust AI** is a full-stack financial intelligence platform developed to explore how autonomous AI agents can collaborate to analyze financial information, evaluate generated reports, and incorporate human oversight into decision-making workflows.

Unlike traditional LLM applications that generate responses through a single model call, CapitalTrust AI uses an **Evaluator–Optimizer Multi-Agent Architecture**.

The system includes two specialized agents:

- **Analyst Agent:** Retrieves financial evidence, processes market information, and generates structured financial reports.
- **Reviewer Agent:** Evaluates generated reports, identifies weaknesses, and provides feedback for improvements.

When a report requires revision, the system returns it to the Analyst Agent for refinement. Once it passes automated evaluation, it can proceed to a **Human-in-the-Loop approval stage**.

The platform also provides an interactive financial dashboard and a browser-based workflow demonstration.

**Project Goal:** Build an AI-powered financial research workflow that prioritizes evidence, explainability, structured evaluation, and human control.

---

## Live Website

Explore the CapitalTrust AI web interface:

### [Launch CapitalTrust AI](https://https://capitaltrust-ai.vercel.app/)

The public website provides:

- Interactive financial dashboards
- Historical market analytics
- Visual exploration of the AI architecture
- Financial report interfaces
- An interactive multi-agent demonstration when the demo update is deployed

**Demo Disclosure:** The public interactive workflow uses predefined, simulated scenarios. Real AI execution is supported by the separately configured Python backend and has been tested locally.

---

## Application Screenshots

Explore the CapitalTrust AI user interface and its core capabilities.

### 01 — Financial Intelligence Overview

![CapitalTrust AI Overview](media/1.png)

*The main intelligence dashboard presents financial KPIs, historical market trends, trading activity, and a visual overview of the AI-powered financial analysis pipeline.*

### 02 — Market Intelligence Dashboard

![Market Intelligence](media/2.png)

*An interactive market analysis interface for exploring historical Egyptian Exchange data, comparing companies, reviewing price changes, and analyzing trading activity.*

### 03 — AI Agent Studio

![AI Agent Studio](media/3.png)

*The multi-agent workspace visualizes how the Analyst Agent and Reviewer Agent collaborate to generate, evaluate, and refine financial reports.*

### 04 — Financial Report Center

![Financial Report Center](media/4.png)

*A dedicated workspace for exploring structured financial reports, AI-generated insights, reviewer feedback, and available reporting outputs.*

### 05 — Multi-Agent System Architecture

![System Architecture](media/5.png)

*A visual representation of the complete Agentic AI architecture, including retrieval, data processing, multi-agent orchestration, evaluation, and human approval.*

### 06 — Interactive AI Workflow Demonstration

![Interactive Workflow Demo](media/6.png)

*An interactive educational simulation allowing visitors to explore the Analyst–Reviewer workflow, observe report revisions, and experiment with human approval decisions using simulated financial scenarios.*

---

## Key Features

| Feature | Description |
|---|---|
| **Financial Dashboard** | Interactive visualization of historical market data and financial KPIs |
| **Market Intelligence** | Historical EGX analytics, company comparisons, and market insights |
| **Multi-Agent System** | Specialized Analyst and Reviewer agents |
| **Evaluator–Optimizer** | Automated feedback, rejection, revision, and evaluation |
| **Retrieval-Augmented Generation** | Context retrieval from provided CBE policy material |
| **MCP Integration** | Custom tool server for simulated exchange-rate retrieval |
| **Human-in-the-Loop** | Approval and rejection workflow before publication |
| **Persistent Workflow State** | SQLite checkpointing for workflow recovery |
| **Structured Validation** | Pydantic models for agent verdicts and communication |
| **Observability** | Langfuse retrieval tracing |
| **Interactive Demo** | Browser-based simulation without requiring API credentials |
| **Modern Web Interface** | Responsive Next.js dashboard |

---

## System Architecture

CapitalTrust AI follows a modular architecture integrating financial data processing, AI agents, evaluation, and human oversight.

```mermaid
flowchart TD
    A[User Request] --> B[Next.js Dashboard]
    B --> C[FastAPI Backend]
    C --> D[LangGraph Orchestrator]

    D --> E[Analyst Agent]

    F[CBE Documents] --> G[RAG Pipeline]
    G --> H[ChromaDB]
    H --> E

    I[Historical EGX Data] --> J[Market Analyzer]
    J --> E

    K[MCP Exchange Rate Tool] --> E

    E --> L[Financial Report Draft]
    L --> M[Reviewer Agent]

    M --> N{Approved?}

    N -->|No| O[Feedback & Revision]
    O --> E

    N -->|Yes| P[Human Approval Gate]

    P --> Q{Human Decision}

    Q -->|Approve| R[Published Workflow State]
    Q -->|Reject| S[Rejected Workflow State]

    D <-->|Persistence| T[(SQLite)]
    G -.-> U[Langfuse Tracing]
```

The live Python execution and the public browser simulation are separate modes. The public demo does not imply that the hosted website is running the Python agents.

---

## How It Works

### Step 1 — Evidence Retrieval

The system uses Retrieval-Augmented Generation to retrieve relevant information from the supplied Central Bank of Egypt reference documents.

**Technologies:** LangChain, Hugging Face Embeddings, ChromaDB.

### Step 2 — Financial Market Analysis

Historical Egyptian Exchange data is processed to calculate financial metrics such as daily percentage changes, trading volumes, and relative market performance.

**Technologies:** Python, Pandas.

### Step 3 — MCP Tool Integration

A custom Model Context Protocol tool provides exchange-rate context to the Analyst Agent.

The current tool uses **mock exchange-rate values** for educational purposes.

### Step 4 — Analyst Agent

The Analyst Agent combines retrieved evidence, historical market analytics, and MCP tool information to generate a structured financial report.

### Step 5 — Reviewer Agent

The Reviewer Agent evaluates the generated report against predefined criteria, including:

- Evidence grounding
- Numerical consistency
- Source attribution
- Clear labeling of historical and mock data
- Report completeness

### Step 6 — Self-Correction

When the Reviewer rejects a draft, the system sends feedback to the Analyst Agent.

The Analyst revises the report, and the Reviewer evaluates it again.

### Step 7 — Human Approval

Approved reports enter a human review stage.

The user can approve or reject the report before the workflow reaches its final state.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Frontend | Next.js, React, TypeScript |
| UI & Visualization | CSS, Recharts, Lucide Icons |
| Backend | Python, FastAPI, Uvicorn |
| AI Orchestration | LangGraph, LangChain |
| LLM | Groq — GPT-OSS 20B |
| RAG | Hugging Face Sentence Transformers |
| Vector Database | ChromaDB |
| Financial Analytics | Pandas |
| Tool Integration | Model Context Protocol |
| Structured Validation | Pydantic |
| Observability | Langfuse |
| Persistence | SQLite |
| Web Deployment | Vercel |
| Version Control | Git, GitHub |

---

## Interactive Demo Experience

CapitalTrust AI includes a browser-based demonstration designed to let visitors explore the multi-agent workflow without requiring a live AI backend.

The demo uses simulated financial scenarios and predetermined responses.

### Demo Workflow

**1. Select a Financial Scenario**

Choose an example market situation to explore.

**2. Generate an Analyst Draft**

View the initial financial analysis generated for the selected demonstration scenario.

**3. Reviewer Evaluation**

Observe how the Reviewer identifies issues and evaluates report quality.

**4. Report Revision**

Explore how feedback can lead to an improved report.

**5. Human Approval**

Approve or reject the demonstration report and observe the resulting workflow state.

**6. Explore the Final Report**

Inspect the final report and understand the decisions made throughout the process.

> **Important:** The interactive demo is a simulation. It does not generate new model responses or consume live Groq API credits.

---

## Real AI Workflow Validation

Beyond the simulated public experience, the actual Python multi-agent pipeline has been tested locally.

During one successful integrated execution:

```text
Analyst Agent: Report generated

Reviewer Agent: Approved

Analyst Iterations: 1

Workflow Status: PENDING_HUMAN_APPROVAL
```

This demonstrates successful communication between the Next.js frontend, FastAPI backend, and LangGraph workflow.

The system generated a structured financial report, received an automated reviewer verdict, and reached the human approval stage.

A separate persistence test demonstrated interruption and resumption of a checkpointed workflow.

**These observations are development test results, not guarantees that every LLM execution will produce the same outcome.**

---

## Project Structure

```text
capitaltrust-ai/
│
├── web/
│   ├── app/
│   ├── lib/
│   ├── public/
│   ├── package.json
│   └── next.config.ts
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── .env.example
│
├── engine/
│   └── deliverables/
│       ├── data/
│       ├── notebooks/
│       ├── schemas/
│       ├── src/
│       │   ├── analyst_agent.py
│       │   ├── reviewer_agent.py
│       │   ├── workflow_graph.py
│       │   ├── rag_pipeline.py
│       │   ├── egx_analyzer.py
│       │   ├── mcp_tools.py
│       │   ├── mcp_egp_server.py
│       │   └── state_schema.py
│       └── requirements.txt
│
├── media/
│   ├── 1.png
│   ├── 2.png
│   ├── 3.png
│   ├── 4.png
│   ├── 5.png
│   └── 6.png
│
├── .gitignore
└── README.md
```

## Getting Started

### Run the Website Locally

```bash
git clone https://github.com/mariamzohny/capitaltrust-ai.git
cd capitaltrust-ai/web
npm install
npm run dev
```

Open **http://localhost:3000** to explore the financial dashboard and interactive workflow demonstration.

### AI Backend

The repository also includes the original Python-based AI engine, built with FastAPI, LangGraph, RAG, and MCP.

The real multi-agent workflow was successfully tested locally. The public Vercel experience uses simulated financial scenarios and does not require API keys.

**Security:** Never commit API keys, credentials, or local environment files to GitHub.
---

## Deployment

The frontend is designed for deployment on Vercel.

**Deployment Configuration**

| Setting | Value |
|---|---|
| Framework Preset | Next.js |
| Root Directory | `web` |
| Build Command | `npm run build` |
| Output Directory | Default |
| Hosting | Vercel |

### Public Website

[Visit CapitalTrust AI](https://https://capitaltrust-ai.vercel.app/)

The hosted interface can display historical market information and, when the interactive demo is deployed, allow visitors to explore simulated AI workflow decisions.

The real Python backend is not automatically deployed with the Next.js frontend and requires a separate secure hosting configuration.

---

## Data Transparency

CapitalTrust AI is an educational research prototype.

The project distinguishes between:

- **Historical Market Data:** A limited EGX sample from March 2024.
- **Mock Exchange Rates:** Simulated currency values provided by
