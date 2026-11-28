
# CapitalTrust AI
### Multi-Agent Financial Intelligence Platform

**Intelligence Beyond a Single Prompt.**

An Agentic AI-powered financial intelligence platform combining **Multi-Agent Systems, Retrieval-Augmented Generation (RAG), LangGraph, MCP, and Human-in-the-Loop workflows** to transform financial information into structured, reviewable insights.

**Tech Stack:** Python · FastAPI · Next.js · TypeScript · LangGraph · LangChain · Groq · ChromaDB · MCP · Langfuse

                                        

<div align="center">

  <h2>🌐 Explore Live Website</h2>

  <a href="https://capitaltrust-ai.vercel.app/">
      Launch CapitalTrust AI
  </a>

</div>

---

## About CapitalTrust AI

CapitalTrust AI is a full-stack Agentic AI project designed to demonstrate how intelligent agents collaborate to analyze financial information, generate structured reports, evaluate outputs, and incorporate human oversight.

Unlike traditional single-prompt LLM applications, CapitalTrust AI uses an **Evaluator–Optimizer Multi-Agent Architecture**.

The system contains two specialized agents:

- **Analyst Agent:** Retrieves evidence, analyzes financial data, and generates reports.
- **Reviewer Agent:** Evaluates the reports, identifies potential issues, and provides structured feedback.

Rejected reports can be revised automatically, while approved reports proceed to a human review stage.

The project combines a modern financial dashboard with a Python-based AI engine and a browser-based demonstration.

---

## Application Screenshots

A visual walkthrough of the CapitalTrust AI platform and its core features.

### 01 — Financial Intelligence Overview

![CapitalTrust AI Financial Dashboard](media/1.jpeg)

*The central intelligence dashboard provides an overview of historical market performance, key financial indicators, trading activity, and the AI-powered financial analysis pipeline.*

### 02 — Market Intelligence

![CapitalTrust AI Market Intelligence](media/2.jpeg)

*An interactive market analytics workspace for exploring historical Egyptian Exchange (EGX) data, comparing company performance, visualizing market trends, and analyzing trading metrics.*

### 03 — AI Agent Studio

![CapitalTrust AI Agent Studio](media/3.jpeg)

*The multi-agent workspace demonstrates how the Analyst and Reviewer agents collaborate through report generation, automated evaluation, iterative feedback, and human oversight.*

### 04 — Financial Report Center

![CapitalTrust AI Report Center](media/4.jpeg)

*The reporting interface presents structured financial analysis and provides a dedicated workspace for reviewing generated financial intelligence reports.*

### 05 — System Architecture

![CapitalTrust AI Architecture](media/5.jpeg)

*An architectural overview of the system, illustrating how financial data retrieval, MCP tools, AI agents, evaluation loops, and human approval components work together.*

---

## Project Demo


A recorded demonstration of CapitalTrust AI will be added here.

The walkthrough will showcase:

- Navigating the Financial Intelligence Dashboard.
- Exploring historical market data.
- Running the real Analyst and Reviewer workflow locally.
- Reviewing an AI-generated financial report.
- Demonstrating the Human-in-the-Loop approval process.
- Exploring the public interactive workflow demonstration.

---

## Key Features

| Feature | Description |
|---|---|
| Financial Dashboard | Interactive visualization of financial KPIs and historical market data |
| Market Intelligence | EGX market analysis and company performance comparisons |
| Multi-Agent Architecture | Specialized Analyst and Reviewer agents |
| Evaluator–Optimizer | Automated feedback and iterative report refinement |
| Retrieval-Augmented Generation | Evidence retrieval from provided CBE policy reference material |
| MCP Integration | Custom exchange-rate tool with simulated values |
| Structured Evaluation | Pydantic-based reviewer verdicts |
| Human-in-the-Loop | Human approval and rejection workflow |
| Persistent State | SQLite-based LangGraph checkpointing |
| Observability | Langfuse retrieval tracing |
| Interactive Demo | Public workflow simulation without live AI API calls |
| Full-Stack Application | Next.js frontend with a Python FastAPI backend |

---

## System Architecture

CapitalTrust AI follows a modular, multi-agent architecture that integrates financial data processing, retrieval-augmented generation, automated evaluation, and human oversight.

```mermaid
flowchart TD
    USER["User / Financial Analysis Request"]
    WEB["Next.js Financial Dashboard"]

    USER --> WEB
    WEB --> MODE{"Execution Mode"}

    subgraph PUBLIC["Public Interactive Demo"]
        DEMO["Synthetic Financial Scenarios"]
        SIM["Simulated Analyst & Reviewer"]
        DEMO_HITL["Interactive Human Approval"]
        DEMO --> SIM --> DEMO_HITL
    end

    MODE -->|"Public Demo"| DEMO

    subgraph ENGINE["Real Agentic AI Engine"]
        API["FastAPI Backend"]
        GRAPH["LangGraph Orchestrator"]
        ANALYST["Analyst Agent"]
        REVIEWER["Reviewer Agent"]
        DECISION{"Review Approved?"}
        REVISION["Feedback & Revision"]
        HUMAN["Human-in-the-Loop Gate"]
        FINAL{"Human Decision"}
        APPROVED["Approved Final State"]
        REJECTED["Rejected Final State"]

        API --> GRAPH --> ANALYST
        ANALYST --> REVIEWER
        REVIEWER --> DECISION
        DECISION -->|"No"| REVISION
        REVISION --> ANALYST
        DECISION -->|"Yes"| HUMAN
        HUMAN --> FINAL
        FINAL -->|"Approve"| APPROVED
        FINAL -->|"Reject"| REJECTED
    end

    MODE -->|"Local AI Execution"| API

    subgraph DATA["Financial Intelligence Layer"]
        CBE["CBE Reference Documents"]
        RAG["RAG + ChromaDB"]
        EGX["Historical EGX Dataset"]
        PANDAS["Pandas Market Analytics"]
        MCP["MCP Exchange Rate Tool - Mock"]
        
        CBE --> RAG
        EGX --> PANDAS
    end

    RAG --> ANALYST
    PANDAS --> ANALYST
    MCP --> ANALYST

    SQLITE[("SQLite Checkpointing")]
    LANGFUSE["Langfuse Observability"]

    GRAPH -.-> SQLITE
    RAG -.-> LANGFUSE

    style PUBLIC fill:#e8f5e9,stroke:#43a047,color:#1b5e20
    style ENGINE fill:#e3f2fd,stroke:#1976d2,color:#0d47a1
    style DATA fill:#fff8e1,stroke:#f9a825,color:#5d4037
```

### Architecture Highlights

- **Multi-Agent Collaboration:** Analyst and Reviewer agents perform distinct responsibilities.
- **Evaluator–Optimizer Loop:** Reports can be rejected, revised, and evaluated again.
- **Evidence-Grounded Generation:** RAG and financial analytics provide supporting context.
- **MCP Integration:** External tool communication supplies simulated currency information.
- **Human Oversight:** Reports require human authorization before reaching the approved publication state.
- **State Persistence:** SQLite checkpointing supports workflow continuity.
- **AI Observability:** Langfuse traces retrieval operations.
- **Public Demo Mode:** Visitors explore a simulated workflow without accessing private API credentials.

> **Deployment Note:** The public Vercel demo uses predefined synthetic scenarios. Real AI execution is implemented separately through the Python backend and has been tested locally.

```

The real AI workflow runs through the Python backend. The public interactive demonstration uses predefined simulated scenarios and does not make live LLM calls.

---

## How It Works

### 1. Evidence Retrieval

The RAG pipeline retrieves relevant financial reference information through semantic search using LangChain, Hugging Face embeddings, and ChromaDB.

### 2. Financial Data Analysis

Historical EGX data is analyzed using Python and Pandas to calculate daily changes, trading volumes, and relative company performance.

### 3. MCP Tool Integration

A custom Model Context Protocol server supplies mock exchange-rate information to the Analyst Agent.

### 4. Analyst Agent

The Analyst combines the available financial evidence to generate a structured report.

### 5. Reviewer Agent

The Reviewer evaluates the report for completeness, numerical consistency, source grounding, and correct labeling of historical and simulated information.

### 6. Evaluator–Optimizer Loop

If the report does not pass review, feedback is returned to the Analyst for another iteration.

### 7. Human-in-the-Loop

Once the Reviewer approves the report, LangGraph can pause execution for a human approval or rejection decision.

---

## Interactive Demo Experience

The public demonstration allows visitors to explore the multi-agent workflow using simulated financial scenarios.

Visitors can:

1. Select a demonstration scenario.
2. Explore the Analyst report draft.
3. Observe Reviewer feedback.
4. Review the revised report.
5. Approve or reject the simulated output.
6. Inspect the final workflow state.

**The interactive demonstration is a simulation, not live model execution.**

The real multi-agent workflow has been tested locally using the Python backend and Groq.

---

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | Next.js, React, TypeScript |
| Visualization | Recharts, CSS |
| Backend | Python, FastAPI |
| AI Orchestration | LangGraph, LangChain |
| LLM | Groq — GPT-OSS 20B |
| Retrieval | Hugging Face Sentence Transformers |
| Vector Database | ChromaDB |
| Tool Integration | Model Context Protocol |
| Data Analytics | Pandas |
| Validation | Pydantic |
| Observability | Langfuse |
| Persistence | SQLite |
| Deployment | Vercel |
| Version Control | Git, GitHub |

---

## Real AI Workflow Validation

CapitalTrust AI's original Python workflow was successfully tested in a local development environment.

An observed integrated execution demonstrated:

```text
Analyst Agent: Report generated
Reviewer Agent: Approved
Analyst Iterations: 1
Workflow Status: PENDING_HUMAN_APPROVAL
```

The generated financial report was displayed through the locally connected web interface.

A separate persistence demonstration also verified LangGraph interruption and resumption across independent Python executions.

These are observed development results, not guarantees of identical behavior for every future execution.

---
## Explore CapitalTrust AI

Discover how Agentic AI, financial analytics, and multi-agent collaboration come together in one intelligent platform.

### 🌐 Live Web Application

**[Explore CapitalTrust AI](https://capitaltrust-ai.vercel.app/)**

Experience the platform's key features:

- **Intelligence Overview:** Explore financial KPIs, interactive charts, and historical market trends.
- **Market Intelligence:** Analyze historical EGX data and compare company performance.
- **AI Agent Studio:** Experience the simulated Analyst–Reviewer workflow and human approval process.
- **Report Center:** Explore structured financial reports and analysis results.
- **System Architecture:** Discover how LangGraph, RAG, MCP, and AI agents work together.

### 💻 Source Code

**[View the GitHub Repository](https://github.com/mariamzohny/capitaltrust-ai)**

Explore the complete project architecture, including the Next.js frontend, FastAPI backend, and Python-based multi-agent AI engine.

### 🎬 Live Workflow Demonstration

A video walkthrough of the real AI workflow will be added soon, demonstrating financial report generation, automated evaluation, and human-in-the-loop approval.

> **Demo Disclaimer:** The public interactive experience uses simulated financial scenarios. The real AI workflow has been tested locally and is not connected to the publicly hosted demonstration.

---

## Project Structure

```text
capitaltrust-ai/
├── web/
│   ├── app/
│   ├── lib/
│   ├── public/
│   └── package.json
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── .env.example
│
├── engine/
│   └── deliverables/
│       ├── data/
│       ├── schemas/
│       ├── src/
│       └── requirements.txt
│
├── media/
│   ├── 1.jpeg
│   ├── 2.jpeg
│   ├── 3.jpeg
│   ├── 4.jpeg
│   └── 5.jpeg
│
├── .gitignore
└── README.md
```

---

## Data Transparency

CapitalTrust AI is an educational research prototype.

- **Historical Market Data:** A limited EGX sample from March 2024.
- **Mock Exchange Rates:** Demonstration values supplied through the MCP tool.
- **Synthetic Scenarios:** Fictional financial situations for interactive exploration.
- **AI-Generated Reports:** Model-generated outputs that require independent factual and regulatory verification.

The public demo does not provide live market quotations or investment recommendations.

---

## Future Improvements

- Authorized real-time financial data integration
- Stronger source and citation verification
- Cloud deployment of the Python AI backend
- Authenticated human approvals
- Persistent cloud workflow storage
- Expanded financial analysis capabilities
- Automated testing and evaluation
- Additional interactive demo scenarios

---

## Project Background

Developed while applying concepts from the **Sprints Advanced AI & Machine Learning Track**, including Agentic AI, LangGraph orchestration, RAG, MCP, and multi-agent collaboration.

---

## Developer

**Mariam Zohny**

AI & Machine Learning Developer

**Focus Areas:** Agentic AI · Multi-Agent Systems · RAG · LLM Applications · Intelligent Automation

[GitHub Profile](https://github.com/mariamzohny)

---

### CapitalTrust AI

**Intelligence Beyond a Single Prompt.**

*Evidence-Grounded Analysis • Multi-Agent Collaboration • Human Oversight*
