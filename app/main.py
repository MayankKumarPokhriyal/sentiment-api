from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

from app.sentiment_chain import SentimentChain

app = FastAPI(title="Sentiment API")

class TextIn(BaseModel):
    text: str

class SentimentOut(BaseModel):
    sentiment: str
    score: Optional[float] = None
    raw: Optional[str] = None

chain = SentimentChain()

@app.post("/sentiment", response_model=SentimentOut)
async def analyze(payload: TextIn):
    """Simple wrapper endpoint returning sentiment analysis.

    The implementation delegates to `app.sentiment_chain.SentimentChain`.
    If an LLM is not available the chain will fall back to a heuristic.
    """
    result = chain.analyze(payload.text)
    return SentimentOut(**result)
