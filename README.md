# my-llm-project

A lightweight Python project that talks to a local Ollama model using a simple wrapper and a tiny command-line app.

## Project structure

- `Modelfile` — custom model configuration with a system prompt and generation parameters
- `src/client.py` — wrapper around the Ollama HTTP API
- `src/app.py` — interactive or single-prompt chat application
- `data/` — optional place for document files if you later add RAG
- `requirements.txt` — Python dependencies

## Prerequisites

1. Install Ollama from https://ollama.com
2. Start the Ollama service
3. Pull a model and create the custom one for this project

```bash
ollama serve
ollama pull llama3.2:3b
ollama create my-llm-project -f Modelfile
```

## Setup

```bash
cd my-llm-project
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run the app

Single prompt:

```bash
python src/app.py "Write a short summary of the benefits of local LLMs."
```

Interactive chat:

```bash
python src/app.py
```

## Optional environment variables

```bash
export OLLAMA_BASE_URL="http://localhost:11434"
export OLLAMA_MODEL="my-llm-project"
```

On Windows PowerShell:

```powershell
$env:OLLAMA_BASE_URL = "http://localhost:11434"
$env:OLLAMA_MODEL = "my-llm-project"
```

This project is intentionally simple and easy to extend for RAG or other LLM workflows.
