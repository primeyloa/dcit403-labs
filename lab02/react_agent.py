import json
import os
import re
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from litellm import completion
from litellm.exceptions import BadRequestError
from openai import OpenAIError

from tools import calculator, wiki_lookup


load_dotenv()
MODEL = os.getenv("LLM_MODEL")


def build_prompt() -> str:
    return """You are a helpful assistant. The Python agent executes actions;
request tools through native tool calls or the text action format.
For every user query, reply using exactly this format:
Thought: <brief explanation>
Action: calculator | wiki_lookup | finish
Action Input: <tool input, or the final answer when using finish>
Choose calculator for arithmetic and wiki_lookup for factual lookups.
Use finish when you have enough information to answer the user.
After a tool result is provided as an Observation, use it to answer or select
another action. Do not invent observations or tool results.
When selecting calculator or wiki_lookup, you may call the corresponding
native tool instead of writing the Action and Action Input as text. For
wiki_lookup, use a concise Wikipedia article title, not a search query."""


TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Evaluate a basic arithmetic expression.",
            "parameters": {
                "type": "object",
                "properties": {"input": {"type": "string"}},
                "required": ["input"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "wiki_lookup",
            "description": "Fetch a Wikipedia summary using a concise article title.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Concise article title, such as Ghana.",
                    }
                },
                "required": ["query"],
            },
        },
    },
]


def ask(
    messages: list[dict[str, Any]],
    use_native_tools: bool,
) -> dict[str, Any]:
    request: dict[str, Any] = {
        "model": MODEL,
        "messages": messages,
        "drop_params": True,
        "stop": ["Observation:"],
    }
    if use_native_tools:
        request["tools"] = TOOL_SCHEMAS
        request["tool_choice"] = "auto"
    try:
        response = completion(**request)
    except BadRequestError as exc:
        tool_call_rejected = (
            "tool choice is none, but model called a tool" in str(exc).lower()
        )
        if use_native_tools or not tool_call_rejected:
            raise
        request["tools"] = TOOL_SCHEMAS
        request["tool_choice"] = "auto"
        response = completion(**request)
    message = response.choices[0].message.model_dump(exclude_none=True)
    if not message.get("content") and not message.get("tool_calls"):
        raise ValueError("The model returned an empty response.")
    return message


ACTION_RE = re.compile(
    r"Action:\s*(\w+)\s*\nAction Input:\s*(.*)",
    re.DOTALL,
)
FINAL_ANSWER_RE = re.compile(
    r"^(?:Answer|Finish):\s*(.*)",
    re.IGNORECASE | re.MULTILINE | re.DOTALL,
)


def parse(text: str) -> tuple[str | None, str | None]:
    match = ACTION_RE.search(text)
    if not match:
        return None, None
    return match.group(1).strip(), match.group(2).strip()


def run_tool(action: str, action_input: str) -> str:
    if action == "calculator":
        return calculator(action_input)
    if action == "wiki_lookup":
        return wiki_lookup(action_input)
    raise ValueError(f"Unknown action from model: {action}")


def save_trace(trace: str) -> Path:
    evidence_dir = Path(__file__).parent / "evidence"
    evidence_dir.mkdir(parents=True, exist_ok=True)

    number = 1
    while True:
        trace_path = evidence_dir / f"trace_{number}.txt"
        try:
            with trace_path.open("x", encoding="utf-8") as trace_file:
                trace_file.write(trace)
            return trace_path
        except FileExistsError:
            number += 1


def run_agent(question: str, max_steps: int = 6) -> str:
    if not MODEL:
        raise RuntimeError("Model not specified; set LLM_MODEL in the environment.")
    if isinstance(max_steps, bool) or not isinstance(max_steps, int) or max_steps < 1:
        raise ValueError("max_steps must be a positive integer.")

    messages: list[dict[str, Any]] = [
        {"role": "system", "content": build_prompt()},
        {"role": "user", "content": question},
    ]
    trace_lines = [f"Question: {question}"]
    answer = ""
    native_tools_available = True

    try:
        for _ in range(max_steps):
            response = ask(messages, native_tools_available)
            messages.append(response)

            response_text = response.get("content")
            if isinstance(response_text, str) and response_text.strip():
                trace_lines.append(response_text.strip())

            tool_calls = response.get("tool_calls", [])
            if tool_calls:
                if not isinstance(response_text, str) or not response_text.strip():
                    trace_lines.append(
                        "Thought: (The model returned a native tool call without text.)"
                    )
                for tool_call in tool_calls:
                    function = tool_call["function"]
                    action = function["name"].lower()
                    arguments = json.loads(function["arguments"])
                    if not isinstance(arguments, dict):
                        raise ValueError("Tool arguments must be a JSON object.")

                    if action == "calculator":
                        action_input = arguments.get("input")
                    elif action == "wiki_lookup":
                        action_input = arguments.get("query")
                    else:
                        raise ValueError(f"Unknown action from model: {action}")
                    if not isinstance(action_input, str):
                        raise ValueError(f"Missing string input for action: {action}")

                    trace_lines.append(
                        f"Action: {action}\nAction Input: {action_input}"
                    )
                    observation = f"Observation: {run_tool(action, action_input)}"
                    trace_lines.append(observation)
                    messages.append(
                        {
                            "role": "tool",
                            "tool_call_id": tool_call["id"],
                            "content": observation,
                        }
                    )
                native_tools_available = False
                messages[0]["content"] = (
                    build_prompt()
                    + "\nAfter the first Observation, prefer the text action "
                    "format; request another native tool only if needed."
                )
                continue

            if not isinstance(response_text, str) or not response_text.strip():
                raise ValueError("The model returned neither text nor a tool call.")
            action, action_input = parse(response_text)
            if action is None or action_input is None:
                final_answer = FINAL_ANSWER_RE.search(response_text)
                if final_answer:
                    answer = final_answer.group(1).strip()
                    trace_lines.append(f"Action: finish\nAction Input: {answer}")
                    break
                raise ValueError(f"Could not parse model response:\n{response_text}")

            action = action.lower()
            if action == "finish":
                answer = action_input
                break

            observation = f"Observation: {run_tool(action, action_input)}"
            trace_lines.append(observation)
            messages.append({"role": "user", "content": observation})
            native_tools_available = False
            messages[0]["content"] = (
                build_prompt()
                + "\nAfter the first Observation, prefer the text action "
                "format; request another native tool only if needed."
            )
        else:
            answer = f"Stopped after reaching the {max_steps}-step limit without finishing."
            trace_lines.append(answer)

        return answer
    finally:
        trace = "\n\n".join(trace_lines) + "\n"
        trace_path = save_trace(trace)
        print(f"\n=== ReAct trace ===\n{trace}")
        print(f"Trace saved to: {trace_path}")


def main() -> None:
    if not MODEL:
        print("Model not specified; set LLM_MODEL in the environment.")
        return

    while True:
        question = input("User: ")
        if question.strip().lower() == "quit":
            print("Program quitting...")
            break
        if not question.strip():
            continue

        try:
            answer = run_agent(question)
        except OpenAIError as exc:
            message = " ".join(str(exc).split())
            if len(message) > 500:
                message = message[:497] + "..."
            print(f"\n(Model request failed)\n{message}\n")
            continue
        except ValueError as exc:
            print(f"\n(Agent response error)\n{exc}\n")
            continue
        print(f"\n(Bot)\n{answer}\n")


if __name__ == "__main__":
    main()
