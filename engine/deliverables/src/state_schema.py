"""Shared graph state and A2A message models."""

from typing import Annotated, TypedDict
from pydantic import BaseModel, Field, ConfigDict


# 1. Agent-to-Agent message schema

class ScratchpadStep(BaseModel):
    step: int
    tool_name: str
    tool_input: str
    observation: str


class MarketContext(BaseModel):
    live_egp_usd: float | None = None
    egx30_trend: str | None = None
    cbe_policy_rate: float | None = None


class A2AMessage(BaseModel):
    model_config = ConfigDict(extra="forbid")

    draft_report: str
    sources_cited: list[str] = Field(min_length=1)
    reviewer_feedback: str
    approval_status: bool
    scratchpad_memory: list[ScratchpadStep] = Field(default_factory=list)
    market_context: MarketContext = Field(default_factory=MarketContext)


# 2. Reviewer structured verdict

class ReviewerVerdict(BaseModel):
    is_approved: bool = Field(
        description="Whether the financial brief meets all review criteria."
    )
    feedback_notes: str = Field(
        description="Reviewer feedback and corrections, if required."
    )


# 3. LangGraph shared state

class AgentState(TypedDict, total=False):
    draft_report: str
    sources_cited: list[str]
    reviewer_feedback: str
    approval_status: bool
    scratchpad_memory: list[dict]
    market_context: dict

    messages: list
    iteration_count: int
    query: str
    human_decision: str
    final_report: str
    status: str
    cbe_context: str
    egx_context: dict
    exchange_context: str
    