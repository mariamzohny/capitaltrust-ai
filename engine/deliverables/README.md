# CapitalTrust AI
### Multi-Agent Financial Intelligence System

**An intelligent, evidence-grounded financial reporting system powered by Agentic AI, LangGraph, RAG, and the Model Context Protocol (MCP).**

CapitalTrust AI is a multi-agent financial intelligence system designed to automate financial research, analyze historical market data, generate structured financial reports, and evaluate their accuracy through an automated feedback loop.

Unlike traditional LLM applications that generate a response in a single step, CapitalTrust AI implements an **Evaluator–Optimizer architecture**, enabling multiple AI agents to collaborate, assess generated information, and refine outputs before human review.

The system focuses on the Egyptian financial ecosystem, combining Central Bank of Egypt (CBE) monetary policy documents, Egyptian Exchange (EGX) market data, and an MCP-based exchange-rate tool.

---

## Project Highlights

- **Multi-Agent Orchestration:** Analyst and Reviewer agents coordinated through LangGraph.
- **Retrieval-Augmented Generation (RAG):** Evidence retrieval from CBE monetary policy documents using ChromaDB.
- **Financial Data Analytics:** Historical Egyptian stock market analysis using Pandas.
- **Model Context Protocol:** Custom MCP server providing exchange-rate tools.
- **Automated Self-Correction:** Evaluator–Optimizer feedback and revision cycles.
- **Structured Outputs:** Pydantic models for review verdicts and agent communication.
- **Human-in-the-Loop:** Pre-publication approval mechanism using LangGraph interrupts.
- **Persistent Memory:** SQLite checkpointing for thread-based state recovery.
- **AI Observability:** Langfuse tracing for retrieval operations and auditability.

---

## System Architecture

```mermaid
flowchart TD
    A[Financial Analysis Request] --> B[LangGraph Workflow]
    B --> C[Analyst Agent]

    D[CBE Policy Documents] --> E[RAG + ChromaDB]
    E --> C

    F[Historical EGX Data] --> G[Pandas Analyzer]
    G --> C

    H[MCP Exchange Rate Server] --> I[MCP Tools]
    I --> C

    C --> J[Financial Report Draft]
    J --> K[Reviewer Agent]

    K --> L{Review Approved?}
    L -->|No| M[Revision Feedback]
    M --> C

    L -->|Yes| N[Human Approval Gate]
    N --> O{Human Decision}

    O -->|Publish| P[Published State]
    O -->|Reject| Q[Rejected State]
```

The architecture separates automated report evaluation from human authorization. A positive AI review does not automatically authorize publication.

---

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.12 |
| Agent Orchestration | LangGraph |
| LLM Framework | LangChain |
| LLM Provider | Groq |
| Language Model | GPT-OSS 20B |
| Vector Database | ChromaDB |
| Embedding Model | HuggingFace Sentence Transformers |
| Data Processing | Pandas |
| Tool Integration | Model Context Protocol (MCP) |
| Data Validation | Pydantic |
| Observability | Langfuse |
| State Persistence | SQLite |
| Development | VS Code, Jupyter Notebook |

---

## How It Works

### 1. Financial Knowledge Retrieval

The system uses Retrieval-Augmented Generation to process CBE monetary policy documents.

The pipeline loads financial documents, divides them into manageable chunks, creates vector embeddings, and stores them in ChromaDB.

When the Analyst requires information, relevant document passages are retrieved and provided as supporting evidence.

### 2. EGX Market Analysis

The financial analysis component processes historical EGX market records, including stock prices, trading volumes, and sector classifications.

It calculates daily open-to-close percentage changes and identifies the strongest and weakest relative performers within the supplied dataset.

The included market records are historical samples from March 2024 and do not represent live exchange data.

### 3. MCP Exchange-Rate Tool

A dedicated MCP server exposes exchange-rate functionality that can be accessed through LangChain MCP adapters.

For demonstration and testing, the tool returns explicitly labeled **mock exchange rates**, rather than live financial quotations.

### 4. Analyst Agent

The Analyst Agent combines retrieved CBE policy evidence, historical EGX analytics, and MCP tool responses to generate a structured financial briefing.

The report includes an executive summary, monetary policy context, market analysis, currency information, compliance considerations, and sources.

### 5. Reviewer Agent

The Reviewer Agent evaluates the draft using predefined financial and regulatory review criteria.

It checks for unsupported claims, inconsistent numerical information, missing source evidence, misleading treatment of historical data, and incorrect presentation of mock rates.

Its decision is represented through structured Pydantic output:

```python
{
    "is_approved": False,
    "feedback_notes": "Additional supporting evidence is required."
}
```

### 6. Evaluator–Optimizer Loop

When a draft is rejected, reviewer feedback is returned to the Analyst for another revision.

Conditional routing in LangGraph determines whether the system should revise the report, proceed to human review, or stop after reaching the configured revision limit.

### 7. Human-in-the-Loop and Persistence

The workflow includes a pre-publication approval mechanism built using LangGraph's `interrupt()` and `Command(resume=...)` functionality.

SQLite checkpointing supports persistent workflow state and recovery using the same thread ID.

An isolated demonstration has verified interrupt/resume behavior and state recovery across separate Python executions.

---

## Project Structure

```text
deliverables/
│
├── data/
│   ├── cbe_monetary_policy_guidelines.md
│   └── egx_daily_summaries.csv
│
├── src/
│   ├── analyst_agent.py
│   ├── reviewer_agent.py
│   ├── workflow_graph.py
│   ├── rag_pipeline.py
│   ├── egx_analyzer.py
│   ├── mcp_tools.py
│   ├── mcp_egp_server.py
│   ├── state_schema.py
│   └── test_hitl.py
│
├── schemas/
│   └── a2a_message_schema.json
│
├── notebooks/
│   └── system_execution.ipynb
│
├── requirements.txt
└── README.md
```

The final repository may also include configuration examples and additional testing scripts.

---

## Installation and Setup

### Prerequisites

- Python 3.12
- Git
- Groq API key
- Langfuse credentials
- Internet connection for API calls and initial embedding-model downloads

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd YOUR_REPOSITORY_NAME
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

From the parent project directory:

```bash
python -m pip install -r deliverables/requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the parent project directory:

```dotenv
GROQ_API_KEY=your_groq_api_key
LANGFUSE_PUBLIC_KEY=your_public_key
LANGFUSE_SECRET_KEY=your_secret_key
LANGFUSE_BASE_URL=https://cloud.langfuse.com
```

Use placeholder values in `.env.example` and keep actual credentials private.

**Never commit real API keys or `.env` files to a public repository.**

---

## Running the Project

Run the following commands from the parent project directory.

### Test RAG Retrieval

```bash
python deliverables/src/rag_pipeline.py
```

### Test MCP Integration

```bash
python deliverables/src/mcp_tools.py
```

### Run EGX Analysis

```bash
python deliverables/src/egx_analyzer.py
```

### Generate a Financial Report

```bash
python deliverables/src/analyst_agent.py
```

### Execute the Multi-Agent Workflow

```bash
python deliverables/src/workflow_graph.py start analysis-001
```

If the report reaches the human approval gate, resume the same thread:

```bash
python deliverables/src/workflow_graph.py resume analysis-001 publish "Demo Approver"
```

The `PUBLISHED` status is a workflow state used in the prototype. It does not distribute financial reports to real clients.

### Open the Execution Notebook

```bash
jupyter notebook deliverables/notebooks/system_execution.ipynb
```

The notebook contains the system's implementation demonstrations and testing evidence.

---

## Experimental Results

The following outcomes were observed during development and testing.

| Component | Observed Result |
|---|---|
| RAG Retrieval | Relevant CBE document chunks successfully retrieved |
| MCP Integration | Exchange-rate tool successfully discovered and invoked |
| EGX Analytics | Historical stock metrics calculated |
| Analyst Agent | Structured financial briefing generated |
| Reviewer Agent | Unsupported financial claims identified and rejected |
| Self-Correction | One observed run completed rejection, revision, and approval |
| Langfuse | Successful CBE retrieval trace recorded |
| HITL Demo | Interrupt and resume completed |
| SQLite Persistence Demo | Checkpointed state resumed across separate executions |

### Self-Correction Demonstration

A recorded execution demonstrated:

```text
Reviewer approved: False
Reviewer approved: True

WORKFLOW RESULT
Iterations: 2
Approved: True
```

This shows the Evaluator–Optimizer pattern successfully revising a report after initial rejection.

### HITL and Persistence Demonstration

```text
PENDING_HUMAN_APPROVAL: True

Final status: PUBLISHED
Human decision: publish
```

The HITL results above come from an isolated demonstration. The complete financial workflow still requires additional end-to-end validation of the human approval path.

---

## Observability with Langfuse

Langfuse is integrated into the RAG retrieval workflow to capture information about retrieval activity.

The recorded observations include retrieval queries, source metadata, and retrieved document counts.

Tracing improves the ability to inspect how financial evidence is retrieved and used throughout system execution.

A successful `CBE_RAG_Retrieval` trace was confirmed during testing.

---

## Limitations

CapitalTrust AI is an educational engineering prototype.

Current limitations include historical rather than live market data, mocked exchange rates, external LLM API quotas, variability in automated reviewer decisions, and incomplete end-to-end verification of the production-style human approval workflow.

The current CLI human approval mechanism is demonstrative and does not independently authenticate or authorize reviewers.

The system is not designed to provide autonomous investment recommendations or publish financial advice without additional verification.

---

## Future Improvements

- Integration with authorized real-time market data providers
- Improved evidence-level citation validation
- Stronger token optimization and rate-limit handling
- Comprehensive end-to-end workflow testing
- Authenticated human approval interfaces
- Advanced agent performance monitoring
- A web-based financial intelligence dashboard
- Production deployment with robust security and access controls

---

## Project Background

**Sprints Advanced AI & Machine Learning Track**

**Sprint 2: Agentic AI Using LangGraph**

This project explores how multi-agent collaboration, evidence-grounded generation, structured evaluation, tool integration, and human oversight can be combined into a practical AI engineering workflow.

---

## Developed By

**Mariam Mohamed Noureldien**

AI & Machine Learning Developer

*Agentic AI | Multi-Agent Systems | RAG | LLM Applications | AI Automation*

---

### CapitalTrust AI
**From Financial Data to Evidence-Grounded Intelligence.** 