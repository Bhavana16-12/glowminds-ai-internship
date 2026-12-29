# Glowminds AI Internship

**Intern:** Bhavana  
**GitHub:** [Bhavana16-12](https://github.com/Bhavana16-12)  
**Target Repository:** `glowminds-ai-internship`  
**Week 1 Submission Deadline:** Sunday, 3 January 2027

This repository documents my learning notes, original real-life examples, practice tasks, and Python exercises for the **Glowminds AI Internship**.

---

## Folder Structure

```text
glowminds-ai-internship/
├── .env.example                  # Safe environment variable template (no real keys)
├── .gitignore                    # Blocks .env, virtualenvs, caches, and IDE files
├── README.md                     # Repository overview, setup guide, and progress
├── requirements.txt              # Python packages for Week 1 exercises
├── week1-notes.md                # Complete Week 1 notes covering Concepts 1–10
├── assets/
│   └── README.md                 # Location for manual diagram photo / screenshots
└── exercises/
    ├── gemini_llm_call.py        # Concept 1: Gemini API call + temperature comparison
    └── embeddings_similarity.py  # Concept 3: Sentence Transformers similarity matrix
```

---

## Week 1 Coverage (`week1-notes.md`)

All **10 core concepts** from the Week 1 Reading Notes (*How Modern AI Apps Work*) are documented in [`week1-notes.md`](week1-notes.md) with:
- Definition and plain-English explanation
- How it works (diagrams, tables, or code snippets)
- Real-world applications and why it matters
- 2 original real-life examples per concept (**1 college/student + 1 industry/application**, distinct from the guide's examples), each explaining *how it is used*, *Input → Process → Output*, and *why it belongs to that concept*
- Practice tasks — completed where conceptual/design-based, or clearly marked **Pending** where manual execution / API keys are required

| # | Concept | Notes | Practice Task Status |
| :-: | :--- | :-: | :--- |
| 1 | LLMs and Tokens | ✅ Complete | ⏳ Pending local run (`exercises/gemini_llm_call.py` + tokenizer check) |
| 2 | Prompts and Context | ✅ Complete | ✅ Prompts written · ⏳ Live model comparison pending |
| 3 | Embeddings and Vector Search | ✅ Complete | ⏳ Pending local run (`exercises/embeddings_similarity.py`) |
| 4 | RAG (Retrieval-Augmented Generation) | ✅ Complete | ✅ Mermaid flow included · ⏳ Paper diagram photo & Perplexity check pending |
| 5 | Structured Output and Function Calling | ✅ Complete | ✅ Tool design complete · ⏳ Live JSON extraction run pending |
| 6 | AI Agents | ✅ Complete | ✅ ReAct trace & non-agent example complete |
| 7 | MCP (Model Context Protocol) | ✅ Complete | ✅ College MCP server + `filesystem` server analysis complete |
| 8 | Workflows and Multi-Agent Systems | ✅ Complete | ✅ 3-agent cover letter team design complete |
| 9 | Evaluation | ✅ Complete | ✅ 5 college-rules test questions (incl. unanswerable) complete |
| 10 | Safety and Fine-Tuning | ✅ Complete | ✅ `.gitignore`/`.env.example` + injection attack & defence complete · ⏳ Local `.env` pending |

---

## Setup & Running the Practical Exercises

### 1. Create a virtual environment and install dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate      # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure your Gemini API key safely (never commit `.env`)

1. Copy the template:
   ```bash
   cp .env.example .env
   ```
2. Get a free API key from Google AI Studio and set it inside `.env`:
   ```env
   GEMINI_API_KEY=your_actual_key_here
   GEMINI_MODEL=gemini-2.5-flash
   ```
3. Verify `.env` is ignored by Git before committing anything:
   ```bash
   git status
   ```

> **Security rule:** Never hardcode an API key in Python files or push `.env` to GitHub. If a key is ever exposed, revoke it immediately in Google AI Studio and create a new one.

### 3. Run Exercise 1 — Gemini LLM API Call (Concept 1)

```bash
# Single call (default Week 1 prompt)
python exercises/gemini_llm_call.py

# Compare low (0.1) vs. high (1.2) temperature
python exercises/gemini_llm_call.py --compare-temp

# Try a custom prompt
python exercises/gemini_llm_call.py --prompt "Explain RAG to a beginner in 2 lines."
```

### 4. Run Exercise 2 — Embeddings & Similarity (Concept 3)

No API key is required. The first run downloads `all-MiniLM-L6-v2` locally.

```bash
python exercises/embeddings_similarity.py
```

The script compares the 3 original sentences from the Week 1 notes plus 5 additional sentences, prints the cosine similarity matrix, and lists the top 5 most similar and bottom 3 least similar pairs.

---

## Notes on Execution Integrity

- No API responses, token counts, or similarity scores have been fabricated.
- Every task requiring a real API key, local package execution, online tool check, or hand-drawn photo is clearly marked **Pending** inside [`week1-notes.md`](week1-notes.md) with fill-in templates ready for actual results.
