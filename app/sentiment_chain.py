"""Sentiment chain integration using LangChain + Ollama (optional).

This module attempts to create a LangChain LLM chain using Ollama if
available. If imports or runtime configuration are missing, it falls
back to a small heuristic so the API remains usable during local
development.
"""

from typing import Dict

class SentimentChain:
    def __init__(self):
        self.use_llm = False
        try:
            # Try to import LangChain + Ollama integration. If this fails we
            # will keep use_llm=False and use the heuristic fallback.
            from langchain import LLMChain, PromptTemplate  # type: ignore
            # Ollama provider import; this may vary depending on package
            # versions. We attempt the common import path and catch errors.
            try:
                from langchain.llms import Ollama  # type: ignore
            except Exception:
                # Some installations expose an "ollama" module or different path.
                from ollama import Ollama  # type: ignore

            template = (
                "Classify the sentiment of the following text as Positive, Neutral, or Negative.\n"
                "Return only a short label and (optionally) a confidence score.\nText: {text}"
            )

            prompt = PromptTemplate.from_template(template)
            # Construct the Ollama LLM with default settings. Users can
            # configure Ollama via environment variables or local daemon.
            self.llm = Ollama()
            self.chain = LLMChain(llm=self.llm, prompt=prompt)
            self.use_llm = True
        except Exception:
            self.use_llm = False

    def analyze(self, text: str) -> Dict:
        """Return a dict with keys `sentiment`, `score`, `raw`.

        If an LLM is available it will be used; otherwise a small
        heuristic recognizes a few positive/negative tokens.
        """
        if self.use_llm:
            try:
                raw = self.chain.run(text=text)
                # Best-effort parsing: if the model returns something like
                # "Positive (0.93)" we'll return the label in `sentiment`.
                label = raw.strip().splitlines()[0]
                return {"sentiment": label, "score": None, "raw": raw}
            except Exception:
                # If the remote LLM call fails, fall back to heuristic.
                pass

        # Heuristic fallback
        txt = text.lower()
        positive = ["good", "great", "happy", "love", "excellent", "awesome"]
        negative = ["bad", "terrible", "hate", "awful", "worst", "horrible"]

        if any(w in txt for w in positive):
            sentiment = "Positive"
        elif any(w in txt for w in negative):
            sentiment = "Negative"
        else:
            sentiment = "Neutral"

        return {"sentiment": sentiment, "score": None, "raw": None}
