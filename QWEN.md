# AI Wedding Scraping Project

## Project Overview

This is a Python-based web scraping project named "ai-wed-scraping" that is designed to use AI technologies for scraping and processing wedding-related data. The project is in its initial stages with a basic structure set up but no actual implementation yet.

The project leverages several key technologies:
- **LangChain**: For building applications with language models
- **OpenAI**: For AI-powered processing capabilities
- **Streamlit**: For creating web-based interfaces
- **TinyDB**: For lightweight database storage
- **Python-dotenv**: For managing environment variables

## Project Structure

```
ai-wed-scraping/
├── .git/                 # Git repository
├── .venv/               # Python virtual environment
├── src/                 # Source code directory
│   ├── __init__.py      # Package initialization (currently empty)
│   ├── .env             # Environment variables (currently empty)
│   ├── db.py            # Database module (currently empty)
│   ├── LLM.py           # Language model module (currently empty)
│   ├── oxylabs_client.py # Web scraping client (currently empty)
│   └── services.py      # Core services (currently empty)
├── main.py              # Main application entry point
├── pyproject.toml       # Project dependencies and metadata
├── uv.lock             # Dependency lock file
├── .python-version      # Python version specification
├── .gitignore          # Git ignore patterns
├── README.md           # Project documentation (currently empty)
└── QWEN.md             # This file
```

## Dependencies

The project uses the following key dependencies as defined in `pyproject.toml`:
- `langchain>=1.2.0`
- `langchain-openai>=1.1.6`
- `openai>=2.14.0`
- `python-dotenv>=1.2.1`
- `streamlit>=1.52.2`
- `tinydb>=4.8.2`

## Building and Running

### Prerequisites
- Python 3.13 or higher (as specified in pyproject.toml)

### Setup
1. Clone the repository
2. Create a virtual environment: `python -m venv .venv`
3. Activate the virtual environment:
   - On Windows: `.venv\Scripts\activate`
   - On Unix/Mac: `source .venv/bin/activate`
4. Install dependencies using `uv` (as indicated by the uv.lock file):
   ```bash
   uv sync
   ```

### Running the Application
To run the main application:
```bash
python main.py
```

This will currently output "Hello from ai-wed-scraping!" as the main.py file only contains a basic print function.

## Development Conventions

Since the project is in its initial stages, the following conventions should be followed:

1. **Environment Variables**: Store sensitive information in the `.env` file and load them using `python-dotenv`
2. **Database**: Use TinyDB for lightweight local storage needs
3. **AI Integration**: Leverage LangChain and OpenAI for AI-powered scraping and processing
4. **Web Interface**: Use Streamlit for creating interactive web-based interfaces
5. **Scraping**: The oxylabs_client.py module is intended for web scraping functionality

## Project Status

The project is currently in the initial setup phase:
- Basic project structure is in place
- Dependencies are defined in pyproject.toml
- Virtual environment is configured
- All source files are currently empty placeholders
- No actual scraping or AI functionality has been implemented yet

## Future Implementation Notes

Based on the file structure, the following components are planned:
- Database integration in `db.py`
- Language model functionality in `LLM.py`
- Web scraping client using Oxylabs in `oxylabs_client.py`
- Core services in `services.py`
- Package initialization in `__init__.py`

The project appears to be designed for AI-powered web scraping of wedding-related data, potentially with a Streamlit-based UI for interaction and visualization.