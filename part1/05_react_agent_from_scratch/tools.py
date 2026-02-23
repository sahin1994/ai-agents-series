"""
tools.py
--------
Tool definitions for the ReAct agent.

Each tool is a plain Python function that takes a string input and returns a string output.
The TOOLS registry maps tool names (as the LLM will write them) to their functions.
The TOOL_DESCRIPTIONS string is injected into the system prompt so the LLM knows what's available.

Blog 5: Your First AI Agent in Python — Building a ReAct Agent from Scratch
Series: Building AI Agents from Basics to Advanced
"""

import math
import wikipediaapi


# ---------------------------------------------------------------------------
# Tool 1: Calculator
# ---------------------------------------------------------------------------

def calculate(expression: str) -> str:
    """
    Evaluates a mathematical expression and returns the result as a string.

    Supports standard arithmetic, sqrt(), and power (^ or **).
    Uses eval() with a restricted namespace for safety in this tutorial context.
    For production use, replace with a proper expression parser (e.g., sympy).

    Args:
        expression: A math expression string, e.g. "sqrt(1912)" or "3 * 44.7"

    Returns:
        The result as a string, or an error message if evaluation fails.
    """
    try:
        # Normalize common notations the LLM might produce
        expression = expression.strip()
        expression = expression.replace("^", "**")
        expression = expression.replace("sqrt", "math.sqrt")
        expression = expression.replace("pi", "math.pi")
        expression = expression.replace("log", "math.log")
        expression = expression.replace("sin", "math.sin")
        expression = expression.replace("cos", "math.cos")
        expression = expression.replace("tan", "math.tan")

        # Evaluate with math module available but no builtins (security measure)
        result = eval(expression, {"math": math, "__builtins__": {}})
        return str(round(float(result), 4))

    except ZeroDivisionError:
        return "Error: Division by zero."
    except Exception as e:
        return f"Error evaluating expression '{expression}': {str(e)}"


# ---------------------------------------------------------------------------
# Tool 2: Wikipedia Search
# ---------------------------------------------------------------------------

def search_wikipedia(query: str) -> str:
    """
    Searches Wikipedia and returns the first 500 characters of the article summary.

    Returns a descriptive error message if the page doesn't exist,
    so the LLM can decide to rephrase its search rather than silently failing.

    Args:
        query: A search query string, e.g. "Alan Turing" or "Battle of Waterloo"

    Returns:
        The beginning of the Wikipedia article summary, or an error message.
    """
    wiki = wikipediaapi.Wikipedia(
        language="en",
        user_agent="ReActAgentTutorial/1.0 (educational project)"
    )

    page = wiki.page(query.strip())

    if not page.exists():
        return (
            f"No Wikipedia page found for '{query}'. "
            f"Try a different search term or a more specific query."
        )

    # Return the first 500 characters — enough for factual context, not overwhelming
    summary = page.summary[:500]
    if len(page.summary) > 500:
        summary += "..."

    return summary


# ---------------------------------------------------------------------------
# Tool Registry
# ---------------------------------------------------------------------------
# Maps the tool name (exactly as the LLM will write it in "Action:") to the function.
# To add a new tool: (1) define the function above, (2) add it here,
# (3) add its description to TOOL_DESCRIPTIONS below.

TOOLS = {
    "calculate": calculate,
    "search_wikipedia": search_wikipedia,
}


# ---------------------------------------------------------------------------
# Tool Descriptions (injected into the system prompt)
# ---------------------------------------------------------------------------
# This is how the LLM learns what tools exist and how to invoke them.
# Keep descriptions concise and include an example input for each tool.

TOOL_DESCRIPTIONS = """
You have access to the following tools:

1. calculate
   - Use this to evaluate any mathematical expression.
   - Action Input: a valid math expression (e.g., "sqrt(1912)" or "3 * 44.7 + 2")
   - Supports: +, -, *, /, ** (or ^), sqrt(), log(), sin(), cos(), tan(), pi

2. search_wikipedia
   - Use this to look up factual information about a person, place, concept, or event.
   - Action Input: a concise search query (e.g., "Alan Turing" or "Battle of Waterloo")
   - Returns: the first paragraph of the Wikipedia article summary
"""
