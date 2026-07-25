# AI Syllabus Generator

A Python CLI tool that generates a complete academic syllabus using `llama3.1:8b` via Ollama, structured around Bloom's Taxonomy.

## What It Generates
- Course objectives & outcomes (with Bloom's tags)
- Program objectives & outcomes
- Unit-wise syllabus with topics and subtopics
- Textbook and reference book suggestions
- YouTube learning suggestions
- Optional text file export

## Requirements
- Python 3.10+
- Ollama installed locally
- `llama3.1:8b` pulled in Ollama

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama serve
ollama pull llama3.1:8b
```

## Run

```powershell
python main.py
```

## Project Structure

```
syllabus-generator/
├── syllabus_generator/
│   ├── __init__.py
│   ├── config.py          # Constants, model config, section labels
│   ├── prompts.py         # All LLM prompt templates
│   ├── ollama_client.py   # Ollama API calls
│   ├── parsers.py         # JSON parsing utilities
│   ├── generators.py      # Section generation functions
│   ├── display.py         # CLI output and file saving
│   └── cli.py             # User input, menu, main loop
├── main.py
├── requirements.txt
└── README.md
```

## Notes
- Ollama must be running at `http://localhost:11434`
- Output saved as UTF-8 `.txt` when save option is selected
  All right are reserved
  
