
"""LangGraph Evaluator-Optimizer with HITL and persistence."""

import asyncio
import sys
from pathlib import Path

from langgraph.graph import StateGraph, START, END
from langgraph.types import Command, interrupt
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver

from state_schema import AgentState
from analyst_agent import generate_financial_report
from reviewer_agent import review_report


MAX_REVISIONS = 2
DB_PATH = Path(__file__).resolve().parents[1] / "checkpoints.sqlite"


async def analyst_node(state: AgentState):
    result = await generate_financial_report(
        feedback=state.get("reviewer_feedback", "")
    )

    return {
        "draft_report": result["draft_report"],
        "sources_cited": result["sources_cited"],
        "iteration_count": state.get("iteration_count", 0) + 1,
        "cbe_context": result["cbe_context"],
        "egx_context": result["egx_context"],
        "exchange_context": result["exchange_context"],
        "approval_status": False,
    }


async def reviewer_node(state: AgentState):
    verdict = await review_report(
        draft_report=state["draft_report"],
        sources_cited=state["sources_cited"],
        cbe_context=state["cbe_context"],
        egx_context=state["egx_context"],
        exchange_context=state["exchange_context"],
    )

    print("Reviewer approved:", verdict.is_approved)

    return {
        "approval_status": verdict.is_approved,
        "reviewer_feedback": verdict.feedback_notes,
    }


def route_after_review(state: AgentState):
    if state.get("approval_status", False):
        return "approved"

    if state.get("iteration_count", 0) >= MAX_REVISIONS:
        return "max_revisions"

    return "revise"


def pre_publish_node(state: AgentState):
    decision = interrupt({
        "status": "PENDING_HUMAN_APPROVAL",
        "message": "Human approval is required before publishing.",
        "draft_report": state["draft_report"],
        "sources_cited": state["sources_cited"],
    })

    if not isinstance(decision, dict):
        decision = {"action": "reject"}

    action = decision.get("action", "reject").lower()
    approver = decision.get("approver", "")

    if action == "publish" and approver.strip():
        return {
            "status": "PUBLISHED",
            "human_decision": "publish",
            "final_report": state["draft_report"],
        }

    return {
        "status": "REJECTED_BY_HUMAN",
        "human_decision": "reject",
    }


def max_revisions_node(state: AgentState):
    return {"status": "REJECTED_BY_REVIEWER"}


def build_graph():
    builder = StateGraph(AgentState)

    builder.add_node("analyst", analyst_node)
    builder.add_node("reviewer", reviewer_node)
    builder.add_node("pre_publish", pre_publish_node)
    builder.add_node("max_revisions", max_revisions_node)

    builder.add_edge(START, "analyst")
    builder.add_edge("analyst", "reviewer")

    builder.add_conditional_edges(
        "reviewer",
        route_after_review,
        {
            "approved": "pre_publish",
            "revise": "analyst",
            "max_revisions": "max_revisions",
        },
    )

    builder.add_edge("pre_publish", END)
    builder.add_edge("max_revisions", END)

    return builder


async def main():
    if len(sys.argv) < 3:
        print("Usage:")
        print("  python workflow_graph.py start THREAD_ID")
        print("  python workflow_graph.py resume THREAD_ID publish APPROVER")
        print("  python workflow_graph.py resume THREAD_ID reject")
        return

    action = sys.argv[1].lower()
    thread_id = sys.argv[2]

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    async with AsyncSqliteSaver.from_conn_string(
        str(DB_PATH)
    ) as checkpointer:

        graph = build_graph().compile(
            checkpointer=checkpointer
        )

        if action == "start":
            previous = await graph.aget_state(config)

            if previous.values:
                print("THREAD_ALREADY_EXISTS")
                print("Use a new thread ID or resume the existing one.")
                return

            result = await graph.ainvoke(
                {
                    "reviewer_feedback": "",
                    "iteration_count": 0,
                    "approval_status": False,
                },
                config=config,
            )

        elif action == "resume":
            if len(sys.argv) < 4:
                print("Specify publish or reject.")
                return

            previous = await graph.aget_state(config)

            if not previous.interrupts:
                print("NO_PENDING_HUMAN_APPROVAL")
                return

            human_action = sys.argv[3].lower()
            approver = " ".join(sys.argv[4:]).strip()

            if human_action not in ("publish", "reject"):
                print("Invalid action. Use publish or reject.")
                return

            if human_action == "publish" and not approver:
                print("An approver name is required.")
                return

            result = await graph.ainvoke(
                Command(resume={
                    "action": human_action,
                    "approver": approver,
                }),
                config=config,
            )

        else:
            print("Invalid command. Use start or resume.")
            return

        state = await graph.aget_state(config)

        if state.interrupts:
            print("\nPENDING_HUMAN_APPROVAL")
            print("Thread ID:", thread_id)
            print("Iterations:", state.values.get("iteration_count"))
            print("Reviewer approved:", state.values.get("approval_status"))
            return

        print("\n====== WORKFLOW RESULT ======")
        print("Thread ID:", thread_id)
        print("Iterations:", result.get("iteration_count"))
        print("Reviewer approved:", result.get("approval_status"))
        print("Status:", result.get("status"))
        print("Human decision:", result.get("human_decision"))


if __name__ == "__main__":
    asyncio.run(main())
    
