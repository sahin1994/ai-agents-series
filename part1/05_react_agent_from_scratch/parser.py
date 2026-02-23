"""
parser.py
---------
Parses the LLM's free-text ReAct output into structured fields.

The LLM is prompted to follow this format:

    Thought: <reasoning>
    Action: <tool_name>
    Action Input: <tool_input>

or, when it has a final answer:

    Thought: <reasoning>
    Final Answer: <answer>

This module extracts those fields using regex so the agent loop
can make routing decisions (call a tool, or stop and return).

Blog 5: Your First AI Agent in Python — Building a ReAct Agent from Scratch
Series: Building AI Agents from Basics to Advanced
"""

import re


def parse_llm_response(response: str) -> dict:
    """
    Parses the LLM's text output into structured fields.

    Fields extracted:
        - thought       : The LLM's reasoning step (str or None)
        - action        : The tool name to call (str or None)
        - action_input  : The input to pass to the tool (str or None)
        - final_answer  : The agent's final answer, if reached (str or None)

    Parsing order matters:
        We check for Final Answer BEFORE Action. If the LLM decides it already
        knows the answer without calling a tool, we want to catch that early
        and skip the action parsing entirely.

    Args:
        response: Raw string output from the LLM.

    Returns:
        A dict with keys: thought, action, action_input, final_answer.
        Any field not found in the response will be None.
    """
    result = {
        "thought": None,
        "action": None,
        "action_input": None,
        "final_answer": None,
    }

    # --- Extract Thought ---
    # Capture everything after "Thought:" up to the next labelled line or end of string.
    thought_match = re.search(
        r"Thought:\s*(.+?)(?=\nAction:|\nFinal Answer:|\Z)",
        response,
        re.DOTALL | re.IGNORECASE,
    )
    if thought_match:
        result["thought"] = thought_match.group(1).strip()

    # --- Extract Final Answer (check BEFORE Action) ---
    # If the LLM provides a Final Answer, we return immediately — no tool call needed.
    final_match = re.search(
        r"Final Answer:\s*(.+)",
        response,
        re.DOTALL | re.IGNORECASE,
    )
    if final_match:
        result["final_answer"] = final_match.group(1).strip()
        return result  # Early return — no need to look for an action

    # --- Extract Action ---
    action_match = re.search(
        r"Action:\s*(.+)",
        response,
        re.IGNORECASE,
    )
    if action_match:
        result["action"] = action_match.group(1).strip()

    # --- Extract Action Input ---
    input_match = re.search(
        r"Action Input:\s*(.+)",
        response,
        re.IGNORECASE,
    )
    if input_match:
        result["action_input"] = input_match.group(1).strip()

    return result


def is_valid_action(parsed: dict) -> bool:
    """
    Returns True if the parsed response contains a complete, valid action
    (both action name and action input are present).

    Args:
        parsed: Output dict from parse_llm_response().

    Returns:
        True if action and action_input are both non-None and non-empty.
    """
    return bool(parsed.get("action")) and bool(parsed.get("action_input"))


def is_final_answer(parsed: dict) -> bool:
    """
    Returns True if the parsed response contains a final answer.

    Args:
        parsed: Output dict from parse_llm_response().

    Returns:
        True if final_answer is non-None and non-empty.
    """
    return bool(parsed.get("final_answer"))
