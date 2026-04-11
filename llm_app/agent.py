"""
Minimal agentic loop: the model chooses tools, we execute them, append observations, repeat.
Illustrates plan → act → observe without a heavy framework.
"""
from __future__ import annotations

import json
import re
from typing import Any

from google.generativeai.client import configure
from google.generativeai.generative_models import GenerativeModel

from llm_app.config import GEMINI_API_KEY, GEMINI_MODEL

configure(api_key=GEMINI_API_KEY)


def _lookup_fact(query: str) -> str:
    """Tiny fake knowledge base for demo purposes."""
    kb: dict[str, str] = {
        "capital of france": "Paris",
        "capital of japan": "Tokyo",
        "speed of light": "approximately 299,792,458 m/s in vacuum",
    }
    key = query.lower().strip()
    return kb.get(key, f"(no entry for '{query}' in the demo knowledge base)")


def _add_integers(a: str, b: str) -> str:
    try:
        return str(int(a.strip()) + int(b.strip()))
    except ValueError:
        return "error: both arguments must be integers (as strings)"


TOOLS: dict[str, Any] = {
    "lookup_fact": _lookup_fact,
    "add_integers": _add_integers,
}


def _parse_json_object(text: str) -> dict[str, Any]:
    """Extract a JSON object from model output (handles ```json fences)."""
    cleaned = text.strip()
    fence = re.search(r"```(?:json)?\s*([\s\S]*?)```", cleaned)
    if fence:
        cleaned = fence.group(1).strip()
    return json.loads(cleaned)


def _run_tool(name: str, args: dict[str, Any]) -> str:
    if name not in TOOLS:
        return f"unknown tool: {name}"
    fn = TOOLS[name]
    if name == "lookup_fact":
        q = args.get("query", "")
        return fn(str(q))
    if name == "add_integers":
        return fn(str(args.get("a", "")), str(args.get("b", "")))
    return "unsupported tool args"


def run_agent(goal: str, max_steps: int = 5) -> dict[str, Any]:
    """
    Run a short ReAct-style loop: model emits JSON with either a tool call or a final answer.
    """
    model = GenerativeModel(GEMINI_MODEL)
    history: list[str] = []
    steps_out: list[dict[str, Any]] = []

    tool_docs = """
Available tools (you must use these exact names):
- lookup_fact: args {"query": "<string>"} — returns a short fact from a small demo knowledge base.
- add_integers: args {"a": "<digit string>", "b": "<digit string>"} — adds two integers.

Each turn respond with ONE JSON object only (no markdown), either:
{{"reasoning": "<brief why>", "done": false, "tool_name": "<name>", "tool_args": {{...}}}}
or when the goal is satisfied:
{{"reasoning": "<brief why>", "done": true, "final_answer": "<concise answer>"}}
"""

    for step in range(max_steps):
        prompt = f"""You are a helpful agent. Work toward this goal using tools when needed.

Goal: {goal}

{tool_docs}

Previous observations (newest last):
{chr(10).join(history) if history else "(none yet)"}
"""
        response = model.generate_content(prompt)
        raw = (response.text or "").strip()

        try:
            data = _parse_json_object(raw)
        except (json.JSONDecodeError, TypeError) as e:
            steps_out.append(
                {
                    "step": step + 1,
                    "error": "invalid_json",
                    "raw": raw,
                    "detail": str(e),
                }
            )
            return {
                "goal": goal,
                "steps": steps_out,
                "final_answer": "",
                "note": "model did not return valid JSON; try increasing max_steps or simplifying the goal",
            }

        reasoning = data.get("reasoning", "")
        done = bool(data.get("done"))

        if done:
            answer = str(data.get("final_answer", ""))
            steps_out.append(
                {
                    "step": step + 1,
                    "reasoning": reasoning,
                    "done": True,
                    "final_answer": answer,
                }
            )
            return {
                "goal": goal,
                "steps": steps_out,
                "final_answer": answer,
            }

        tool_name = str(data.get("tool_name", "")).strip()
        tool_args = data.get("tool_args") or {}
        if not isinstance(tool_args, dict):
            tool_args = {}

        result = _run_tool(tool_name, tool_args)
        steps_out.append(
            {
                "step": step + 1,
                "reasoning": reasoning,
                "tool_name": tool_name,
                "tool_args": tool_args,
                "observation": result,
            }
        )
        history.append(f"Tool {tool_name}({tool_args}) -> {result}")

    return {
        "goal": goal,
        "steps": steps_out,
        "final_answer": "",
        "note": f"stopped after {max_steps} steps without a final answer",
    }
