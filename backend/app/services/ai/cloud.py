"""Cloud AIProvider stub proving vendor-agnostic provider abstraction."""

from typing import Any

from app.services.ai.base import InsightPayload


class AIProviderNotConfiguredError(RuntimeError):
    """Raised when a selected AIProvider implementation is not configured."""


class CloudProvider:
    """Stub implementation for a future cloud LLM provider.

    Future configuration environment variables (names only, no secrets):
        - CLOUD_AI_API_KEY: API key for the external LLM vendor
        - CLOUD_AI_BASE_URL: Optional custom endpoint URL
        - CLOUD_AI_MODEL: Target cloud model identifier
    """

    async def generate_insight(
        self, context: dict[str, Any]
    ) -> InsightPayload | dict[str, Any]:
        """Fail explicitly until a real cloud LLM integration is configured."""
        raise AIProviderNotConfiguredError(
            "Cloud AI provider is not configured in Sprint 5. "
            "Set AI_PROVIDER=ollama to use the local Ollama runtime."
        )
