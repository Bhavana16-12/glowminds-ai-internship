"""A simple ReAct-style agent using Gemini and two local tools."""

import json
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY", "").strip()
if not api_key or api_key == "your_gemini_api_key_here":
    raise RuntimeError("Set a real GEMINI_API_KEY in your local .env file.")

client = genai.Client(api_key=api_key)
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip() or "gemini-2.5-flash"


def calculator(expression: str) -> str:
    """Evaluate basic arithmetic without exposing Python built-ins."""
    allowed = set("0123456789+-*/(). ")
    if not expression or any(char not in allowed for char in expression):
        return "Invalid mathematical expression."
    try:
        return str(eval(expression, {"__builtins__": {}}, {}))
    except Exception:
        return "Calculation error."


def knowledge_search(query: str) -> str:
    """Search a tiny in-memory knowledge base."""
    knowledge = {
        "ai": "Artificial Intelligence enables machines to perform tasks that usually require human intelligence.",
        "machine learning": "Machine Learning allows computers to learn patterns from data.",
        "deep learning": "Deep Learning uses multi-layered neural networks.",
        "rag": "RAG retrieves relevant information and uses it to generate grounded answers.",
    }
    normalized = query.lower()
    for keyword, answer in knowledge.items():
        if keyword in normalized:
            return answer
    return "No matching information found."


def run_agent(question: str) -> None:
    """Think -> choose tool -> observe result -> respond."""
    tool_prompt = f"""
Choose the best tool for the user's question.

Available tools:
- calculator: for mathematical calculations
- knowledge_search: for AI-related knowledge questions

Return only valid JSON with keys "tool" and "input".
Example: {{"tool": "calculator", "input": "10 + 20"}}

User question: {question}
"""
    response = client.models.generate_content(
        model=MODEL,
        contents=tool_prompt,
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )

    try:
        action = json.loads(response.text or "{}")
    except json.JSONDecodeError as exc:
        raise RuntimeError("The model did not return valid JSON.") from exc

    tool = action.get("tool")
    tool_input = str(action.get("input", ""))

    if tool == "calculator":
        observation = calculator(tool_input)
    elif tool == "knowledge_search":
        observation = knowledge_search(tool_input)
    else:
        observation = "Unknown tool selected."

    final_prompt = f"""
User question: {question}
Selected tool: {tool}
Tool observation: {observation}

Answer the user clearly using the tool observation. Do not invent facts.
"""
    final_response = client.models.generate_content(
        model=MODEL,
        contents=final_prompt,
    )
    print("\nAgent action:", tool)
    print("Observation:", observation)
    print("Final answer:", final_response.text or "(No text returned)")


def main() -> None:
    print("ReAct AI Agent — type 'exit' to stop.")
    while True:
        question = input("\nAsk a question: ").strip()
        if question.lower() == "exit":
            print("Agent stopped.")
            break
        if question:
            run_agent(question)


if __name__ == "__main__":
    main()
