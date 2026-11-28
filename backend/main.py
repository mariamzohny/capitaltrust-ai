"""Optional private FastAPI adapter for the existing LangGraph workflow.

Run from repository root: uvicorn backend.main:app --host 127.0.0.1 --port 8000
Requires Python 3.12 and a fully installed engine/deliverables/requirements.txt.
"""
import os
import re
import secrets
import sys
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "engine" / "deliverables" / "src"
sys.path.insert(0, str(SRC))
load_dotenv(ROOT / ".env")
load_dotenv(ROOT / "backend" / ".env")

from langgraph.types import Command  # noqa: E402
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver  # noqa: E402
from workflow_graph import build_graph  # noqa: E402

DB_PATH = Path(os.environ.get("CAPITALTRUST_DB_PATH", str(ROOT / "capitaltrust.sqlite")))
THREAD_PATTERN = re.compile(r"^[a-zA-Z0-9_-]{6,64}$")

@asynccontextmanager
async def lifespan(app: FastAPI):
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    async with AsyncSqliteSaver.from_conn_string(str(DB_PATH)) as saver:
        app.state.graph = build_graph().compile(checkpointer=saver)
        yield

app = FastAPI(title="CapitalTrust AI Backend", version="1.0.0", lifespan=lifespan)

def require_token(x_api_token: str = Header(default="")):
    expected = os.getenv("CAPITALTRUST_API_TOKEN", "")
    if len(expected) < 16 or not secrets.compare_digest(x_api_token, expected):
        raise HTTPException(status_code=401, detail="Invalid or unconfigured backend API token")

class StartRequest(BaseModel):
    thread_id: str = Field(min_length=6, max_length=64)

class DecisionRequest(BaseModel):
    thread_id: str = Field(min_length=6, max_length=64)
    action: Literal["publish", "reject"]
    approver: str = ""

def valid_thread(thread_id: str):
    if not THREAD_PATTERN.fullmatch(thread_id):
        raise HTTPException(status_code=400, detail="Thread ID may contain letters, numbers, hyphens and underscores only")

def serialize_state(thread_id: str, values: dict, interrupted: bool):
    status = "PENDING_HUMAN_APPROVAL" if interrupted else (values.get("status") or "IN_PROGRESS")
    return {
        "thread_id": thread_id,
        "status": status,
        "iterations": values.get("iteration_count", 0),
        "approval_status": values.get("approval_status", False),
        "reviewer_feedback": values.get("reviewer_feedback", ""),
        "draft_report": values.get("draft_report", ""),
        "final_report": values.get("final_report", ""),
        "sources_cited": values.get("sources_cited", []),
        "interrupts": interrupted,
    }

@app.get("/health")
async def health():
    return {"service":"capitaltrust-python-api", "status":"up"}

@app.post("/workflow/start", dependencies=[Depends(require_token)])
async def start(request: StartRequest):
    valid_thread(request.thread_id)
    graph = app.state.graph
    config = {"configurable": {"thread_id": request.thread_id}}
    previous = await graph.aget_state(config)
    if previous.values:
        raise HTTPException(status_code=409, detail="Thread already exists; choose a fresh ID")
    try:
        await graph.ainvoke({"reviewer_feedback":"", "iteration_count":0,"approval_status":False}, config=config)
    except Exception as exc:
        # Do not leak upstream API tokens or internal tracebacks.
        raise HTTPException(status_code=502, detail=f"AI workflow execution failed ({type(exc).__name__}). Inspect private server logs.") from exc
    state = await graph.aget_state(config)
    return serialize_state(request.thread_id, state.values, bool(state.interrupts))

@app.get("/workflow/{thread_id}", dependencies=[Depends(require_token)])
async def get_status(thread_id: str):
    valid_thread(thread_id)
    state = await app.state.graph.aget_state({"configurable":{"thread_id":thread_id}})
    if not state.values:
        raise HTTPException(status_code=404, detail="Workflow thread not found")
    return serialize_state(thread_id,state.values,bool(state.interrupts))

@app.post("/workflow/{thread_id}/decision", dependencies=[Depends(require_token)])
async def decision(thread_id: str, request: DecisionRequest):
    valid_thread(thread_id)
    if request.thread_id != thread_id:
        raise HTTPException(status_code=400, detail="Thread ID mismatch")
    if request.action == "publish" and not request.approver.strip():
        raise HTTPException(status_code=400, detail="Approver name required to publish")
    graph=app.state.graph
    config={"configurable":{"thread_id":thread_id}}
    state=await graph.aget_state(config)
    if not state.interrupts:
        raise HTTPException(status_code=409, detail="No pending human approval on this thread")
    try:
        await graph.ainvoke(Command(resume={"action":request.action,"approver":request.approver.strip()}),config=config)
    except Exception as exc:
        raise HTTPException(status_code=502,detail=f"Workflow resume failed ({type(exc).__name__}). Inspect private server logs.") from exc
    latest=await graph.aget_state(config)
    return serialize_state(thread_id,latest.values,bool(latest.interrupts))
