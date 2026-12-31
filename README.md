# Glowminds AI Internship — Week 1

**Intern:** Bhavana (`Bhavana16-12`)  
**Internship:** Glowminds AI Internship  
**Week 1 Theme:** How Modern AI Apps Work  
**Primary Source:** Instructor's Week 1 Reading Notes (`Glowminds_Internship_Wk1_AI_Concepts.html`)  
**Submission Deadline:** Sunday, 3 January 2027

This repository contains my Week 1 study notes, supporting docs, and practical Python exercises for the Glowminds AI Internship. The main reading document is [week1-notes.md](week1-notes.md), which covers all 10 concepts in the instructor's exact learning sequence with explanations, original real-life examples, practice tasks, and honest completion tracking.

> **Important:** Do not mark a practice task complete until you have run it locally and recorded the actual output. Never commit `.env` or real API keys.

## Official 10-Concept Learning Sequence and Practical Files

The repository covers **10 concepts** backed by **11 practical Python scripts** in `exercises/` and **2 supporting guides** in `docs/`. Some concepts share a combined script (`embeddings_similarity.py`) while Concept 1 has two scripts (`gemini_llm_call.py` and `temperature_test.py`).

| No. | Concept | Actual Practical File(s) | What the Code Demonstrates (Honest Scope) |
|---:|---|---|---|
| 1 | Large Language Models (LLMs), Tokens, and Next-Token Prediction | [gemini_llm_call.py](exercises/gemini_llm_call.py), [temperature_test.py](exercises/temperature_test.py) | `gemini_llm_call.py` runs single or `--compare-temp` (0.1 vs 1.2) Gemini calls with `--prompt` and `--max-tokens`. `temperature_test.py` compares temperatures `0.0`, `0.5`, and `1.0`. |
| 2 | Prompts and Context | [prompt_engineering.py](exercises/prompt_engineering.py), [prompt_engineering.md](docs/prompt_engineering.md) | Compares Basic, Improved (role/audience/constraints), and Few-Shot prompts using Gemini. |
| 3 | Embeddings and Vector Search | [embeddings_similarity.py](exercises/embeddings_similarity.py), [embeddings_and_similarity.md](docs/embeddings_and_similarity.md) | Combined script using `all-MiniLM-L6-v2` to generate embeddings, print a full cosine similarity matrix, and rank top/bottom sentence pairs (3 guide sentences + 5 original). |
| 4 | Retrieval-Augmented Generation (RAG) | [rag_demo.py](exercises/rag_demo.py) | In-memory RAG pipeline: embeds 5 sample AI docs with `gemini-embedding-001`, computes cosine similarity for a user question, retrieves top-2 docs, and answers strictly from context using Gemini. (Does not persist to a vector DB or emit page/source citations.) |
| 5 | Structured Output and Function Calling | [json_extraction.py](exercises/json_extraction.py) | Demonstrates **structured JSON output** using `response_mime_type="application/json"`. (Does not yet implement Gemini function calling or Pydantic schema validation.) |
| 6 | AI Agents | [react_agent.py](exercises/react_agent.py) | Interactive ReAct-style prompt where Gemini selects between two local tools (`calculator` and `knowledge_search`) in JSON, executes the chosen tool, and writes a grounded answer. (Single tool-selection step per question, not a multi-turn autonomous loop.) |
| 7 | Model Context Protocol (MCP) | [mcp_demo.py](exercises/mcp_demo.py) | Minimal MCP server using `FastMCP` over `stdio` exposing two tools (`calculator`, `knowledge_search`). *(See SDK note below.)* |
| 8 | Workflows and Multi-Agent Systems | [multi_agent.py](exercises/multi_agent.py) | Sequential 3-agent prompt chain: Research Agent → Writer Agent → Reviewer Agent for a user-supplied job role. (No evaluator revision loop back to Writer.) |
| 9 | Evaluation | [evaluation_demo.py](exercises/evaluation_demo.py) | Runs 5 test cases (including 1 unanswerable exam-date query), checks keyword matches, measures response latency, and prints pass/fail/error accuracy. (Does not measure API cost.) |
| 10 | Safety and Fine-Tuning | [ai_security.py](exercises/ai_security.py) | **Offline** security demo checking empty/oversized input, basic prompt-injection phrases (NFKC-normalized), and regex detection for email, phone, and Gemini-style API keys. (Fine-tuning / LoRA is covered conceptually in `week1-notes.md`, not in code.) |

> **Filename note:** Earlier discussions mentioned `gemini_test.py`, `embeddings_test.py`, and `similarity_test.py`. Those files do not exist in this repository; their functionality lives in [gemini_llm_call.py](exercises/gemini_llm_call.py) and [embeddings_similarity.py](exercises/embeddings_similarity.py).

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

GitHub lists files alphabetically inside each folder; the numbered table above is the official learning order.

## Setup — Windows PowerShell

Run from the repository root:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

*(If PowerShell blocks script activation, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, or invoke `.venv\Scripts\python.exe` directly.)*

### Dependency Summary

From [requirements.txt](requirements.txt):

- `google-genai>=1.0.0` — Gemini API scripts (Concepts 1, 2, 4, 5, 6, 8, 9)
- `python-dotenv>=1.0.0` — Loads `.env` variables
- `sentence-transformers>=3.0.0` — Local embeddings & cosine similarity (Concept 3)
- `mcp>=1.0.0` — MCP server demo (Concept 7)

[ai_security.py](exercises/ai_security.py) uses only Python standard library modules (`re`, `unicodedata`) and runs offline with no API key.

## Environment Variables

Open your local `.env` file (copied from [.env.example](.env.example)) and add your real Gemini API key from Google AI Studio:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

All Gemini exercises read both `GEMINI_API_KEY` and `GEMINI_MODEL` (falling back to `gemini-2.5-flash` if `GEMINI_MODEL` is unset) and reject missing or placeholder keys. [rag_demo.py](exercises/rag_demo.py) also calls `gemini-embedding-001` for document and query embeddings.

## Run the Practical Exercises (in Week 1 Order)

Run these commands from the repository root after activating `.venv`:

```powershell
# 1. Large Language Models (LLMs), Tokens, and Next-Token Prediction
python exercises/gemini_llm_call.py
python exercises/gemini_llm_call.py --compare-temp
python exercises/temperature_test.py

# 2. Prompts and Context
python exercises/prompt_engineering.py

# 3. Embeddings and Vector Search
python exercises/embeddings_similarity.py

# 4. Retrieval-Augmented Generation (RAG)
python exercises/rag_demo.py

# 5. Structured Output and Function Calling
python exercises/json_extraction.py

# 6. AI Agents
python exercises/react_agent.py

# 7. Model Context Protocol (MCP)
# Uses stdio transport; intended to be launched by an MCP-compatible host/client.
# Startup log is written to stderr so stdout stays clean for JSON-RPC messages.
python exercises/mcp_demo.py

# 8. Workflows and Multi-Agent Systems
python exercises/multi_agent.py

# 9. Evaluation
python exercises/evaluation_demo.py

# 10. Safety and Fine-Tuning (runs offline, no API key required)
python exercises/ai_security.py
```

## Supporting Documentation

- [Week 1 Reading Notes](week1-notes.md) — Full notes, 2 original examples per concept, practice templates, terminology, and checklist
- [Prompt Engineering Guide](docs/prompt_engineering.md) — Concise reference for Concept 2
- [Text Embeddings and Semantic Similarity](docs/embeddings_and_similarity.md) — Concise reference for Concept 3
- [Assets Guide](assets/README.md) — Where to place manual visual deliverables (e.g., hand-drawn RAG diagram photo)

## Honest Week 1 Checklist

Aligned with the instructor's Week 1 checklist. Live runs completed on **31 Dec 2026** are noted explicitly as executed in my local Windows folder (`C:\Users\pulab\Glowminds-Week1`, Python `.venv` with `google-genai 2.33.0`, `python-dotenv 1.2.5`, `mcp 1.30.0`), while remaining tasks stay unchecked.

- [x] Read and documented all 10 concepts in the official order with own explanations and 2 original real-life examples each ([week1-notes.md](week1-notes.md))
- [x] Public GitHub repository `glowminds-ai-internship` created and organized
- [x] `.env.example` committed with placeholders only, `.env` ignored by [.gitignore](.gitignore), and local `.env` configured with a real `GEMINI_API_KEY` (never committed)
- [x] All 11 repository Python scripts pass syntax compilation (`python -m py_compile`)
- [x] Concept 1 live check: `gemini_test.py` (`gemini-3.5-flash-lite`) & `temperature_test.py` (`0.0`, `0.5`, `1.0`) verified locally *(repo's `gemini_llm_call.py` `--compare-temp` not yet run directly)*
- [x] Concept 2 live check: `prompt_engineering.py` (Basic, Improved, Few-Shot) verified locally
- [x] Concept 3 Gemini embedding check: `embeddings_test.py` (3072-dim) & `similarity_test.py` (`0.8443` vs `0.6755`/`0.6725`) verified locally
- [x] Concept 4 live check: `rag_demo.py` (`what is machine learning` → `0.7343` / `0.6506` + grounded answer) verified locally
- [x] Concept 5 live check: `json_extraction.py` returned valid JSON (`name`, `education`, `skills`, `interest`) locally
- [x] Concept 6 live check: `react_agent.py` (`what is AI` → `knowledge_search` → grounded answer) verified locally
- [x] Concept 7 load/tool check: `mcp_demo.py` registered `Glowminds MCP Server` with `['calculator', 'knowledge_search']` on `mcp 1.30.0`
- [x] Concept 8 live check: `multi_agent.py` completed 3-agent sequential chain (`python developer`) locally
- [x] Concept 9 live check: `evaluation_demo.py` scored **4/5 (80.00%)**, 0 errors, `0.74–0.88s` (avg `0.81s`; TC4 keyword false negative on RAG)
- [x] Concept 10 offline check: `ai_security.py` verified on both this VM and local Windows `.venv` (5/5: SAFE, BLOCKED, WARNING, BLOCKED, SAFE)
- [ ] Run this repository's Sentence Transformers script ([embeddings_similarity.py](exercises/embeddings_similarity.py), `all-MiniLM-L6-v2`) and record its similarity scores (`sentence-transformers` not installed yet)
- [ ] Test [mcp_demo.py](exercises/mcp_demo.py) end-to-end with an MCP-compatible stdio client/host (Concept 7)
- [ ] Run this repository's [gemini_llm_call.py](exercises/gemini_llm_call.py) (`--compare-temp`) directly if recording that separate prompt (optional)
- [ ] Complete remaining manual Week 1 tasks: online tokenizer count, photosynthesis 5-part & few-shot review runs, Perplexity RAG check, hand-drawn college rules RAG diagram photo (`assets/college-rules-rag-diagram.jpg`), and 3-intro JSON chat test
- [ ] Share final repository link with mentor by **Sunday, 3 January 2027**

## Notes on API Keys and Dependencies

- **Security:** Keep real API keys strictly inside your local `.env` file. If a key is ever pushed to GitHub, revoke it immediately in Google AI Studio and create a new one.
- **Model names:** Gemini model names change over time. Set `GEMINI_MODEL` in `.env` if you switch models.
- **Embeddings download:** [embeddings_similarity.py](exercises/embeddings_similarity.py) downloads `all-MiniLM-L6-v2` on first run (requires internet access).
- **MCP Python SDK note:** As noted in the instructor's Week 1 HTML, older tutorials import `FastMCP` while newer SDK examples show `MCPServer` from `mcp.server`. [mcp_demo.py](exercises/mcp_demo.py) currently uses `from mcp.server.fastmcp import FastMCP` (compatible with `mcp` 1.x). Check the installed SDK README if upgrading to a newer major version.
- **Manual assets:** `assets/college-rules-rag-diagram.jpg` has not been uploaded yet; see [assets/README.md](assets/README.md).
