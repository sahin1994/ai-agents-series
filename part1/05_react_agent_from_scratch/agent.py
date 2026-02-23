"""
agent.py
--------
A minimal ReAct agent built from scratch — no frameworks, no magic.

This agent implements the Reasoning + Acting (ReAct) loop:
    1. Send the user's question (+ conversation history) to the LLM
    2. Parse the LLM's response for a Thought, Action, and Action Input
    3. If a Final Answer is found → stop and return it
    4. If an Action is found → call the tool → get the Observation
    5. Append the Observation to the conversation history → go to step 1
    6. Repeat until Final Answer or max_steps is reached

This is the same fundamental loop used by LangChain, LlamaIndex, and every
other major agent framework. Frameworks add robustness and tooling on top —
they don't change the core cycle.

Usage:
    python agent.py
    python agent.py --question "Your question here"
    python agent.py --question "Your question" --max-steps 15 --verbose

Blog 5: Your First AI Agent in Python — Building a ReAct Agent from Scratch
Series: Building AI Agents from Basics to Advanced
"""

import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI

from parser import is_final_answer, is_valid_action, parse_llm_response
from tools import TOOL_DESCRIPTIONS, TOOLS

# ---------------------------------------------------------------------------
# Load environment variables (.env file)
# ---------------------------------------------------------------------------
load_dotenv()


# ---------------------------------------------------------------------------
# System Prompt
# ---------------------------------------------------------------------------
# This is how we "program" the LLM to behave as a ReAct agent.
# We define: the role, the output format, and the available tools.

SYSTEM_PROMPT = f"""You are a helpful AI assistant that solves problems step by step.

To answer a question, follow this loop strictly:

Thought: Think about what you need to do next to answer the question.
Action: The name of the tool to use. Must be exactly one of the available tools.
Action Input: The input to pass to the tool.

Wait for an Observation (the tool's result) before continuing.
Then repeat Thought / Action / Action Input as many times as needed.

When you have enough information to give a complete answer, write:
Final Answer: Your complete answer here.

--- RULES ---
- Always write a Thought before every Action.
- NEVER write an Observation yourself — the system provides it.
- Use ONLY the tools listed below. Do not invent tool names.
- If you can answer without using any tool, write Final Answer directly.
- Be concise in your Thoughts. One or two sentences is enough.

{TOOL_DESCRIPTIONS}

--- EXAMPLE ---

User: What is the population of France?

Thought: I need to look up the population of France.
Action: search_wikipedia
Action Input: France

Observation: France, officially the French Republic, is a country in Western Europe...
(population figures would appear in the summary)

Thought: I found the population information.
Final Answer: As of recent estimates, France has a population of approximately 68 million people.
"""


# ---------------------------------------------------------------------------
# Agent Loop
# ---------------------------------------------------------------------------

def run_agent(user_query: str, max_steps: int = 10, verbose: bool = True) -> str:
    """
    Runs the ReAct agent loop for a given user query.

    Args:
        user_query : The natural language question from the user.
        max_steps  : Maximum number of Thought/Action/Observation cycles before stopping.
                     Prevents infinite loops. Default: 10.
        verbose    : If True, prints each step to the terminal. Default: True.

    Returns:
        The agent's final answer as a string.
        Returns a timeout message if max_steps is reached without a final answer.
    """

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    # Conversation history — we append to this on every loop iteration.
    # The LLM receives the full history each time so it remembers what it's done.
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user",   "content": user_query},
    ]

    if verbose:
        print(f"\n{'='*60}")
        print(f"User: {user_query}")
        print(f"{'='*60}\n")

    # -----------------------------------------------------------------------
    # Main loop
    # -----------------------------------------------------------------------
    for step in range(1, max_steps + 1):

        if verbose:
            print(f"--- Step {step} ---")

        # Step 1: Call the LLM
        # temperature=0 for deterministic output — reliable parsing matters more
        # than creativity in an agent's reasoning steps.
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=messages,
            temperature=0,
            max_tokens=500,
        )
        llm_output = response.choices[0].message.content.strip()

        # Append the assistant's turn to history
        messages.append({"role": "assistant", "content": llm_output})

        # Step 2: Parse the LLM's response
        parsed = parse_llm_response(llm_output)

        # Print the Thought so we can follow the agent's reasoning
        if verbose and parsed["thought"]:
            print(f"[Thought] {parsed['thought']}")

        # Step 3: Check for Final Answer — if found, we're done
        if is_final_answer(parsed):
            if verbose:
                print(f"\n[Final Answer] {parsed['final_answer']}")
                print(f"\n{'='*60}\n")
            return parsed["final_answer"]

        # Step 4: Execute the tool
        if is_valid_action(parsed):
            tool_name  = parsed["action"]
            tool_input = parsed["action_input"]

            if verbose:
                print(f"[Action]      {tool_name}")
                print(f"[Input]       {tool_input}")

            # Look up and call the tool from the registry
            if tool_name in TOOLS:
                observation = TOOLS[tool_name](tool_input)
            else:
                # The LLM hallucinated a tool name — tell it what's available
                observation = (
                    f"Error: Tool '{tool_name}' does not exist. "
                    f"Available tools: {list(TOOLS.keys())}. Please use one of these."
                )

            if verbose:
                print(f"[Observation] {observation}\n")

            # Step 5: Feed the observation back into the conversation.
            # This is the "closing of the loop" — the agent now has new
            # information to reason about on the next turn.
            messages.append({
                "role": "user",
                "content": f"Observation: {observation}"
            })

        else:
            # The LLM produced neither a valid action nor a final answer.
            # This is usually a formatting issue — nudge it to try again.
            if verbose:
                print("[Warning] No valid action or final answer found. Prompting LLM to continue...\n")

            messages.append({
                "role": "user",
                "content": (
                    "Please continue. Either:\n"
                    "- Use a tool: write Thought, then Action, then Action Input\n"
                    "- Or provide your Final Answer if you have enough information."
                )
            })

    # -----------------------------------------------------------------------
    # Max steps reached
    # -----------------------------------------------------------------------
    timeout_message = (
        f"Agent reached the maximum of {max_steps} steps without a final answer. "
        "Try increasing max_steps or simplifying the question."
    )
    if verbose:
        print(f"\n[Timeout] {timeout_message}\n")
    return timeout_message


# ---------------------------------------------------------------------------
# CLI Entry Point
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="ReAct Agent from Scratch — Blog 5 of the AI Agents Series"
    )
    parser.add_argument(
        "--question",
        type=str,
        default="What is the square root of the year Alan Turing was born?",
        help="The question to ask the agent (default: Alan Turing example from the blog)",
    )
    parser.add_argument(
        "--max-steps",
        type=int,
        default=10,
        help="Maximum number of ReAct loop iterations (default: 10)",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        default=True,
        help="Print each step of the agent's reasoning (default: True)",
    )
    args = parser.parse_args()

    run_agent(
        user_query=args.question,
        max_steps=args.max_steps,
        verbose=args.verbose,
    )


if __name__ == "__main__":
    main()
