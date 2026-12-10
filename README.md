# lang_chain — subscription-support RAG experiment

> **Status: early experiment, superseded by [RAGHAVA-BOT-Q-A](https://github.com/parth656/RAGHAVA-BOT-Q-A).**
> Kept for reference. Only the "new customer" flow exists; `admin.py` and `existing_customer.py` are empty placeholders.

A small question-answering bot for a **fictional** streaming-subscription company. It answers from a policy PDF and a customer CSV, and decides whether the user's message needs a support ticket.

## What is in here

| File | What it does |
|---|---|
| `common.py` | `Rag` class: loads the PDF and CSV from `data/`, splits into 200-character chunks (20 overlap), embeds with `sentence-transformers/all-MiniLM-L6-v2`, stores in Chroma (`chroma_db/`), retrieves the top 5 chunks. Also `Helper.send_email` (Gmail SMTP, attachments) and a `Rag.generation` method that calls Gemini through the `google-genai` SDK. |
| `build_index.py` | Builds the Chroma index (was called `test.py`; renamed so pytest does not run it). |
| `new_customer.py` | LangGraph with one node: retrieve context → ask Gemini for JSON `{"content", "raiseTicket"}` → print it. |
| `llm_json.py` | Reads the JSON out of a Gemini reply whether it is a string, a list of content blocks, or wrapped in code fences. |
| `data/` | `netflix_style_customer_subscription_policy.pdf` (7 pages, fictional policy dated 21 July 2026, not any real company's terms) and `netflix_subscription_customers_1000.csv` (1,000 synthetic customers; every row is marked "Synthetic data for demo/testing only"). |

## Run it

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # then put your key in GEMINI_API_KEY
python build_index.py       # once; creates chroma_db/
python new_customer.py      # asks for a question on stdin
pip install pytest && python -m pytest -q   # tests for the JSON parsing helper
```

For `Helper.send_email` also set `SENDER_EMAIL` and `SENDER_PASSWORD` (a Gmail app password). Nothing calls it yet.

## Known limitations

- **Chunking is too small for the CSV.** Each customer row is about 1,500 characters, but chunks are 200, so one row is cut into roughly eight pieces and a retrieved chunk can lack the customer ID it belongs to. The policy PDF suits 200-character chunks better than the CSV does.
- **No access control.** The same index holds the policy and every customer's rows, so a question from a "new customer" can retrieve another customer's data. That is harmless with this synthetic data and would be a privacy hole with real data. Separate indexes per audience would fix it.
- **No tests of the retrieval or the graph**, only of the JSON parsing. Answer quality has not been measured.
- `requirements.txt` is unpinned apart from langgraph / langchain-google-genai, and lists some packages the code does not import (flask, scikit-learn, deep-translator, docx2txt, langchain-experimental).
- The model name in the code is `gemini-3.1-flash-lite`; check it is still available to your key before running.

## License

No licence file yet; add one if you want others to reuse this.
