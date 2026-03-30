# Multi-Agent LangGraph 🤖🧠

A production-ready multi-agent workflow system built with LangGraph and Langfuse observability, designed for corporate environments.

## Overview

Complex tasks require more than a single AI call. This system orchestrates multiple specialized agents that collaborate to produce high-quality results — with full observability of every step, cost, and latency.

## Architecture
```
User Task
    ↓
Orchestrator Agent
(decides the plan)
    ↓
┌───────────────────┐
│  RESEARCH path    │ → Researcher Agent → Writer Agent
│  ANALYZE path     │ → Analyst Agent   → Writer Agent  
│  WRITE path       │ → Writer Agent
└───────────────────┘
    ↓
Final Answer + Langfuse Traces
```

## Agents

| Agent | Responsibility |
|-------|---------------|
| **Orchestrator** | Analyzes the task and decides which agents to invoke |
| **Researcher** | Gathers relevant information and key facts |
| **Analyst** | Processes data and extracts insights |
| **Writer** | Composes the final structured answer |

## Features

- 🤖 **Multi-agent orchestration** — specialized agents collaborate on complex tasks
- 🧠 **Intelligent routing** — orchestrator decides the optimal path per task
- 📊 **Full observability** — every agent call traced in Langfuse with latency and cost
- 🔍 **Token tracking** — monitor exact costs per request in production
- 🚀 **REST API** — clean FastAPI interface with auto-generated docs
- 🔒 **Secure** — API keys managed via environment variables

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Agent Orchestration | LangGraph |
| LLM | OpenAI GPT-4o-mini |
| Observability | Langfuse |
| API | FastAPI + Uvicorn |
| Validation | Pydantic v2 |

## Getting Started

### Prerequisites

- Python 3.11+
- OpenAI API key
- Langfuse account (free at cloud.langfuse.com)

### Installation

1. Clone the repository
```bash
git clone https://github.com/Pablo4costa/multi-agent-langgraph.git
cd multi-agent-langgraph
```

2. Create and activate virtual environment
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
source venv/bin/activate       # Linux/Mac
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Configure environment variables
```bash
cp .env.example .env
# Edit .env and add your API keys
```

5. Start the server
```bash
uvicorn app.main:app --reload
```

6. Open API docs
```
http://127.0.0.1:8000/docs
```

## API Endpoints

### POST /api/v1/run
Run the multi-agent workflow on a task.
```json
{
  "user_id": "user-001",
  "task": "What are the main benefits of implementing DevOps practices in a corporate environment?"
}
```

Response:
```json
{
  "final_answer": "...",
  "plan": "Gather information on DevOps benefits...",
  "steps_taken": [
    "Orchestrator decided: RESEARCH - ...",
    "Researcher completed research: 4094 chars",
    "Writer completed final answer: 4129 chars"
  ],
  "next_step": "RESEARCH"
}
```

## Observability with Langfuse

Every workflow execution is traced in Langfuse with:
- **Latency** per agent and total
- **Token usage** broken down by prompt and completion
- **Cost** per request in USD
- **Full prompt and response** for each agent call
- **Graph visualization** of the agent flow

## How It Works

1. **User submits a task** via REST API
2. **Orchestrator analyzes** the task and decides: RESEARCH, ANALYZE, or WRITE
3. **Specialized agent executes** the assigned step
4. **Writer composes** the final answer using all gathered context
5. **Langfuse records** the complete trace with costs and latency

## Project Structure
```
multi-agent-langgraph/
├── app/
│   ├── main.py
│   ├── agents/
│   │   ├── orchestrator.py
│   │   ├── researcher.py
│   │   ├── analyst.py
│   │   └── writer.py
│   ├── graph/
│   │   ├── state.py
│   │   └── workflow.py
│   └── api/
│       └── routes.py
├── tests/
│   └── test_workflow.py
├── .env.example
├── requirements.txt
└── README.md
```

## License

MIT