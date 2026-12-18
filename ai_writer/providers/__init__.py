from .base import LLMProvider
from .gemini_provider import GeminiProvider
from .openai_provider import OpenAIProvider


def get_provider(provider_id: str, api_key: str) -> LLMProvider:
    if provider_id == "openai":
        return OpenAIProvider(api_key)
    if provider_id == "gemini":
        return GeminiProvider(api_key)
    raise ValueError(f"Unsupported provider: {provider_id}")