
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY", "").strip()

if not api_key or api_key == "your_gemini_api_key_here":
    raise ValueError("API key not found or still set to placeholder!")

model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip() or "gemini-2.5-flash"

client = genai.Client(api_key=api_key)

prompt = "Explain Artificial Intelligence in simple words."

temperatures = [0.0, 0.5, 1.0]

for temp in temperatures:
    print("\n" + "=" * 40)
    print(f"Temperature: {temp}")
    print("=" * 40)

    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=temp,
            max_output_tokens=200
        )
    )

    print(response.text)
