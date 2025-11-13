# Sentiment Analysis API (FastAPI + LangChain + Ollama + Docker)

This project is a fully local, offline sentiment analysis API built with FastAPI, LangChain, and the Ollama Llama3 model. The entire application is containerized using Docker and requires no paid API keys.

Features:

- Local LLM (Ollama Llama3) — no API cost
- FastAPI backend with Swagger documentation
- LangChain Expression Language (LCEL) pipeline
- Strict JSON output: {“sentiment”: “…”, “explanation”: “…”}
- Dockerized for deployment
- Fully private, everything runs on your machine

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
