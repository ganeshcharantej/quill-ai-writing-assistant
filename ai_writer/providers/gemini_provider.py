"""Google Gemini provider implementation."""
from __future__ import annotations

from collections.abc import Iterator

from google import genai
from google.genai import types

from .base import LLMProvider


class GeminiProvider(LLMProvider):
    def __init__(self, api_key: str) -> None:
        self.client = genai.Client(api_key=api_key)

    def stream_generate(
        self,
        *,
        system_prompt: str,
        user_prompt: str,
        model: str,
        temperature: float,
    ) -> Iterator[str]:
        response = self.client.models.generate_content_stream(
            model=model,
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=temperature,
            ),
        )
        for chunk in response:
            if chunk.text:
                yield chunk.text