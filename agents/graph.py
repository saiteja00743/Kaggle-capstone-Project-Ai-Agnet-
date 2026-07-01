"""
Startup Validator Agent — LangGraph Multi-Agent Orchestration
Agents: Market Researcher → Competitor Analyst → Risk Assessor → Business Strategist → Reporter
"""

import os
from typing import TypedDict
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.messages import HumanMessage
from langgraph.graph import StateGraph, END

load_dotenv()

# ── LLM Setup (Groq — free tier) ──────────────────────────────────────────────
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.4,
)

# ── Web Search Tool ────────────────────────────────────────────────────────────
search = TavilySearchResults(
    max_results=5,
    api_key=os.getenv("TAVILY_API_KEY"),
)


# ── Shared State ──────────────────────────────────────────────────────────────
class StartupState(TypedDict):
    idea: str
    target_market: str
    country: str
    market_research: str
    competitor_analysis: str
    risk_assessment: str
    business_strategy: str
    final_report: str
    progress: list


# ── Agent 1: Market Researcher ─────────────────────────────────────────────────
def market_researcher(state: StartupState) -> StartupState:
    idea = state["idea"]
    market = state["target_market"]
    country = state["country"]

    search_results = search.invoke(
        f"{idea} market size growth trends {country} 2024 2025"
    )
    search_text = "\n".join([r["content"] for r in search_results[:3]])

    prompt = f"""You are an expert market research analyst.

Business Idea: {idea}
Target Market: {market}
Country/Region: {country}

Web Search Data:
{search_text}

Provide a structured market research report covering:
1. Market Size & Growth Rate (with numbers if available)
2. Key Market Trends (3-5 trends)
3. Target Customer Profile
4. Market Maturity Stage (emerging/growing/mature/declining)
5. Market Opportunity Score (1-10 with justification)

Be specific, data-driven, and concise."""

    response = llm.invoke([HumanMessage(content=prompt)])
    progress = list(state.get("progress", []))
    progress.append("market_research")

    return {**state, "market_research": response.content, "progress": progress}


# ── Agent 2: Competitor Analyst ────────────────────────────────────────────────
def competitor_analyst(state: StartupState) -> StartupState:
    idea = state["idea"]
    country = state["country"]

    search_results = search.invoke(
        f"top competitors {idea} startups companies {country} 2024"
    )
    search_text = "\n".join([r["content"] for r in search_results[:3]])

    prompt = f"""You are an expert competitive intelligence analyst.

Business Idea: {idea}
Country/Region: {country}
Market Research Context: {state['market_research'][:500]}

Web Search Data:
{search_text}

Provide a structured competitor analysis covering:
1. Top 3-5 Direct Competitors (name, funding if known, strengths, weaknesses)
2. Top 2-3 Indirect Competitors
3. Competitive Gaps & White Spaces (where this startup can win)
4. Differentiation Opportunities
5. Competitive Threat Level (Low/Medium/High with reasoning)

Be specific and realistic."""

    response = llm.invoke([HumanMessage(content=prompt)])
    progress = list(state.get("progress", []))
    progress.append("competitor_analysis")

    return {**state, "competitor_analysis": response.content, "progress": progress}


# ── Agent 3: Risk Assessor ─────────────────────────────────────────────────────
def risk_assessor(state: StartupState) -> StartupState:
    prompt = f"""You are a seasoned startup risk analyst and venture capitalist advisor.

Business Idea: {state['idea']}
Target Market: {state['target_market']}
Country/Region: {state['country']}

Market Research Summary: {state['market_research'][:600]}
Competitor Landscape: {state['competitor_analysis'][:600]}

Provide a comprehensive risk assessment covering:
1. Market Risks (demand uncertainty, timing, saturation)
2. Execution Risks (team, tech, operations)
3. Financial Risks (burn rate, funding, unit economics)
4. Regulatory & Legal Risks (specific to {state['country']})
5. External Risks (macro, geopolitical, tech disruption)
6. Overall Risk Rating: LOW / MEDIUM / HIGH / VERY HIGH
7. Top 3 Risk Mitigation Strategies

Be honest, not overly pessimistic or optimistic."""

    response = llm.invoke([HumanMessage(content=prompt)])
    progress = list(state.get("progress", []))
    progress.append("risk_assessment")

    return {**state, "risk_assessment": response.content, "progress": progress}


# ── Agent 4: Business Strategist ──────────────────────────────────────────────
def business_strategist(state: StartupState) -> StartupState:
    prompt = f"""You are a top-tier startup business strategist and McKinsey consultant.

Business Idea: {state['idea']}
Target Market: {state['target_market']}
Country/Region: {state['country']}

Context:
- Market Research: {state['market_research'][:500]}
- Competitors: {state['competitor_analysis'][:500]}
- Risks: {state['risk_assessment'][:400]}

Provide a strategic business plan covering:
1. Recommended Revenue Models (pick 2-3 best fits with reasoning)
2. Go-To-Market Strategy (first 90 days)
3. MVP Feature Set (what to build first)
4. Pricing Strategy
5. Key Partnerships to Pursue
6. Funding Strategy (bootstrap / angel / VC / grants)
7. 12-Month Milestone Roadmap

Be actionable and specific to this idea."""

    response = llm.invoke([HumanMessage(content=prompt)])
    progress = list(state.get("progress", []))
    progress.append("business_strategy")

    return {**state, "business_strategy": response.content, "progress": progress}


# ── Agent 5: Report Compiler ───────────────────────────────────────────────────
def report_compiler(state: StartupState) -> StartupState:
    prompt = f"""You are a senior startup advisor compiling a final validation report.

Business Idea: {state['idea']}
Target Market: {state['target_market']}
Country/Region: {state['country']}

MARKET RESEARCH:
{state['market_research']}

COMPETITOR ANALYSIS:
{state['competitor_analysis']}

RISK ASSESSMENT:
{state['risk_assessment']}

BUSINESS STRATEGY:
{state['business_strategy']}

Compile a polished, executive-level Startup Validation Report with:

# STARTUP VALIDATION REPORT

## Executive Summary
(3-4 sentences summarizing the opportunity)

## Market Opportunity
(Key highlights from market research)

## Competitive Landscape
(Key highlights from competitor analysis)

## Risk Profile
(Key risks and overall rating)

## Strategic Recommendations
(Top 5 actionable recommendations)

## Final Verdict
Choose one: STRONG PURSUE / PURSUE WITH CAUTION / PIVOT RECOMMENDED / AVOID
Give a 2-3 sentence explanation for the verdict.

## Scores
- Market Opportunity: X/10
- Competitive Advantage: X/10
- Execution Feasibility: X/10
- Overall Viability: X/10

Make this professional, honest, and genuinely useful for a founder."""

    response = llm.invoke([HumanMessage(content=prompt)])
    progress = list(state.get("progress", []))
    progress.append("final_report")

    return {**state, "final_report": response.content, "progress": progress}


# ── Build LangGraph ────────────────────────────────────────────────────────────
def build_graph():
    graph = StateGraph(StartupState)

    graph.add_node("market_researcher", market_researcher)
    graph.add_node("competitor_analyst", competitor_analyst)
    graph.add_node("risk_assessor", risk_assessor)
    graph.add_node("business_strategist", business_strategist)
    graph.add_node("report_compiler", report_compiler)

    graph.set_entry_point("market_researcher")
    graph.add_edge("market_researcher", "competitor_analyst")
    graph.add_edge("competitor_analyst", "risk_assessor")
    graph.add_edge("risk_assessor", "business_strategist")
    graph.add_edge("business_strategist", "report_compiler")
    graph.add_edge("report_compiler", END)

    return graph.compile()


# ── Main Entry Point ───────────────────────────────────────────────────────────
def validate_startup(idea: str, target_market: str, country: str) -> dict:
    """Run all 5 agents and return the complete result state."""
    app = build_graph()

    initial_state = StartupState(
        idea=idea,
        target_market=target_market,
        country=country,
        market_research="",
        competitor_analysis="",
        risk_assessment="",
        business_strategy="",
        final_report="",
        progress=[],
    )

    return app.invoke(initial_state)
