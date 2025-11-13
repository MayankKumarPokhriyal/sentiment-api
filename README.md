# Sentiment API (FastAPI + LangChain + Ollama)

This repository provides a starter Sentiment Analysis HTTP API built with:

- FastAPI for the web API
- LangChain for chaining LLM prompts
- Ollama (Llama 3) as an optional local/hosted LLM backend

This is an initial scaffold. Replace and extend the code in `app/` to fit
your deployment and model configurations.

Quick start

1. Create and activate the venv (already provided in this repo):

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. Run the API locally:

   ```bash
   uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
   ```

3. POST JSON {"text":"I love this"} to `/sentiment`.

Notes

- The `app/sentiment_chain.py` will attempt to use LangChain + Ollama if
  available; otherwise it falls back to a small heuristic so the API stays
  usable during development.
- Configure Ollama (local daemon or host) per your environment and
  the `langchain-ollama` docs when you want LLM-powered sentiment.
