
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY", "").strip()

if not api_key or api_key == "your_gemini_api_key_here":
    raise ValueError("API key not found or still set to placeholder!")

model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip() or "gemini-2.5-flash"

client = genai.Client(api_key=api_key)

prompts = {
    "Basic Prompt": """
    Explain Artificial Intelligence.
    """,

    "Improved Prompt": """
    Act as a computer science teacher.
    Explain Artificial Intelligence to a beginner.
    Use simple English.
    Include:
    1. Definition
    2. Three real-world examples
    3. One simple analogy
    Keep the answer under 150 words.
    """,

    "Few-Shot Prompt": """
    Convert technical terms into simple explanations.

    Examples:
    Input: Machine Learning
    Output: Computers learning patterns from data.

    Input: Cloud Computing
    Output: Using internet-based servers to store
    data and run applications.

    Now explain:
    Input: Artificial Intelligence
    Output:
    """
}

for name, prompt in prompts.items():
    print("\n" + "=" * 50)
    print(name)
    print("=" * 50)

    response = client.models.generate_content(
        model=model,
        contents=prompt
    )

    print(response.text)
