# Glowminds AI Internship – Week 1

This repository contains my work and learning from the first week of the Glowminds AI Internship.

During my college studies, I have covered various CSE and AI-related subjects. Along with academics, I have also been learning programming, problem-solving, and different technical concepts as part of my placement preparation. This background helped me understand many of the topics covered during the internship.

Week 1 focused on **How Modern AI Apps Work**. I followed the reading guide shared by my mentor (`Glowminds_Internship_Wk1_AI_Concepts.html`) and explored all 10 concepts through practical Python exercises. I also prepared my own notes with explanations, examples, and important points that I learned.

**Submission Date:** Sunday, 3 January 2027

---

## What I Worked On

This week covered 10 concepts through 11 Python scripts.

1. **Large Language Models (LLMs), Tokens and Next-Token Prediction**
   - Explored Gemini API calls, token limits, and temperature settings.
   - Compared AI responses using different temperature values.

2. **Prompts and Context**
   - Practised basic, improved, and few-shot prompting.
   - Understood how clear instructions and context can improve responses.

3. **Embeddings and Vector Search**
   - Learned how text is converted into numerical vectors.
   - Explored how similarity scores help compare the meaning of sentences.

4. **Retrieval-Augmented Generation (RAG)**
   - Created a small RAG example using Gemini embeddings.
   - Practised retrieving relevant information before generating an answer.

5. **Structured Output and Function Calling**
   - Worked on extracting information from text and generating structured JSON responses.

6. **AI Agents**
   - Explored how AI models can select and use tools such as calculators and knowledge search.

7. **Model Context Protocol (MCP)**
   - Created a basic MCP server using FastMCP.
   - Added calculator and knowledge search tools to understand how AI applications can connect with external tools.

8. **Workflows and Multi-Agent Systems**
   - Created a simple workflow using three agents: Research Agent, Writer Agent, and Reviewer Agent.

9. **Evaluation**
   - Tested AI responses using predefined questions, keyword matching, and response-time measurements.
   - Understood the importance of checking AI output quality.

10. **Safety and Fine-Tuning**
    - Practised input validation, basic prompt-injection detection, and sensitive information checks.
    - Learned about fine-tuning and LoRA concepts.

---

## Repository Structure

```text
glowminds-ai-internship/
├── assets/
│   └── README.md
├── docs/
│   ├── embeddings_and_similarity.md
│   └── prompt_engineering.md
├── exercises/
│   ├── ai_security.py
│   ├── embeddings_similarity.py
│   ├── evaluation_demo.py
│   ├── gemini_llm_call.py
│   ├── json_extraction.py
│   ├── mcp_demo.py
│   ├── multi_agent.py
│   ├── prompt_engineering.py
│   ├── rag_demo.py
│   ├── react_agent.py
│   └── temperature_test.py
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
└── week1-notes.md
```

---

## Setup (Windows PowerShell)

Run the following commands from the main repository folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

If virtual environment activation doesn't work, use `.venv\Scripts\python.exe` to run Python commands directly.

### Dependencies

The main packages used in this project are:

- `google-genai` – Gemini API integration
- `python-dotenv` – Environment variable management
- `sentence-transformers` – Text embeddings
- `mcp` – Model Context Protocol

### API Key Configuration

Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

Keep your actual API key private. Never upload the `.env` file or hardcode API keys in Python scripts. The repository includes `.env.example` with placeholder values.

---

## Running the Exercises

Run these commands from the repository root:

```powershell
python exercises/gemini_llm_call.py
python exercises/gemini_llm_call.py --compare-temp
python exercises/temperature_test.py
python exercises/prompt_engineering.py
python exercises/embeddings_similarity.py
python exercises/rag_demo.py
python exercises/json_extraction.py
python exercises/react_agent.py
python exercises/mcp_demo.py
python exercises/multi_agent.py
python exercises/evaluation_demo.py
python exercises/ai_security.py
```

---

## Learning Notes

I have maintained separate notes and supporting files for the concepts covered during this week.

- [week1-notes.md](week1-notes.md) – Detailed notes covering all 10 concepts, real-world examples, practice answers, and important keywords.
- [prompt_engineering.md](docs/prompt_engineering.md) – Notes on prompt engineering.
- [embeddings_and_similarity.md](docs/embeddings_and_similarity.md) – Notes on embeddings and cosine similarity.
- [assets/README.md](assets/README.md) – Information about diagrams and visual references.

---

## My Week 1 Experience

Week 1 was a good learning experience. Some topics were familiar from my college subjects and placement preparation, while others gave me a chance to explore new concepts.

I enjoyed writing Python scripts, trying different approaches, comparing outputs, and understanding how these concepts work in practice. Working with topics like RAG, AI Agents, and MCP helped me understand how different AI technologies can be connected and used in real applications.

Overall, this week helped me connect theoretical knowledge with practical implementation. I learned many new things through experimentation and gained a better understanding of how modern AI applications work. I'm looking forward to exploring more concepts and building on what I learned in the upcoming weeks.
