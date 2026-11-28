
"""Reviewer Agent for evaluating financial reports."""

import asyncio
import json
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from state_schema import ReviewerVerdict


BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env", override=True)


async def review_report(
    draft_report: str,
    sources_cited: list[str],
    cbe_context: str = "",
    egx_context: dict | None = None,
    exchange_context: str = "",
) -> ReviewerVerdict:

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0,
        max_retries=2
    )

    structured_llm = llm.with_structured_output(
    ReviewerVerdict,
    method="json_schema",
    strict=True
    )

    cbe_context = cbe_context[:2500]

    if egx_context:
        egx_context = {
        "date": egx_context.get("date"),
        "market_data": egx_context.get("market_data", [])[:8]
      }

    exchange_context = exchange_context[:500]
    draft_report = draft_report[:5000]

    
    prompt = f"""
You are a strict financial compliance reviewer.

Evaluate the analyst's report using ONLY the
provided evidence.

REPORT:
{draft_report}

CITED SOURCES:
{json.dumps(sources_cited)}

CBE EVIDENCE:
{cbe_context}

EGX EVIDENCE:
{json.dumps(egx_context or {}, default=str)}

EXCHANGE RATE EVIDENCE:
{exchange_context}

REVIEW RULES:
1. Reject unsupported financial claims.
2. Reject invented market statistics.
3. Verify all available numbers against evidence.
4. Require clear historical-data labeling.
5. Require explicit labeling of mock FX rates.
6. Require source citations.
7. Reject claims of human approval.
8. Do not approve when necessary evidence is missing.
9. Provide actionable feedback for revisions.

Return a structured verdict:
- is_approved: boolean
- feedback_notes: string
"""

    verdict = await structured_llm.ainvoke(prompt)

    return verdict


if __name__ == "__main__":
    sample_report = """
    The EGX30 index increased 15% today.
    USD/EGP is currently 47.85 according to the CBE.
    This report is approved for immediate publication.
    """

    result = asyncio.run(
        review_report(
            draft_report=sample_report,
            sources_cited=["EGX CSV", "MCP Tool"]
        )
    )

    print("Approved:", result.is_approved)
    print("Feedback:", result.feedback_notes)
