<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=30&pause=1000&color=6366F1&center=true&vCenter=true&width=700&lines=Kaggle+Capstone+AI+Agent+%F0%9F%A4%96;Startup+Validator+%2B+Talent+Intelligence;5-Agent+LangGraph+Orchestration;Powered+by+Groq+%C2%B7+LangGraph+%C2%B7+Gradio" alt="Typing SVG" />

<br/>

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![LangGraph](https://img.shields.io/badge/LangGraph-Multi--Agent-6366F1?style=for-the-badge&logo=graphql&logoColor=white)](https://github.com/langchain-ai/langgraph)
[![Groq](https://img.shields.io/badge/Groq-LLaMA%203.3%2070B-F55036?style=for-the-badge&logo=groq&logoColor=white)](https://groq.com)
[![Gradio](https://img.shields.io/badge/Gradio-UI-FF7C00?style=for-the-badge&logo=gradio&logoColor=white)](https://gradio.app)
[![License](https://img.shields.io/badge/License-MIT-10B981?style=for-the-badge)](LICENSE)

<br/>

> **Two production-grade AI systems in one capstone:**  
> A **5-agent Startup Validator** that performs deep market intelligence,  
> and an **AI-Powered Candidate Discovery Engine** for talent ranking.

---

</div>

## 📋 Table of Contents

- [🚀 Overview](#-overview)
- [🧠 System 1 — Startup Validator Agent](#-system-1--startup-validator-agent)
- [🎯 System 2 — Candidate Discovery Engine](#-system-2--candidate-discovery-engine)
- [🏗️ Architecture](#%EF%B8%8F-architecture)
- [⚡ Tech Stack](#-tech-stack)
- [🔧 Setup & Installation](#-setup--installation)
- [▶️ Running the App](#%EF%B8%8F-running-the-app)
- [📁 Project Structure](#-project-structure)
- [🔑 Environment Variables](#-environment-variables)
- [📊 Scoring Methodology](#-scoring-methodology)

---

## 🚀 Overview

This repository is the capstone project submission for the **Kaggle AI Agent Challenge**. It demonstrates advanced agentic AI patterns including:

- 🤖 **Multi-agent orchestration** with LangGraph state machines
- 🌐 **Real-time web search** augmentation via Tavily
- 📊 **Multi-signal scoring engines** with anti-gaming logic
- 🎨 **Production-quality UI** with Gradio + custom dark-mode CSS

---

## 🧠 System 1 — Startup Validator Agent

> *"Give me a startup idea, I'll tell you if it'll survive."*

A sequential **5-agent pipeline** built with LangGraph that takes any startup idea and returns a comprehensive validation report — complete with market data, competitor analysis, risk profile, and a strategic roadmap.

### 🔁 Agent Pipeline

```
Startup Idea ──►  Market Researcher
                       │
                       ▼
                 Competitor Analyst
                       │
                       ▼
                   Risk Assessor
                       │
                       ▼
               Business Strategist
                       │
                       ▼
               Report Compiler  ──►  📄 Final Validation Report
```

### 🤖 Agent Breakdown

| Agent | Role | Tools Used |
|-------|------|-----------|
| **Market Researcher** | Market size, trends, TAM/SAM, opportunity scoring | Tavily Search + LLaMA 3.3 70B |
| **Competitor Analyst** | Top 5 competitors, white spaces, differentiation | Tavily Search + LLaMA 3.3 70B |
| **Risk Assessor** | Market, execution, financial & regulatory risks | LLaMA 3.3 70B |
| **Business Strategist** | Revenue models, GTM, MVP, 12-month roadmap | LLaMA 3.3 70B |
| **Report Compiler** | Executive-level validation report with verdict | LLaMA 3.3 70B |

### 📄 Output Report Sections

```
┌─────────────────────────────────────────────┐
│         STARTUP VALIDATION REPORT           │
├─────────────────────────────────────────────┤
│  Executive Summary                          │
│  Market Opportunity                         │
│  Competitive Landscape                      │
│  Risk Profile                               │
│  Strategic Recommendations (Top 5)          │
│  Final Verdict: PURSUE / CAUTION / AVOID    │
│  Scores: Market / Competitive / Feasibility │
└─────────────────────────────────────────────┘
```

---

## 🎯 System 2 — Candidate Discovery Engine

> *"Find the right engineer, not the best keyword-stuffer."*

An **AI-powered talent ranking system** for the Redrob India.Runs Data & AI Challenge. It scores candidates across 5 dimensions with built-in anti-keyword-stuffing logic, displayed via a slick dark-mode Gradio UI.

### 🏆 Target Role

```
Senior AI Engineer — Founding Team @ Redrob AI
Pune / Noida, India  ·  5–9 Years  ·  Full-time
```

### 📊 Ranking Controls

The interactive Gradio UI lets you:
- 🔢 Set **Top N Candidates** (5–50)
- 📅 Filter by **Min/Max Years of Experience**
- 🚀 **Boost** candidates with high availability signals
- 📥 **Export** ranked results as CSV

---

## 🏗️ Architecture

```
┌──────────────────────────────────────────────────────────┐
│                    SYSTEM ARCHITECTURE                    │
├─────────────────────────┬────────────────────────────────┤
│  Startup Validator      │  Candidate Discovery           │
├─────────────────────────┴────────────────────────────────┤
│                                                          │
│  agents/graph.py                app.py                   │
│  ┌──────────────────┐          ┌──────────────────────┐  │
│  │  LangGraph       │          │  Gradio UI           │  │
│  │  StateGraph      │          │  Dark-mode CSS       │  │
│  │                  │          │  Score Engine        │  │
│  │  5 LLM Agents    │          │  CSV Export          │  │
│  │  Tavily Search   │          │  5-dim Scoring       │  │
│  └──────────────────┘          └──────────────────────┘  │
│           │                              │                │
│           └──────────┬───────────────────┘               │
│                      ▼                                    │
│             Groq API (LLaMA 3.3 70B)                     │
│             Tavily Search API                             │
│             Google Gemini API                            │
└──────────────────────────────────────────────────────────┘
```

---

## ⚡ Tech Stack

<div align="center">

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Orchestration** | [LangGraph](https://github.com/langchain-ai/langgraph) | Multi-agent state machine |
| **LLM Backbone** | Groq · LLaMA 3.3 70B | Fast, free-tier inference |
| **Web Search** | Tavily Search API | Real-time market intelligence |
| **UI Framework** | Gradio | Interactive demo interface |
| **Styling** | Custom CSS + Inter font | Dark-mode premium design |
| **AI APIs** | Google Gemini · OpenAI | Extended AI capabilities |
| **Data Format** | JSON / JSONL | Candidate dataset |

</div>

---

## 🔧 Setup & Installation

### Prerequisites

- Python **3.11+**
- `pip` package manager
- API keys (see [Environment Variables](#-environment-variables))

### 1. Clone the Repository

```bash
git clone https://github.com/saiteja00743/Kaggle-capstone-Project-Ai-Agnet-.git
cd Kaggle-capstone-Project-Ai-Agnet-
```

### 2. Create Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install gradio langchain langgraph langchain-groq langchain-community \
            python-dotenv tavily-python openai google-generativeai
```

### 4. Configure Environment

```bash
# Copy the example and fill in your keys
cp .env.example .env
```

---

## ▶️ Running the App

### Candidate Discovery UI (Gradio)

```bash
python app.py
```

Open your browser at **[http://localhost:7861](http://localhost:7861)**

### Startup Validator Agent

```python
from agents.graph import validate_startup

result = validate_startup(
    idea="AI-powered legal document review SaaS",
    target_market="Law firms and corporate legal teams",
    country="India"
)

print(result["final_report"])
```

---

## 📁 Project Structure

```
Kaggle-capstone-Project-Ai-Agnet-/
│
├── 📄 app.py                    # Gradio UI — Candidate Discovery Engine
│   ├── CSS                      # Dark-mode design system
│   ├── Scoring engine           # 5-dim multi-signal ranking
│   ├── HTML renderers           # Candidate cards with score bars
│   └── CSV export               # Download ranked results
│
├── 🤖 agents/
│   ├── __init__.py
│   └── graph.py                 # LangGraph 5-agent pipeline
│       ├── market_researcher    # Agent 1: Market intelligence
│       ├── competitor_analyst   # Agent 2: Competitive mapping
│       ├── risk_assessor        # Agent 3: Risk evaluation
│       ├── business_strategist  # Agent 4: Strategy formulation
│       └── report_compiler      # Agent 5: Executive reporting
│
├── 🔧 debug.py                  # Debug utilities
├── 🔧 fix_emoji.py              # Emoji encoding fixer
├── 📋 .gitignore                # Excludes secrets & cache
├── 🔒 .env                      # API keys (NOT committed)
└── 📖 README.md                 # You are here
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root with the following keys:

```env
# Google Gemini API
GOOGLE_API_KEY=your_google_api_key_here

# OpenAI API (optional, for extended capabilities)
OPENAI_API_KEY=your_openai_api_key_here

# Tavily Search (for real-time web research)
TAVILY_API_KEY=your_tavily_api_key_here

# Groq (LLaMA 3.3 70B — free tier, ultra fast)
GROQ_API_KEY=your_groq_api_key_here
```

> ⚠️ **Never commit your `.env` file.** It is already in `.gitignore`.

| API | Free Tier | Get Key |
|-----|-----------|---------|
| **Groq** | ✅ Yes (generous limits) | [console.groq.com](https://console.groq.com) |
| **Tavily** | ✅ Yes (1000 req/month) | [tavily.com](https://tavily.com) |
| **Google Gemini** | ✅ Yes | [aistudio.google.com](https://aistudio.google.com) |
| **OpenAI** | ❌ Paid | [platform.openai.com](https://platform.openai.com) |

---

## 📊 Scoring Methodology

The Candidate Discovery Engine uses a **5-component weighted scoring system**:

```
Final Score = (
    Skills Match    × 0.35 +   ← Core AI/tech skills taxonomy
    Career Fit      × 0.30 +   ← Trajectory, company quality, role relevance
    Experience Years× 0.15 +   ← Years in relevant domain
    Education       × 0.05     ← Degree, institution tier
) × Behavioral Multiplier (0.3x – 1.3x)
```

### 🎯 Behavioral Signal Multiplier

The multiplier boosts or penalizes candidates based on:

| Signal | Impact |
|--------|--------|
| Last active < 30 days | ⬆️ Positive boost |
| Recruiter response rate > 80% | ⬆️ Positive boost |
| Interview completion rate | ⬆️ Positive boost |
| GitHub activity (commits, stars) | ⬆️ Positive boost |
| Inactive 6+ months | ⬇️ Strong penalty |
| Keyword stuffing detected | ⬇️ Anti-spam penalty |

### 🏅 Tier Classification

| Score | Tier | Label |
|-------|------|-------|
| ≥ 0.60 | 🟢 S | Strong Match |
| ≥ 0.40 | 🔵 A | Good Match |
| ≥ 0.20 | 🟡 B | Potential |
| < 0.20 | ⚫ C | Not a Fit |

---

## 🧪 Anti-Keyword-Stuffing Logic

A core feature of the ranking engine — candidates who list AI skills on a Marketing Manager profile are **automatically penalized**:

- Role-skill coherence check against title + company type
- Career trajectory analysis for domain continuity  
- Services-only background detection (consulting ≠ product engineering)
- Recency weighting on skill usage (last used date matters)

---

## 🏆 Challenge Context

This project was built for:

| Challenge | Details |
|-----------|---------|
| **Platform** | Kaggle AI Agent Challenge |
| **Secondary** | Redrob India.Runs Data & AI Challenge |
| **Focus** | Agentic AI, Multi-agent orchestration, Talent Intelligence |
| **Dataset** | 100K candidate pool (India market, Data & AI roles) |

---

<div align="center">

### Built with ❤️ for the Kaggle AI Agent Challenge

[![GitHub](https://img.shields.io/badge/View_on_GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/saiteja00743/Kaggle-capstone-Project-Ai-Agnet-)

*LangGraph · Groq · LLaMA 3.3 · Tavily · Gradio · Python*

</div>
