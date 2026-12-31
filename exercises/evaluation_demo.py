import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY", "").strip()

if not api_key or api_key == "your_gemini_api_key_here":
    raise ValueError("GEMINI_API_KEY is missing or still set to the placeholder in .env")

model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip() or "gemini-2.5-flash"

client = genai.Client(api_key=api_key)

test_cases = [
    {
        "question": "What is Python?",
        "keywords": ["programming language"]
    },
    {
        "question": "What is AI?",
        "keywords": ["intelligence", "machines"]
    },
    {
        "question": "What is Machine Learning?",
        "keywords": ["learn", "data"]
    },
    {
        "question": "What is RAG?",
        "keywords": ["retrieve", "context"]
    },
    {
        "question": "What is the college exam date?",
        "keywords": ["not available"]
    }
]

passed = 0
failed = 0
errors = 0

print("Starting AI Evaluation...\n")

for index, test in enumerate(test_cases, start=1):

    question = test["question"]

    prompt = f"""
    Answer briefly.

    You do not have access to any college timetable or exam schedule.
    If asked about unavailable information, clearly say:
    Information is not available.

    Question: {question}
    """

    print(f"TEST CASE {index}")
    print("Question:", question)

    try:
        start_time = time.time()

        response = client.models.generate_content(
            model=model,
            contents=prompt
        )

        response_time = time.time() - start_time
        answer = (response.text or "").strip()

        print("Actual:", answer)
        print(f"Response Time: {response_time:.2f} seconds")

        answer_lower = answer.lower()

        if all(word in answer_lower for word in test["keywords"]):
            print("Result: PASS")
            passed += 1
        else:
            print("Result: FAIL")
            failed += 1

    except Exception as e:
        print("API Error:", str(e))
        print("Result: ERROR")
        errors += 1

    print("-" * 50)

total = len(test_cases)
evaluated = passed + failed

print("\nFINAL EVALUATION REPORT")
print("=" * 50)
print("Total Test Cases:", total)
print("Passed:", passed)
print("Failed:", failed)
print("Errors:", errors)

if evaluated > 0:
    accuracy = (passed / evaluated) * 100
    print(f"Evaluation Score: {accuracy:.2f}%")
else:
    print("Evaluation Score: No tests completed")

print("\nAI Evaluation Completed!")