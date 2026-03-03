from langchain_ollama import ChatOllama

OLLAMA_BASE_URL = "http://localhost:11434"
DEFAULT_MODEL = "llama3.2"


def get_llm(model: str = DEFAULT_MODEL) -> ChatOllama:
    """Return a ChatOllama instance for the given model name."""
    return ChatOllama(model=model, base_url=OLLAMA_BASE_URL)
