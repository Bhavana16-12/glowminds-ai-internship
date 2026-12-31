import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def run_agent(agent_name, task, content):

    print(f"\n{agent_name} is working...")

    prompt = f"""
    You are {agent_name}.

    Your task:
    {task}

    Input:
    {content}

    Complete your task clearly.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text


# User input
job_role = input("Enter the job role: ")

# Agent 1: Research Agent
research = run_agent(
    "Research Agent",
    "Identify important skills and requirements for this job role.",
    job_role
)

print("\nRESEARCH RESULTS:")
print(research)


# Agent 2: Writer Agent
letter = run_agent(
    "Writer Agent",
    "Write a professional cover letter based on the research.",
    research
)

print("\nCOVER LETTER:")
print(letter)


# Agent 3: Reviewer Agent
final_letter = run_agent(
    "Reviewer Agent",
    "Review and improve the cover letter. Return the final version.",
    letter
)

print("\nFINAL COVER LETTER:")
print(final_letter)

print("\nMulti-Agent Workflow completed successfully!")