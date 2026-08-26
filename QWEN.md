# QWEN.md — AmazonPriceCompetitorAnalysis-llm · 100% ✪ Trophy

> **Source of truth:** `project.faf` (IANA `application/vnd.faf+yaml`, faf 3.0, 19/19 Trophy). This file is the Qwen-optimized mirror. faf is to context what git is to versions — single file, any AI reads it.

## FAF — Project Card (auto-detected + human-verified)

```yaml
faf_version: "3.0"
project:
  name: AmazonPriceCompetitorAnalysis-llm
  goal: "Streamlit ASIN + zip + domain → Ollama LLM product + Buy Box insights"
  main_language: Python 3.13
  type: app
stack: { frontend: Streamlit, backend: Python, runtime: Python 3.13, database: TinyDB (stub), connection: ChatOllama HTTP, hosting: local :8501, build: uv, package_manager: uv, cicd: slotignored }
human_context:
  who: "Amazon sellers / competitor analysts"
  what: "Streamlit competitor analysis — ASIN + zip + domain → LLM insights"
  why: "fast local privacy-preserving pricing & Buy Box intel without paid APIs"
  where: "local Streamlit :8501 + Ollama :11434; deployable to Streamlit Cloud"
  when: "active dev, Python 3.13, production-usable locally"
  how: "Python 3.13 + Streamlit + LangChain + ChatOllama + python-dotenv + uv"
tech_stack: [Python 3.13, Streamlit>=1.52, langchain>=1.2, langchain-ollama>=1.1, langchain-openai>=1.1.6, openai>=2.14, tinydb>=4.8, python-dotenv>=1.2, uv]
```

**Score:** `faf score` → **✪ 100% 19/19 Trophy** · `faf check` → valid · Run `faf sync` to regenerate `CLAUDE.md`/`AGENTS.md` from `project.faf`.

---

## 1. What This Is

Amazon competitor analysis — **Streamlit** app. User enters **ASIN** + **zip/postal code** + **marketplace domain** → local **Ollama** LLM returns **product analysis** + **competitor insights**. No OpenAI key needed (`langchain-openai` is optional). PyPI name `ai-wed-scraping` in `pyproject.toml:2` is stale — **do not rename**.

Stale doc warning: previous `QWEN.md` described "AI Wedding Scraping" + `python main.py` + empty modules — all outdated. This file replaces it.

## 2. Verified Stack (executable truth > prose)

| Slot | Value | Source |
|---|---|---|
| Python | `>=3.13` (`3.13` pinned) | `pyproject.toml:6`, `.python-version:1`, `uv.lock:3` |
| Manager | `uv` | `uv.lock`, `pyproject.toml` deps |
| Entry | `main.py` Streamlit | `main.py:1-42` |
| LLM | `ChatOllama` + `ChatPromptTemplate` + `StrOutputParser` | `src/LLM.py:1-3,14-18` |
| Orchestrator | `run_analysis` → `analyze_product` + `get_competitor_insights` | `src/services.py:1-10`, `src/LLM.py:22,33` |
| Env | `python-dotenv` `load_dotenv()` | `src/LLM.py:7` |
| DB | `tinydb` stub | `src/db.py:0` (empty intentional) |
| Scrape | `oxylabs_client.py` stub | `src/oxylabs_client.py:0` (empty intentional) |
| Hosting | local only, no Docker/CI | `git ls-files` — no `Dockerfile`, `.github/` |

## 3. Commands — Exact (would guess wrong without this)

```powershell
uv sync                  # install (source: uv.lock) — not pip install
uv add <package>         # add dep
streamlit run main.py    # run — NOT python main.py (QWEN.md was wrong)
ollama serve             # terminal A — must be running before Analyze
ollama pull llama3.2     # terminal A — first time only (default model)
```

No tests/lint/typecheck/codegen configured — `pyproject.toml` has no `[tool.*]` scripts; don't search for `pytest`/`ruff`/`mypy`.

## 4. Configuration — `.env` (gitignored via `.gitignore:14`)

Loaded at `src/LLM.py:7-11`. All have defaults — file is optional.

| Variable | Default | Source |
|---|---|---|
| `OLLAMA_BASE_URL` | `http://localhost:11434` | `src/LLM.py:9` |
| `OLLAMA_MODEL` | `llama3.2` | `src/LLM.py:10` |
| `OLLAMA_TEMPERATURE` | `0.3` | `src/LLM.py:11` |

Example `.env`:

```ini
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
OLLAMA_TEMPERATURE=0.3
```

## 5. Architecture — The 4 Files That Matter

```
main.py:1           Streamlit UI — reader_header() + reader_input() + display_results()
  └─► src/services.py:4  run_analysis(asin, domain, geo) dict{product_analysis, competitor_insights}
        ├─► src/LLM.py:22  analyze_product(asin,domain,geo)       — system: Amazon analyst, human: price/features/audience/SWOT
        └─► src/LLM.py:33  get_competitor_insights(asin,domain,geo) — system: competitive intel, human: competitor ASINs/pricing/diff/Buy Box
              └─► src/LLM.py:14  get_llm() → ChatOllama(base_url, model, temperature)
```

**File map (verified `src/` listing):**

| File | Lines | Role | Status |
|---|---|---|---|
| `main.py` | 42 | Streamlit entrypoint, 11 domains: `com, co.uk, de, fr, it, es, ca, in, com.mx, br, com.au` (`main.py:12-16`) | active |
| `src/LLM.py` | 42 | LLM chains | active |
| `src/services.py` | 10 | orchestrator | active |
| `src/__init__.py` | 0 | package init (fixed from `_init__.py` single-underscore bug) | active |
| `src/db.py` | 0 | TinyDB placeholder | **stub — do not implement unless asked** |
| `src/oxylabs_client.py` | 0 | Oxylabs placeholder | **stub — do not implement unless asked** |
| `README.md` | 152 | GitHub README (professional, Option A) | active |
| `AGENTS.md` | 49 | OpenCode guide | active |
| `QWEN.md` | this | Qwen context — you are here | **authoritative** |
| `project.faf` | 49 | IANA FAF source | **authoritative** |

No monorepo — single package, `pyproject.toml:1-15` only package.

## 6. How To Ramp In 30 Seconds (Qwen)

1. `uv sync` → `ollama serve` + `ollama pull llama3.2` → `streamlit run main.py` → open `http://localhost:8501`
2. Input: ASIN `B0B1MZ5K6L`, zip `10001`, domain `com` → click **Analyze** (`main.py:36`)
3. Reads: `product_analysis` + `competitor_insights` Markdown (`main.py:20-25`)
4. Debug LLM: check `OLLAMA_BASE_URL` reachable, `OLLAMA_MODEL` pulled, `temperature` in `src/LLM.py`

## 7. Conventions & Gotchas (hard-earned)

- **Never** run `python main.py` — Streamlit requires `streamlit run`.
- **Never** commit `.env` — gitignored; `load_dotenv()` already handles it.
- **Never** rename PyPI package — `ai-wed-scraping` is historical debt.
- **Never** treat `QWEN.md` (old) or `README.md` (old empty) as design doc — overwritten now.
- **Stubs are intentional** — `db.py`/`oxylabs_client.py` empty by design; implementing them unprompted is scope creep.
- Current insights are **LLM-generative**, not live Amazon scrape — real pricing would need Oxylabs implementation (planned).
- Windows PowerShell is primary shell in examples; `uv` works on all platforms.
- No codegen / migrations / build artifacts — nothing to generate before run.

## 8. For Qwen Model — Instruction Contract

When editing this repo:
- Trust `project.faf` + this file over any other prose.
- Prefer executable sources (`pyproject.toml`, `uv.lock`, `src/*.py`) when docs conflict.
- Keep changes minimal: this repo is 5 source files — don't over-engineer.
- If adding deps, use `uv add` and verify `uv sync` still passes.
- Output facts only — every line here maps to `file:line` above. Empty beats wrong.

## 9. Sync & Maintenance

```powershell
npx --yes faf-cli score     # expect ✪ 100% Trophy
npx --yes faf-cli check     # expect valid
npx --yes faf-cli sync      # push project.faf → CLAUDE.md / AGENTS.md (auto-direction)
npx --yes faf-cli diff      # semantic diff between commits
```

To update context after code changes: edit `project.faf` → `faf sync` → this `QWEN.md` auto-stays in sync. Do not hand-edit `project.faf` slots to `none` when `slotignored` applies.

---

*Generated via `faf-wizard` (FAF 3.0, Trophy) + `faf-context` skill — most token-efficient transfer for Qwen2.5/3 (dense YAML + file:line citations, ~1.2k tokens vs ~3k prose). Honesty rule: only facts stated in goal/README or detected from stack are seeded.*
