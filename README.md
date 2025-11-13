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

Quick start(Run Locally)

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

3. Open Swagger UI:
    http://127.0.0.1:8000/docs

4. Test the API by sending:
    ```bash
    POST /analyze-sentiment
    Body: {"text": "I love this API!"}
    ```

Running with Docker

1. Build the Docker image:
    ```bash
    docker build -t sentiment-api .
    ```

2. Run the container:
    ```bash
    docker run -p 8000:8000 \
    -e OLLAMA_BASE_URL=http://host.docker.internal:11434 \
    -e OLLAMA_MODEL=llama3 \
    sentiment-api
    ```

3. Open the API:
    http://localhost:8000/docs

Notes

- The application uses LangChain and the Ollama Llama3 model for local inference.
- Ensure Ollama is installed and running on your machine:
    ```bash
    curl http://localhost:11434/api/tags
    ```
- Modify the prompt or pipeline in app/sentiment_chain.py to add custom logic.

⸻

