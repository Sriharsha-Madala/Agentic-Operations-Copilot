from langchain_openai import ChatOpenAI
from app.core.config import settings


def get_llm():
    if not settings.openai_api_key:
        raise RuntimeError("OPENAI_API_KEY is not configured")
    return ChatOpenAI(model=settings.openai_chat_model,
                      api_key=settings.openai_api_key, temperature=0,
                      timeout=30, max_retries=1)
