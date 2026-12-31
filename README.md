# Glowminds AI Internship — Week 1

**Intern:** Bhavana (Bhavana16-12)  
**Topic:** How Modern AI Apps Work

This repository contains Week 1 reading notes and practical Python exercises. The notes cover the ten concepts in the internship reading guide. The exercises are small demonstrations; API-based exercises require a Gemini API key.

## Learning topics
1. LLMs and tokens
2. Prompts and context
3. Embeddings and vector search
4. Retrieval-Augmented Generation (RAG)
5. Structured output and function calling
6. AI agents
7. Model Context Protocol (MCP)
8. Workflows and multi-agent systems
9. Evaluation
10. AI safety

## Repository structure
```text
glowminds-ai-internship/
├── assets/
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
│   └── temperature_test.py
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
└── week1-notes.md
```

## Setup (Windows PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and add your own Gemini API key. Never upload `.env` or share your API key.

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

## Run exercises
```powershell
python exercises/gemini_llm_call.py
python exercises/gemini_llm_call.py --compare-temp
python exercises/embeddings_similarity.py
python exercises/prompt_engineering.py
python exercises/temperature_test.py
python exercises/json_extraction.py
python exercises/rag_demo.py
python exercises/evaluation_demo.py
python exercises/ai_security.py
python exercises/multi_agent.py
```

Run the MCP server separately with:
```powershell
python exercises/mcp_demo.py
```
It uses standard input/output transport and is intended to be launched by an MCP-compatible client.

## Notes about verification
- `week1-notes.md` is the main learning document.
- Gemini API exercises need a valid API key and internet access.
- The embeddings exercise downloads a sentence-transformer model on first run.
- The MCP demonstration requires the MCP Python SDK.
- API model availability and quotas can change; `GEMINI_MODEL` can be adjusted in the local `.env` file.
- These scripts are learning demonstrations, not production-ready systems. Run and review each exercise before presenting its output as a completed experiment.

## Security
The repository contains only an environment-variable placeholder. Keep real API keys in your local `.env` file.
