
## What It Does
1. You chat with the agent and tell it about yourself once (experience, skills, education, projects…).
2. Paste any job description.
3. Say “resume”, “cover letter”, or “both”.
4. Get a perfectly tailored, ATS-optimized resume and/or cover letter instantly.
5. Close the app and come back weeks later → it still remembers everything about you!

All of this is powered by a real **LangGraph** stateful graph with nodes, conditional edges, and persistent memory — exactly the same architecture used in production agents at big companies.




| LangGraph Concept         | Implemented Here? | Location in Code                              |
|----------------------------------|-------------------|-----------------------------------------------|
| Stateful shared memory (State)   | Yes               | `class State(TypedDict)`                      |
| Nodes                            | Yes               | `profile_collector`, `job_analyzer`, `resume_generator`, … |
| Fixed Edges                      | Yes               | `graph.add_edge(...)`                         |
| Conditional Edges                | Yes               | `route_request` → branches to resume/cover letter |
| Persistent Memory (Checkpointer) | Yes               | `MemorySaver()` + `thread_id`                 |
| Human-in-the-Loop                | Yes               | Interactive profile collection via chat       |
| Ready for Cycles/Loops           | Ready             | Easy to add feedback → regenerate loop        |

This is production-grade agent architecture.

## Tech Stack
- LangGraph (LangChain)
- OpenAI / Grok / Anthropic (any LLM via LangChain)
- Streamlit (chat UI)
- MemorySaver checkpointer (persists conversations forever)
- Pydantic + TypedDict for strong typing

## How to Run Locally

```bash
# 1. Clone
git clone https://github.com/yourusername/resumeforge-langgraph.git
cd resumeforge-langgraph

# Project Name  
**ResumeForge – Intelligent Job Application Agent with LangGraph**

### Short Description (perfect for GitHub/Twitter/LinkedIn)  
An advanced, stateful AI agent built with **LangGraph** that tailors your resume and cover letter to any job description in seconds.  
It remembers your full professional profile forever (thanks to persistent memory), analyzes the target job, and generates perfectly matched, ATS-friendly documents — all through a friendly chat interface.

### README.md (copy-paste ready)

```markdown
# ResumeForge – Intelligent Job Application Agent with LangGraph 🚀

[![LangGraph](https://img.shields.io/badge/Powered%20by-LangGraph-blue)](https://github.com/langchain-ai/langgraph)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## What It Does
1. You chat with the agent and tell it about yourself once (experience, skills, education, projects…).
2. Paste any job description.
3. Say “resume”, “cover letter”, or “both”.
4. Get a perfectly tailored, ATS-optimized resume and/or cover letter instantly.
5. Close the app and come back weeks later → it still remembers everything about you!

All of this is powered by a real **LangGraph** stateful graph with nodes, conditional edges, and persistent memory — exactly the same architecture used in production agents at big companies.

## Live Demo (Streamlit)
![demo](assets/demo.gif)

## Why This Project Is Special (Perfect for Assignments / Portfolio)
This is not just another LangChain agent — it demonstrates every core concept of **LangGraph**:

| LangGraph Concept         | Implemented Here? | Location in Code                              |
|----------------------------------|-------------------|-----------------------------------------------|
| Stateful shared memory (State)   | Yes               | `class State(TypedDict)`                      |
| Nodes                            | Yes               | `profile_collector`, `job_analyzer`, `resume_generator`, … |
| Fixed Edges                      | Yes               | `graph.add_edge(...)`                         |
| Conditional Edges                | Yes               | `route_request` → branches to resume/cover letter |
| Persistent Memory (Checkpointer) | Yes               | `MemorySaver()` + `thread_id`                 |
| Human-in-the-Loop                | Yes               | Interactive profile collection via chat       |
| Ready for Cycles/Loops           | Ready             | Easy to add feedback → regenerate loop        |

This is production-grade agent architecture.

## Tech Stack
- LangGraph (LangChain)
- OpenAI / Grok / Anthropic (any LLM via LangChain)
- Streamlit (chat UI)
- MemorySaver checkpointer (persists conversations forever)
- Pydantic + TypedDict for strong typing

## How to Run Locally

```bash
# 1. Clone
git clone https://github.com/yourusername/resumeforge-langgraph.git
cd resumeforge-langgraph

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set your API key (OpenAI, Anthropic, Grok, etc.)
export OPENAI_API_KEY=your_key_here

# 4. Run
streamlit run app.py