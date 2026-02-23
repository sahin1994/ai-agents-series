# Blog 5: Your First AI Agent in Python — Building a ReAct Agent from Scratch

> **Part 5 of 42** | [AI Agents from Basics to Advanced](../../README.md)

📖 **Read the full blog post on Medium:** [Link coming soon]

---

## What You'll Build

A working ReAct agent in ~80 lines of Python with **zero framework dependencies**.

```
User: What is the square root of the year Alan Turing was born?

[Thought] I need to look up Alan Turing's birth year.
[Action]  search_wikipedia
[Input]   Alan Turing
[Observation] Alan Turing (23 June 1912 – 7 June 1954) was an English mathematician...

[Thought] He was born in 1912. Now I'll compute sqrt(1912).
[Action]  calculate
[Input]   sqrt(1912)
[Observation] 43.7267

[Thought] I have all the information I need.
[Final Answer] Alan Turing was born in 1912. The square root of 1912 is approximately 43.73.
```

---

## Files

| File | Description |
|------|-------------|
| `agent.py` | The main ReAct loop — the heart of the agent |
| `tools.py` | Tool definitions (calculator + Wikipedia) and the tool registry |
| `parser.py` | Parses the LLM's free-text output into structured fields |
| `requirements.txt` | Python dependencies |
| `.env.example` | Template for your API key |

---

## Quickstart

### 1. Clone the repo

```bash
git clone https://github.com/your-username/ai-agents-series.git
cd ai-agents-series/part1/05_react_agent_from_scratch
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up your API key

```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

### 4. Run the agent

```bash
# Default question (Alan Turing example from the blog)
python agent.py

# Ask your own question
python agent.py --question "What is the capital of France and what is its population squared?"

# Increase the step limit for complex questions
python agent.py --question "Your question here" --max-steps 15
```

---

## How It Works

The agent runs a **Thought → Action → Observation** loop:

```
User Question
     │
     ▼
┌─────────────┐
│  LLM Call   │ ◄────────────────────────┐
└──────┬──────┘                          │
       │                                 │
       ▼                                 │
  Parse Output                           │
       │                                 │
       ├─── Final Answer? ──► Return ✓   │
       │                                 │
       └─── Action? ──► Call Tool ──► Append Observation ──┘
```

The loop repeats until the LLM produces a `Final Answer` or `max_steps` is reached.

---

## Adding a New Tool

1. Define a function in `tools.py` that takes a `str` and returns a `str`
2. Add it to the `TOOLS` dictionary
3. Add a description to `TOOL_DESCRIPTIONS`

That's it. The agent loop doesn't need to change.

```python
# tools.py

def get_current_date(query: str) -> str:
    from datetime import date
    return str(date.today())

TOOLS = {
    "calculate": calculate,
    "search_wikipedia": search_wikipedia,
    "get_current_date": get_current_date,   # ← add here
}

TOOL_DESCRIPTIONS = """
...
3. get_current_date
   - Returns today's date.
   - Action Input: any string (ignored)
"""
```

---

## Key Concepts Covered

- The **ReAct pattern**: Thought → Action → Observation loop
- **Tool registry**: mapping LLM text output to Python functions
- **System prompt engineering**: teaching the LLM an output format
- **LLM output parsing**: extracting structured decisions from free text
- **Conversation history management**: giving the LLM memory of past steps

---

## Next in the Series

- **Blog 6:** Getting Started with LangGraph — Nodes, Edges, and State Machines Explained
- **Blog 11:** Tool-Using Agents with LangGraph — Web Search, Calculator & Code Execution

---

## Series Navigation

← [Blog 4: ReAct, Chain-of-Thought, and Tool Use](../04_react_cot_tool_use/) &nbsp;|&nbsp; [Blog 6: Getting Started with LangGraph](../06_langgraph_intro/) →
