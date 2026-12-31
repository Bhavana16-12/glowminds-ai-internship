# Glowminds AI Internship – Week 1

Hi! I'm Bhavana, and this repository contains my work from the first week of my AI Internship at Glowminds.

During this week, I learned about how modern AI applications work and explored different concepts through notes, examples, and Python practice exercises.

My main goal was to understand these concepts practically instead of just learning their definitions.

## What I Learned This Week

I covered the following 10 concepts:

1. **LLMs and Tokens** – Learned how Large Language Models process and generate text.
2. **Prompts and Context** – Practiced writing prompts and understood how instructions affect AI responses.
3. **Embeddings and Vector Search** – Explored how text can be converted into numerical representations and compared using similarity.
4. **RAG (Retrieval-Augmented Generation)** – Learned how AI can retrieve relevant information before generating an answer.
5. **Structured Output and Function Calling** – Practiced extracting information in JSON format.
6. **AI Agents** – Explored how AI agents can use tools and perform tasks.
7. **MCP (Model Context Protocol)** – Learned how AI applications connect with external tools through MCP.
8. **Workflows and Multi-Agent Systems** – Built a simple workflow where different AI agents handle research, writing, and reviewing.
9. **Evaluation** – Practiced testing AI responses using different test questions.
10. **Safety and Fine-Tuning** – Explored basic AI security concepts, including prompt injection and sensitive information protection.

## My Practical Work

I used Python and the Gemini API for several exercises during this week.

Some of the practical work I explored:

- Connecting Python with the Gemini API.
- Comparing AI responses using different temperature values.
- Generating embeddings and checking text similarity.
- Extracting structured information using JSON.
- Building a basic RAG pipeline.
- Creating an MCP server with calculator and knowledge-search tools.
- Building a three-agent workflow.
- Testing AI responses using evaluation test cases.
- Checking user inputs for basic security issues.

I also practiced running the programs locally and checking their outputs.

## Repository Structure

```text
glowminds-ai-internship/
│
├── assets/
│   └── README.md
│
├── exercises/
│   ├── gemini_llm_call.py
│   └── embeddings_similarity.py
│
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
└── week1-notes.md
```

## Tools and Technologies Used

- Python
- Gemini API
- Google GenAI SDK
- Sentence Transformers
- Git and GitHub
- VS Code
- PowerShell

## How to Run the Exercises

First, create and activate a virtual environment.

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

Run the Gemini exercise:

```bash
python exercises/gemini_llm_call.py
```

Run the embeddings exercise:

```bash
python exercises/embeddings_similarity.py
```

**Note:** My API key is stored locally in `.env` and is not included in this repository.

## Week 1 Progress

I have completed the learning notes for all 10 concepts and worked on the practical exercises.

A few activities that require additional manual verification, such as tokenizer checks, temperature comparisons, and the RAG diagram, are still pending.

I will update the progress as I complete them.

## My Learning Experience

This week helped me understand how different parts of an AI application work together.

Before this, I mostly knew AI concepts theoretically. Working with Python, Gemini API, embeddings, MCP, and multiple agents helped me understand how these ideas can be used in actual applications.
