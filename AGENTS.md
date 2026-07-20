# AGENTS.md

## Project

Amazon competitor analysis — Streamlit app that takes an ASIN + zip code + domain and returns product insights using local Ollama LLMs.

PyPI project name is `ai-wed-scraping` (stale name, keep as-is).

## Stack

- **Python 3.13** (`.python-version`, `requires-python = ">=3.13"`)
- **Dependencies**: `langchain`, `langchain-ollama`, `langchain-openai`, `openai`, `streamlit`, `tinydb`, `python-dotenv`
- **Package manager**: `uv` (see `uv.lock`)
- **LLM backend**: Ollama (local), configured via `.env` vars:
  - `OLLAMA_BASE_URL` (default `http://localhost:11434`)
  - `OLLAMA_MODEL` (default `llama3.2`)
  - `OLLAMA_TEMPERATURE` (default `0.3`)

## Commands

```powershell
uv sync                  # install deps
uv add <package>         # add dependency
streamlit run main.py    # run the app (not python main.py)
```

## Structure

```
main.py              # entrypoint — Streamlit UI
src/
  __init__.py        # package init (was _init__.py — single-underscore bug fixed)
  LLM.py             # Ollama integration via ChatOllama (get_llm, analyze_product, get_competitor_insights)
  db.py              # TinyDB module (placeholder)
  oxylabs_client.py  # Oxylabs scraping client (placeholder)
  services.py        # orchestration layer — calls LLM for analysis
```

## Known issues

- `QWEN.md` is stale/orphaned from an earlier toolchain; not authoritative
- `src/db.py`, `src/oxylabs_client.py` are empty stubs
- `README.md` is empty

## Conventions

- Load secrets from `.env` (gitignored) via `python-dotenv`
- `.env` is gitignored — never commit secrets
- Ollama must be running locally before the app will produce results
