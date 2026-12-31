# Glowminds AI Internship — Week 1

**Intern:** Bhavana (Bhavana16-12)  
**Week 1 theme:** How Modern AI Apps Work

This repository contains Week 1 learning notes and practical demonstrations. The main study document is [week1-notes.md](week1-notes.md). It follows the ten-concept learning sequence and includes explanations, examples, practice tasks, and clearly marked pending manual experiments.

> **Important:** Do not treat a practice task as completed until you have run it and recorded the actual output. Never commit a real API key.

## Learning sequence

1. Large Language Models (LLMs), tokens, and next-token prediction
2. Prompts and context
3. Embeddings and vector search
4. Retrieval-Augmented Generation (RAG)
5. Structured output and function calling
6. AI agents
7. Model Context Protocol (MCP)
8. Workflows and multi-agent systems
9. Evaluation
10. Safety and fine-tuning

The detailed explanations and practice checklist are in [week1-notes.md](week1-notes.md).

## Repository structure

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
│   └── temperature_test.py
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
└── week1-notes.md
```

## Setup — Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and add your own Gemini API key. Keep `.env` private; it is ignored by Git.

Expected environment variables:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

## Run the practical exercises

Run from the repository root after setup:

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

Run the MCP server separately:

```powershell
python exercises/mcp_demo.py
```

The MCP script uses standard input/output transport and is intended to be launched by an MCP-compatible client.

## Supporting notes

- [Prompt Engineering](docs/prompt_engineering.md)
- [Text Embeddings and Semantic Similarity](docs/embeddings_and_similarity.md)

## Verification and limitations

- The main reading document is `week1-notes.md`; it is not replaced by this README.
- API-based exercises require a valid Gemini API key, internet access, and an available model.
- The embeddings exercise may download a sentence-transformer model on first run.
- The MCP demonstration requires the MCP Python SDK.
- Review each script and run it locally before presenting its output as a completed experiment.
- The practice checklist in the notes distinguishes prepared work from tasks that still need manual execution.

## Security

Only placeholders belong in `.env.example`. Never upload `.env`, API keys, tokens, or other credentials.