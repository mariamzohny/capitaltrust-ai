
"""Test HITL persistence across separate Python processes."""

import asyncio
import sys
from pathlib import Path

from langgraph.graph import StateGraph, START, END
from langgraph.types import Command, interrupt
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver

from state_schema import AgentState


DB_PATH = Path(__file__).resolve().parents[1] / "hitl_restart_test.sqlite"
THREAD_ID = "hitl-restart-001"


def pre_publish(state: AgentState):
    decision = interrupt({
        "status": "PENDING_HUMAN_APPROVAL",
        "draft_report": state["draft_report"],
    })

    if decision.get("action") == "publish":
        return {
            "status": "PUBLISHED",
            "human_decision": "publish",
            "final_report": state["draft_report"],
        }

    return {
        "status": "REJECTED_BY_HUMAN",
        "human_decision": "reject",
    }


async def main():
    action = sys.argv[1] if len(sys.argv) > 1 else "start"

    builder = StateGraph(AgentState)
    builder.add_node("pre_publish", pre_publish)
    builder.add_edge(START, "pre_publish")
    builder.add_edge("pre_publish", END)

    config = {"configurable": {"thread_id": THREAD_ID}}

    async with AsyncSqliteSaver.from_conn_string(str(DB_PATH)) as saver:
        graph = builder.compile(checkpointer=saver)

        if action == "start":
            await graph.ainvoke(
                {
                    "draft_report": "Demo financial report",
                    "approval_status": True,
                },
                config=config
            )

            state = await graph.aget_state(config)
            print("PENDING_HUMAN_APPROVAL:", bool(state.interrupts))

        elif action == "resume":
            state = await graph.aget_state(config)

            if not state.interrupts:
                print("ERROR: No pending approval found.")
                return

            await graph.ainvoke(
                Command(resume={"action": "publish"}),
                config=config
            )

            state = await graph.aget_state(config)
            print("Final status:", state.values["status"])
            print("Human decision:", state.values["human_decision"])


if __name__ == "__main__":
    asyncio.run(main())
