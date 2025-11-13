from fastapi import FastAPI
from pydantic import BaseModel
import json

from app.sentiment_chain import analyze_sentiment


app = FastAPI(
    title="Sentiment Analysis API (LangChain + Ollama)",
    version="1.0"
)


class InputText(BaseModel):
    text: str


@app.post("/analyze-sentiment")
def analyze(input_data: InputText):
    """
    Call LangChain + Ollama pipeline.
    Returns structured JSON.
    """
    raw_output = analyze_sentiment(input_data.text)

    try:
        parsed = json.loads(raw_output)
        return parsed
    except:
        return {"error": "Model did not return valid JSON", "raw": raw_output}