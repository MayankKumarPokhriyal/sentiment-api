import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import OllamaLLM


# --- Config ---
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")


# Initialize local Ollama model
llm = OllamaLLM(
    model=OLLAMA_MODEL,
    base_url=OLLAMA_BASE_URL,
    temperature=0.0,
)

prompt = PromptTemplate(
    input_variables=["text"],
    template=(
        "Analyze the sentiment of this text and return ONLY JSON.\n\n"
        "Valid JSON format:\n"
        "{{\n"
        "  \"sentiment\": \"positive\" | \"negative\" | \"neutral\",\n"
        "  \"explanation\": \"short one-sentence explanation\"\n"
        "}}\n\n"
        "Text: {text}"
    )
)

parser = StrOutputParser()

# LCEL (LangChain Expression Language) pipeline
chain = prompt | llm | parser


def analyze_sentiment(text: str) -> str:
    """Run the LCEL pipeline and return the raw JSON string output."""
    return chain.invoke({"text": text})