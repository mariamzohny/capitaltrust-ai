
"""Financial Analyst Agent using Groq, RAG, EGX, and MCP."""

import asyncio
import json
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from rag_pipeline import (
    build_vector_database,
    search_with_tracing
)
from egx_analyzer import analyze_egx
from mcp_tools import load_exchange_tools


BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")


async def generate_financial_report(feedback=""):
    # Step 1: Retrieve CBE guidelines
    vectorstore = build_vector_database()

    query = (
        "CBE monetary policy interest rates, "
        "foreign exchange policy and AI compliance"
    )

    documents = search_with_tracing(
        vectorstore, query, k=3
    )

    cbe_context = "\n\n".join(
        doc.page_content for doc in documents
    )

    # Step 2: Analyze historical EGX data
    egx_data = analyze_egx()

    # Step 3: Call the MCP exchange-rate tool
    tools = await load_exchange_tools()

    rate_tool = next(
        tool for tool in tools
        if tool.name == "fetch_egp_rate"
    )

    exchange_rate = await rate_tool.ainvoke(
        {"base_currency": "USD"}
    )

    # Step 4: Initialize Groq
    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0,
        max_retries=2
    )

    # Step 5: Build the financial report
    prompt = f"""
You are a financial analyst at CapitalTrust Securities.

Create a professional financial market briefing
using ONLY the supplied evidence.

CBE GUIDELINES:
{cbe_context}

HISTORICAL EGX DATA:
{json.dumps(egx_data, default=str)}

EXCHANGE RATE TOOL RESPONSE:
{str(exchange_rate)}

REVIEWER FEEDBACK:
{feedback if feedback else "None"}

Requirements:
1. Summarize the supplied CBE monetary policy guidelines.
2. Analyze EGX market movements using actual CSV values.
3. Include the USD/EGP exchange rate from the MCP tool.
4. Clearly label the exchange rate as MOCK data.
5. State that EGX data is historical, not live.
6. Do not invent market statistics or regulatory facts.
7. Cite the provided sources.
8. Address reviewer feedback when supplied.
9. Do not provide personalized investment advice.
10. End with: Pending human compliance approval.

Format:
- Executive Summary
- CBE Monetary Policy
- EGX Market Analysis
- Currency Exchange Context
- Risk and Compliance Notes
- Sources
"""

    response = await llm.ainvoke(prompt)

    return {
    "draft_report": response.text,
    "sources_cited": [
        "CBE Monetary Policy Guidelines",
        "EGX Daily Summaries CSV",
        "MCP Mock EGP Exchange Rate"
    ],
    "reviewer_feedback": feedback,
    "approval_status": False,
    "cbe_context": cbe_context,
    "egx_context": egx_data,
    "exchange_context": str(exchange_rate),
    "scratchpad_memory": [],}

if __name__ == "__main__":
    result = asyncio.run(
        generate_financial_report()
    )

    print("\n===== ANALYST FINANCIAL REPORT =====\n")
    print(result["draft_report"])
