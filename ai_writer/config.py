"""Central settings: providers, models, temperature presets."""
from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class ProviderInfo:
    id: str
    label: str
    env_keys: tuple[str, ...]
    model_env: str
    models: tuple[str, ...]
    max_temperature: float


PROVIDERS: dict[str, ProviderInfo] = {
    "openai": ProviderInfo(
        "openai",
        "OpenAI",
        ("OPENAI_API_KEY",),
        "OPENAI_MODEL",
        ("gpt-4o", "gpt-4o-mini"),
        2.0,
    ),
    "gemini": ProviderInfo(
        "gemini",
        "Gemini",
        ("GEMINI_API_KEY", "GOOGLE_API_KEY"),
        "GEMINI_MODEL",
        ("gemini-2.5-flash", "gemini-2.5-pro"),
        2.0,
    ),
}

DEFAULT_PROVIDER = os.getenv("DEFAULT_PROVIDER", "openai")
if DEFAULT_PROVIDER not in PROVIDERS:
    DEFAULT_PROVIDER = "openai"

TASK_DEFAULT = "Task default"
CUSTOM = "Custom"
TEMPERATURE_PRESETS: dict[str, float] = {
    "Precise": 0.2,
    "Balanced": 0.7,
    "Creative": 1.1,
}
PRESET_CHOICES = [TASK_DEFAULT, *TEMPERATURE_PRESETS, CUSTOM]


def models_for(provider_id: str) -> list[str]:
    """Models for a provider; an env override (e.g. OPENAI_MODEL) is listed first."""
    info = PROVIDERS[provider_id]
    models = list(info.models)
    override = os.getenv(info.model_env)
    if override:
        models = [override] + [m for m in models if m != override]
    return models


def get_api_key(provider_id: str) -> str | None:
    for name in PROVIDERS[provider_id].env_keys:
        value = os.getenv(name)
        if value:
            return value
    return None