# Amazon Competitor Analysis — LLM

> Enter an Amazon ASIN + zip code + marketplace domain and get product analysis + competitor insights — powered by a local Ollama LLM.

[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.52-FF4B4B.svg)](https://streamlit.io)
[![Ollama](https://img.shields.io/badge/LLM-Ollama-black.svg)](https://ollama.com)
[![LangChain](https://img.shields.io/badge/langchain-1.2-green.svg)](https://python.langchain.com)
[![uv](https://img.shields.io/badge/manager-uv-8B5CF6.svg)](https://docs.astral.sh/uv/)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE)

No OpenAI API key required — runs 100% locally via Ollama. `langchain-openai` is included as an optional dependency.

## Features

- **Product analysis** (`src/LLM.py:analyze_product`) — estimated price range, key features, target audience, strengths / weaknesses
- **Competitor insights** (`src/LLM.py:get_competitor_insights`) — competitor ASINs in category, pricing comparison, differentiation, Buy Box recommendations
- **11 Amazon marketplaces** — `com`, `co.uk`, `de`, `fr`, `it`, `es`, `ca`, `in`, `com.mx`, `br`, `com.au` (`main.py:reader_input`)
- **Local-first** — `ChatOllama` via `langchain-ollama`; no data leaves your machine

## Demo

<!-- Add a screenshot or GIF to assets/demo.png and uncomment the line below -->
<!-- ![Demo](assets/demo.png) -->

Run the app and open the URL Streamlit prints (default `http://localhost:8501`):

```powershell
streamlit run main.py
```

## Quick Start

### Prerequisites

- Python 3.13 (see `.python-version`)
- [uv](https://docs.astral.sh/uv/) package manager
- [Ollama](https://ollama.com) installed locally

### 1. Install

```powershell
uv sync
```

### 2. Start Ollama and pull the model

In a separate terminal:

```powershell
ollama serve
ollama pull llama3.2
```

> The default model is `llama3.2`. Any Ollama-compatible model works — set `OLLAMA_MODEL` to change it.

### 3. Configure (optional)

Create a `.env` file in the project root (gitignored). All vars have defaults:

```ini
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
OLLAMA_TEMPERATURE=0.3
```

Loaded via `python-dotenv` in `src/LLM.py:load_dotenv()`.

### 4. Run

```powershell
streamlit run main.py
```

Enter an ASIN (e.g., `B0B1MZ5K6L`), a zip/postal code (e.g., `10001`), select a domain, and click **Analyze**.

> Do not use `python main.py` — the entrypoint is a Streamlit app and must be launched with `streamlit run`.

## Configuration

| Variable | Default | Description |
|---|---|---|
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama API base URL (`src/LLM.py:9`) |
| `OLLAMA_MODEL` | `llama3.2` | Model name — must be pulled via `ollama pull` (`src/LLM.py:10`) |
| `OLLAMA_TEMPERATURE` | `0.3` | Sampling temperature (`src/LLM.py:11`) |

## How It Works

```
main.py (Streamlit UI)
  └─► src/services.py:run_analysis(asin, domain, geo)
        ├─► src/LLM.py:analyze_product      ─┐
        └─► src/LLM.py:get_competitor_insights ─┤─► ChatOllama ─► StrOutputParser
```

- `main.py` collects input and renders results (`display_results`).
- `src/services.py` orchestrates the two LLM calls.
- `src/LLM.py` builds `ChatPromptTemplate` chains and invokes the local model via `get_llm()`.

## Project Structure

```
main.py              # Streamlit entrypoint — ASIN/geo/domain form + results
src/
  LLM.py             # ChatOllama integration (get_llm, analyze_product, get_competitor_insights)
  services.py        # run_analysis orchestrator
  db.py              # stub — TinyDB planned
  oxylabs_client.py  # stub — Oxylabs scraping planned
  __init__.py
pyproject.toml       # project metadata (PyPI name ai-wed-scraping is stale, kept as-is)
uv.lock              # locked dependencies
.python-version      # 3.13
```

## Tech Stack

| Layer | Technology |
|---|---|
| UI | [Streamlit](https://streamlit.io) `>=1.52` |
| LLM | [Ollama](https://ollama.com) + [langchain-ollama](https://python.langchain.com/docs/integrations/chat/ollama) `>=1.1` + `langchain` `>=1.2` |
| Env | `python-dotenv` `>=1.2` |
| DB (planned) | `tinydb` `>=4.8` |
| Package manager | `uv` |

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `Connection refused` / empty results | Ollama not running | `ollama serve` in a separate terminal; check `OLLAMA_BASE_URL` |
| `model not found` | Model not pulled | `ollama pull llama3.2` (or your `OLLAMA_MODEL`) |
| `ollama: command not found` | Ollama not installed | Install from https://ollama.com |
| Odd / generic insights | LLM is generative, not live Amazon data | Expected for now — real scraping is stubbed (see Roadmap) |

## Roadmap & Known Limitations

- Current insights are **LLM-generated**, not live-scraped Amazon prices — `oxylabs_client.py` and `db.py` are intentional stubs.
- No tests, lint, or CI configured yet.
- `QWEN.md` is orphaned from an earlier toolchain — not authoritative.
- PyPI name `ai-wed-scraping` is historical and kept as-is.

## Contributing

```powershell
uv sync
# make changes on a branch, then open a PR
```

Secrets go in `.env` (gitignored) — never commit them. See `AGENTS.md` for agent-oriented repo guidance.

## License

[GPL-3.0](LICENSE)
