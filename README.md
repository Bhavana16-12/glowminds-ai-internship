# Glowminds AI Internship - Week 1

Hi, I'm Bhavana (`Bhavana16-12`). I'm a Computer Science and Engineering (Artificial Intelligence) student, and this is the repository for my first week of the Glowminds AI Internship.

During college I've covered quite a few CSE and AI subjects, and while preparing for placements I've also been spending time on programming, problem-solving, and other technical topics. That helped me follow along here, though I'm definitely still learning and don't have everything mastered. This internship gave me a chance to try modern AI ideas in a more hands-on way and see how they actually fit into real applications instead of just reading theory.

Week 1 was about **How Modern AI Apps Work**, based on the reading guide my mentor shared (`Glowminds_Internship_Wk1_AI_Concepts.html`). I went through all 10 topics, tried out Python scripts for each one, took notes in my own words in [week1-notes.md](week1-notes.md), and noted what worked and what still needs work.

Submission date: **Sunday, 3 January 2027**

---

## What I Worked On (10 Concepts, 11 Scripts)

GitHub displays files alphabetically, so here is the actual order we studied them in. Concept 1 has two scripts, and Concept 3 puts both embeddings and similarity inside one file.

1. **Large Language Models (LLMs), Tokens, and Next-Token Prediction**
   [gemini_llm_call.py](exercises/gemini_llm_call.py), [temperature_test.py](exercises/temperature_test.py)
   I wanted to see how calling Gemini from Python feels and what temperature actually changes. `gemini_llm_call.py` lets you pass `--prompt`, `--max-tokens`, and `--compare-temp` (`0.1` vs `1.2`). `temperature_test.py` asks the same question at `0.0`, `0.5`, and `1.0`. Setting `max_output_tokens=200` also made it obvious how replies get cut off mid-sentence when the token limit is low.

2. **Prompts and Context**
   [prompt_engineering.py](exercises/prompt_engineering.py), [prompt_engineering.md](docs/prompt_engineering.md)
   Here I compared a very basic prompt with one that gives a role, audience, and word limit, plus a few-shot prompt. It was surprising how much cleaner and more focused the answer became just by changing how I asked.

3. **Embeddings and Vector Search**
   [embeddings_similarity.py](exercises/embeddings_similarity.py), [embeddings_and_similarity.md](docs/embeddings_and_similarity.md)
   This helped me understand how text gets turned into number vectors so code can compare meaning instead of just matching exact words. The script uses `all-MiniLM-L6-v2` on 8 sentences (3 from the notes and 5 I added). I haven't run this exact file yet since `sentence-transformers` isn't installed on my setup yet.

4. **Retrieval-Augmented Generation (RAG)**
   [rag_demo.py](exercises/rag_demo.py)
   I got a much clearer picture of how RAG works by coding a tiny version: it embeds 5 short AI notes with `gemini-embedding-001`, finds the top 2 matches for whatever question you type using cosine similarity, and asks Gemini to answer only from those. It's pretty simple right now, so everything stays in memory (no vector database) and it doesn't include page or source citations.

5. **Structured Output and Function Calling**
   [json_extraction.py](exercises/json_extraction.py)
   This script takes a short text intro and asks Gemini to return clean JSON using `response_mime_type="application/json"`. Right now it only does JSON extraction - I still haven't tried adding actual function calling or Pydantic validation in code.

6. **AI Agents**
   [react_agent.py](exercises/react_agent.py)
   I explored how an AI can pick a tool instead of answering purely from memory. Gemini chooses between `calculator` and `knowledge_search`, runs it, and writes an answer from the tool output. It only does one tool-selection step per question though, not a full multi-step loop with a step limit.

7. **Model Context Protocol (MCP)**
   [mcp_demo.py](exercises/mcp_demo.py)
   MCP was a new topic for me. This file sets up a small `FastMCP` server over `stdio` with two tools (`calculator` and `knowledge_search`). I checked that it loads properly and exposes both tools on `mcp 1.30.0`, but I haven't hooked it up to a real MCP client/host yet. Also, newer SDK docs use `MCPServer` from `mcp.server`, whereas this file uses `FastMCP`.

8. **Workflows and Multi-Agent Systems**
   [multi_agent.py](exercises/multi_agent.py)
   Instead of putting everything into one giant prompt, this script splits cover letter writing across three roles in order for any job role you enter: Research Agent -> Writer Agent -> Reviewer Agent. It runs straight through once right now, with no loop sending reviewer feedback back to the writer.

9. **Evaluation**
   [evaluation_demo.py](exercises/evaluation_demo.py)
   I realized testing AI answers by eye isn't enough when outputs change. This script runs 5 fixed questions (including 1 exam-date question with no answer), checks keywords, and prints the response time. It doesn't measure API cost, and one interesting thing I noticed when running it is that plain keyword matching can mark a right answer as failed (that happened on my RAG test case because it used "fetching" and "knowledge base" instead of "retrieve" and "context").

10. **Safety and Fine-Tuning**
    [ai_security.py](exercises/ai_security.py)
    This one runs completely offline without any API key. It checks for empty or very long inputs, basic prompt-injection phrases, and regex matches for emails, phone numbers, and Gemini-style API keys. Fine-tuning / LoRA is something I only read about and wrote down in `week1-notes.md` - I didn't code a fine-tuning script this week.

*Quick note on filenames:* In my separate local Windows practice folder (`C:\Users\pulab\Glowminds-Week1`), a few files are named `gemini_test.py`, `embeddings_test.py`, and `similarity_test.py`. In this GitHub repo, the matching scripts are `gemini_llm_call.py` and `embeddings_similarity.py`.

---

## Folder Structure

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

Run these from the main folder of this repository:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

If PowerShell doesn't let you activate `.venv`, you can just call `.venv\Scripts\python.exe` directly instead of `python` (or run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once).

Packages used from [requirements.txt](requirements.txt):
- `google-genai>=1.0.0` - Gemini API calls
- `python-dotenv>=1.0.0` - loads values from `.env`
- `sentence-transformers>=3.0.0` - local embeddings for `embeddings_similarity.py`
- `mcp>=1.0.0` - MCP server for `mcp_demo.py`

(`ai_security.py` only uses Python's built-in modules, so it doesn't need any extra install.)

### API Key and `.env`

After copying [.env.example](.env.example) to `.env`, put your own Gemini API key from Google AI Studio inside `.env`:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

All the Gemini scripts read `GEMINI_API_KEY` and `GEMINI_MODEL` (if `GEMINI_MODEL` isn't set, they use `gemini-2.5-flash`) and stop if the key is missing or still has the placeholder text. `rag_demo.py` also uses `gemini-embedding-001` for embeddings.

Please never commit `.env` or put a real key directly in code. `.env` is ignored by [.gitignore](.gitignore), so only [.env.example](.env.example) stays on GitHub. If a key ever gets pushed by accident, revoke it right away in Google AI Studio and generate a new one.

---

## Running the Scripts

Run these from the repository root:

```powershell
# 1. LLMs, tokens, and next-token prediction
python exercises/gemini_llm_call.py
python exercises/gemini_llm_call.py --compare-temp
python exercises/temperature_test.py

# 2. Prompts and context
python exercises/prompt_engineering.py

# 3. Embeddings and vector search (downloads all-MiniLM-L6-v2 the first time)
python exercises/embeddings_similarity.py

# 4. RAG
python exercises/rag_demo.py

# 5. Structured output and function calling
python exercises/json_extraction.py

# 6. AI agents
python exercises/react_agent.py

# 7. MCP (stdio server for an MCP client; startup message goes to stderr)
python exercises/mcp_demo.py

# 8. Workflows and multi-agent systems
python exercises/multi_agent.py

# 9. Evaluation
python exercises/evaluation_demo.py

# 10. Safety and fine-tuning (works offline, no API key needed)
python exercises/ai_security.py
```

---

## Other Files in the Repo

- [week1-notes.md](week1-notes.md) - my full Week 1 notes, 2 original real-world examples for each concept, practice answers, and key words to know
- [docs/prompt_engineering.md](docs/prompt_engineering.md) - short notes on prompt engineering
- [docs/embeddings_and_similarity.md](docs/embeddings_and_similarity.md) - short notes on embeddings and cosine similarity
- [assets/README.md](assets/README.md) - notes on where I'll add diagrams and screenshots (my hand-drawn RAG diagram photo `assets/college-rules-rag-diagram.jpg` isn't uploaded yet)

---

## My Progress (What I Ran vs. What's Left)

I ran the live tests on **31 Dec 2026** in my local Windows folder (`C:\Users\pulab\Glowminds-Week1`, using `.venv` with `google-genai 2.33.0`, `python-dotenv 1.2.5`, and `mcp 1.30.0`). Anything I haven't actually run or finished yet is left unchecked.

**Done and verified:**
- [x] Read all 10 concepts and wrote my notes + 2 original real-world examples for each in [week1-notes.md](week1-notes.md)
- [x] Created and organized this public GitHub repo (`glowminds-ai-internship`)
- [x] Kept `.env.example` with placeholders only, ignored `.env` in [.gitignore](.gitignore), and kept my real `GEMINI_API_KEY` only in my local `.env`
- [x] Checked all 11 Python scripts in this repo for syntax errors (`py_compile`)
- [x] Concept 1: ran `gemini_test.py` (`gemini-3.5-flash-lite`) and `temperature_test.py` (`0.0`, `0.5`, `1.0`) locally
- [x] Concept 2: ran `prompt_engineering.py` (basic, improved, and few-shot prompts) locally
- [x] Concept 3 (Gemini version): ran `embeddings_test.py` (3072-dim) and `similarity_test.py` (`0.8443` for AI vs AI/ML, `0.6755` for AI/ML vs cricket, `0.6725` for AI vs cricket)
- [x] Concept 4: ran `rag_demo.py` (`what is machine learning` -> `0.7343` / `0.6506` matches and a grounded answer)
- [x] Concept 5: ran `json_extraction.py` and got valid JSON (`name`, `education`, `skills`, `interest`)
- [x] Concept 6: ran `react_agent.py` (`what is AI` -> picked `knowledge_search` and answered from the result)
- [x] Concept 7: loaded `mcp_demo.py` on `mcp 1.30.0` and confirmed `Glowminds MCP Server` lists `calculator` and `knowledge_search`
- [x] Concept 8: ran `multi_agent.py` for `python developer` through all 3 agents
- [x] Concept 9: ran `evaluation_demo.py` and got **4/5 (80.00%)**, 0 errors, `0.74-0.88s` response times *(Test 4 on RAG was actually right; it just failed the strict keyword check)*
- [x] Concept 10: ran `ai_security.py` offline and passed all 5 test cases (SAFE, BLOCKED, WARNING, BLOCKED, SAFE)

**Still left to do:**
- [ ] Install `sentence-transformers`, run [embeddings_similarity.py](exercises/embeddings_similarity.py) (`all-MiniLM-L6-v2`), and add the real similarity scores to `week1-notes.md`
- [ ] Test [mcp_demo.py](exercises/mcp_demo.py) end-to-end with an MCP client/host
- [ ] Run [gemini_llm_call.py](exercises/gemini_llm_call.py) (`--compare-temp`) directly if I want to save that output separately
- [ ] Finish the remaining manual tasks in `week1-notes.md`: online tokenizer count, photosynthesis prompt comparison, 5-review few-shot test, Perplexity check, hand-drawn college rules RAG diagram photo (`assets/college-rules-rag-diagram.jpg`), and 3-intro JSON chat test
- [ ] Share this repo link with my mentor by **Sunday, 3 January 2027**
