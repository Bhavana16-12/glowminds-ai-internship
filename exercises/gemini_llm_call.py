"""Concept 1 Practical Exercise: First LLM API call using Google Gemini.

Matches the Glowminds AI Internship Week 1 Reading Notes:
- Reads GEMINI_API_KEY from your local `.env` file (never hardcode keys!).
- Supports a single call (default) or comparing low vs. high temperature.

Usage:
    python exercises/gemini_llm_call.py
    python exercises/gemini_llm_call.py --compare-temp
    python exercises/gemini_llm_call.py --prompt "Explain RAG in 2 lines."
"""

from __future__ import annotations

import argparse
import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

DEFAULT_MODEL = "gemini-2.5-flash"
DEFAULT_PROMPT = "Explain a token to a 10-year-old in 2 lines."


def create_client() -> tuple[genai.Client, str]:
    """Load environment variables and initialize the Gemini client."""
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key or api_key == "your_gemini_api_key_here":
        print(
            "Error: GEMINI_API_KEY is missing or still set to the placeholder.\n"
            "1. Copy .env.example to .env\n"
            "2. Get a free key from Google AI Studio\n"
            "3. Set GEMINI_API_KEY=<your_real_key> inside .env (never commit .env!)",
            file=sys.stderr,
        )
        sys.exit(1)

    model = os.getenv("GEMINI_MODEL", DEFAULT_MODEL).strip() or DEFAULT_MODEL
    client = genai.Client(api_key=api_key)
    return client, model


def generate_text(
    client: genai.Client,
    model: str,
    prompt: str,
    temperature: float | None = None,
    max_output_tokens: int = 256,
) -> str:
    """Send a prompt to Gemini and return the generated text."""
    config_kwargs: dict[str, object] = {"max_output_tokens": max_output_tokens}
    if temperature is not None:
        config_kwargs["temperature"] = temperature

    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config=types.GenerateContentConfig(**config_kwargs),
    )
    return response.text or ""


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Glowminds Week 1 — Gemini API call & temperature comparison."
    )
    parser.add_argument(
        "--prompt",
        default=DEFAULT_PROMPT,
        help="Prompt text to send to Gemini.",
    )
    parser.add_argument(
        "--compare-temp",
        action="store_true",
        help="Run the same prompt at low (0.1) and high (1.2) temperature.",
    )
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=256,
        help="Maximum output tokens (helps cap length and cost).",
    )
    args = parser.parse_args()

    client, model = create_client()
    print(f"Model: {model}")
    print(f"Prompt: {args.prompt}\n")

    if args.compare_temp:
        for label, temp in [("Low temperature", 0.1), ("High temperature", 1.2)]:
            print(f"--- {label} (temperature={temp}) ---")
            output = generate_text(
                client,
                model,
                args.prompt,
                temperature=temp,
                max_output_tokens=args.max_tokens,
            )
            print(output.strip())
            print()
    else:
        output = generate_text(
            client,
            model,
            args.prompt,
            max_output_tokens=args.max_tokens,
        )
        print("--- Response ---")
        print(output.strip())


if __name__ == "__main__":
    main()
