
import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Sample introduction
introduction = """
Hello, my name is Rahul.
I completed B.Tech in Computer Science.
I know Python, SQL and Machine Learning.
I am interested in Artificial Intelligence.
"""

prompt = f"""
Extract the following information from the introduction:

1. Name
2. Education
3. Skills
4. Interest

Return only valid JSON with these keys:
name, education, skills, interest.

Introduction:
{introduction}
"""

print("Extracting structured information...")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
    config=types.GenerateContentConfig(
        response_mime_type="application/json"
    )
)

data = json.loads(response.text)

print("\nSTRUCTURED JSON OUTPUT")
print("=" * 40)
print(json.dumps(data, indent=4))

print("\nJSON extraction completed successfully!")
