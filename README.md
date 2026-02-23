# Building AI Agents: From Basics to Advanced

A complete, 42-part series on building AI agents in Python — from first principles to production deployment.

**Two parallel tracks:**
- 📘 **Theory blogs** — Mental models, architectures, and concepts (no code)
- 💻 **Tutorial blogs** — Hands-on Python implementations with full working code

📖 **Read the series on Medium:** [Link coming soon]

---

## Series Structure

### Part 1: Foundations

| # | Track | Title | Code |
|---|-------|-------|------|
| 1 | Theory | What Are AI Agents? A Mental Model for 2025 | — |
| 2 | Theory | The Anatomy of an Agent: Perception, Reasoning, Memory & Action | — |
| 3 | Theory | LLMs vs. Agents: What's the Difference and Why It Matters | — |
| 4 | Theory | ReAct, Chain-of-Thought, and Tool Use — The Thinking Patterns Behind Agents | — |
| 5 | Tutorial | **Your First AI Agent in Python** — Building a ReAct Agent from Scratch | [→ code](part1/05_react_agent_from_scratch/) |
| 6 | Tutorial | Getting Started with LangGraph — Nodes, Edges, and State Machines Explained | coming soon |

### Part 2: Core Agent Patterns

| # | Track | Title | Code |
|---|-------|-------|------|
| 7 | Theory | Tool Use & Function Calling: How Agents Interact with the World | — |
| 8 | Theory | Memory in AI Agents: Short-Term, Long-Term, Episodic & Semantic | — |
| 9 | Theory | Planning Strategies: Linear, Tree-of-Thought, and Multi-Step Reasoning | — |
| 10 | Theory | Agent Loops: The Observe → Think → Act Cycle in Depth | — |
| 11 | Tutorial | Tool-Using Agents with LangGraph — Web Search, Calculator & Code Execution | coming soon |
| 12 | Tutorial | Adding Memory to Your Agent — In-Memory, Vector Store & Persistent Memory | coming soon |
| 13 | Tutorial | Building a Planning Agent — Task Decomposition with LangGraph | coming soon |

### Part 3: Multi-Agent Systems

| # | Track | Title | Code |
|---|-------|-------|------|
| 14 | Theory | Multi-Agent Systems: Why One Agent Is Never Enough | — |
| 15 | Theory | Agent Roles & Specialization: Orchestrators, Workers, and Validators | — |
| 16–42 | ... | More coming soon | — |

---

## Quickstart

```bash
git clone https://github.com/your-username/ai-agents-series.git
cd ai-agents-series

# Navigate to any tutorial
cd part1/05_react_agent_from_scratch
pip install -r requirements.txt
cp .env.example .env   # add your API key
python agent.py
```

---

## Repo Structure

```
ai-agents-series/
├── README.md                          ← you are here
└── part1/
    ├── 05_react_agent_from_scratch/   ← Blog 5 (available now)
    │   ├── agent.py
    │   ├── tools.py
    │   ├── parser.py
    │   ├── requirements.txt
    │   ├── .env.example
    │   └── README.md
    └── 06_langgraph_intro/            ← coming soon
```

---

## Prerequisites

- Python 3.10+
- OpenAI API key (or Anthropic — tutorials note where you can swap)
- Basic Python knowledge

---

## About the Series

This series was designed with one philosophy: **understand before you abstract**. Before using LangChain, you'll build the loop it wraps. Before using LangGraph, you'll understand the state machine it provides. By the time you reach advanced topics like multi-agent orchestration, you'll have a mental model grounded in code you actually wrote.

---

## License

MIT — use the code freely for learning and building.
