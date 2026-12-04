"""Factory and FastAPI dependency for selecting the active AIProvider."""

from app.core.config import settings
from app.services.ai.base import AIProvider
from app.services.ai.cloud import CloudProvider
from app.services.ai.ollama import OllamaProvider


def get_ai_provider(provider_name: str | None = None) -> AIProvider:
    """Return the configured AIProvider implementation or fail fast on unknown values."""
    selected = (provider_name if provider_name is not None else settings.ai_provider).strip().lower()

    if selected == "ollama":
        return OllamaProvider()
    if selected == "cloud":
        return CloudProvider()

    raise ValueError(
        f"Unsupported AI_PROVIDER '{selected}'. Expected one of: 'ollama', 'cloud'."
    )
