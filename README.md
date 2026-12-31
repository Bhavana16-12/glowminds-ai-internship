# Glowminds AI Internship — Week 1

**Intern:** Bhavana (Bhavana16-12)  
**Week 1 theme:** How Modern AI Apps Work

This repository contains Week 1 learning notes and practical demonstrations. The main study document is [week1-notes.md](week1-notes.md). It follows the ten-concept learning sequence and includes explanations, original examples, practice tasks, and clearly marked pending manual experiments.

> **Important:** Do not mark a practice task complete until you have run it and recorded the actual output. Never commit a real API key.

## Learning sequence and practical files

The sections and run commands below follow the exact order of the Week 1 ten-concept sequence.

| No. | Week 1 concept | Practical file(s) |
|---:|---|---|
| 1 | Large Language Models (LLMs), tokens, and next-token prediction | [gemini_llm_call.py](exercises/gemini_llm_call.py), [temperature_test.py](exercises/temperature_test.py) |
| 2 | Prompts and context | [prompt_engineering.py](exercises/prompt_engineering.py), [prompt_engineering.md](docs/prompt_engineering.md) |
| 3 | Embeddings and vector search | [embeddings_similarity.py](exercises/embeddings_similarity.py), [embeddings_and_similarity.md](docs/embeddings_and_similarity.md) |
| 4 | Retrieval-Augmented Generation (RAG) | [rag_demo.py](exercises/rag_demo.py) |
| 5 | Structured output and function calling | [json_extraction.py](exercises/json_extraction.py) |
| 6 | AI agents | [react_agent.py](exercises/react_agent.py) |
| 7 | Model Context Protocol (MCP) | [mcp_demo.py](exercises/mcp_demo.py) |
| 8 | Workflows and multi-agent systems | [multi_agent.py](exercises/multi_agent.py) |
| 9 | Evaluation | [evaluation_demo.py](exercises/evaluation_demo.py) |
| 10 | Safety and fine-tuning | [ai_security.py](exercises/ai_security.py) |

The detailed explanations, two original real-life examples per concept, and practice checklist are in [week1-notes.md](week1-notes.md).

## Repository structure

```text
glowminds-ai-internship/
├── assets/
│   └── README.md
├── docs/
│   ├── prompt_engineering.md
│   └── embeddings_and_similarity.md
├── exercises/
│   ├── gemini_llm_call.py
│   ├── temperature_test.py
│   ├── prompt_engineering.py
│   ├── embeddings_similarity.py
│   ├── rag_demo.py
│   ├── json_extraction.py
│   ├── react_agent.py
│   ├── mcp_demo.py
│   ├── multi_agent.py
│   ├── evaluation_demo.py
│   └── ai_security.py
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
└── week1-notes.md
```

GitHub displays directory entries alphabetically. The numbered learning sequence above is the authoritative concept order; filenames are kept descriptive rather than artificially numbered.

## Setup — Windows PowerShell

Run from the repository root:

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

## Run the practical exercises in Week 1 order

Run from the repository root after setup:

```powershell
# 1. LLMs, tokens, and next-token prediction
python exercises/gemini_llm_call.py
python exercises/gemini_llm_call.py --compare-temp
python exercises/temperature_test.py

# 2. Prompts and context
python exercises/prompt_engineering.py

# 3. Embeddings and vector search
python exercises/embeddings_similarity.py

# 4. Retrieval-Augmented Generation (RAG)
python exercises/rag_demo.py

# 5. Structured output and function calling
python exercises/json_extraction.py

# 6. AI agents
python exercises/react_agent.py

# 7. Model Context Protocol (MCP)
# Start this separately; it uses stdio and is intended for an MCP-compatible client.
python exercises/mcp_demo.py

# 8. Workflows and multi-agent systems
python exercises/multi_agent.py

# 9. Evaluation
python exercises/evaluation_demo.py

# 10. Safety and fine-tuning
python exercises/ai_security.py
```

## Supporting notes

- [Prompt Engineering](docs/prompt_engineering.md)
- [Text Embeddings and Semantic Similarity](docs/embeddings_and_similarity.md)

## Verification and limitations

- The main reading document is `week1-notes.md`; this README is only the repository guide.
- API-based exercises require a valid Gemini API key, internet access, and an available model.
- The embeddings exercise may download a sentence-transformer model on first run.
- The MCP demonstration requires the MCP Python SDK and an MCP-compatible client.
- The ReAct agent uses a small local knowledge base and a calculator tool to demonstrate the think–act–observe–respond pattern.
- Run each script locally before presenting its output as a completed experiment.
- The practice checklist in `week1-notes.md` distinguishes prepared work from tasks that still need manual execution.

## Security

Only placeholders belong in `.env.example`. Never upload `.env`, API keys, tokens, or other credentials.
