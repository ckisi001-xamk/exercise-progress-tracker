"""Local Ollama AIProvider implementation using Ollama's /api/chat HTTP endpoint."""

import json
import re
from typing import Any

import httpx

from app.core.config import settings
from app.services.ai.base import InsightPayload


class AIProviderUnavailableError(RuntimeError):
    """Raised when the upstream AI provider is unreachable, times out, or fails."""


def _strip_code_fences(text: str) -> str:
    cleaned = text.strip()
    match = re.match(r"^```(?:json)?\s*(.*?)\s*```$", cleaned, flags=re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    return cleaned


def normalize_insight_payload(raw_text: str) -> InsightPayload:
    """Parse raw model text into the four guaranteed insight fields without crashing."""
    cleaned = _strip_code_fences(raw_text)
    try:
        parsed = json.loads(cleaned)
    except json.JSONDecodeError:
        parsed = None

    if isinstance(parsed, dict):
        summary_val = parsed.get("summary")
        strengths_val = parsed.get("strengths")
        recommendations_val = parsed.get("recommendations")
        caveats_val = parsed.get("caveats")

        return {
            "summary": str(summary_val).strip() if summary_val is not None else "",
            "strengths": [str(x).strip() for x in strengths_val if str(x).strip()]
            if isinstance(strengths_val, list)
            else [],
            "recommendations": [str(x).strip() for x in recommendations_val if str(x).strip()]
            if isinstance(recommendations_val, list)
            else [],
            "caveats": [str(x).strip() for x in caveats_val if str(x).strip()]
            if isinstance(caveats_val, list)
            else [],
        }

    return {
        "summary": cleaned,
        "strengths": [],
        "recommendations": [],
        "caveats": ["Model response was not valid JSON; returned raw text in summary."],
    }


class OllamaProvider:
    """Calls a local Ollama instance via POST /api/chat (non-streaming)."""

    def __init__(
        self,
        base_url: str | None = None,
        model: str | None = None,
        timeout: float | None = None,
    ) -> None:
        self.base_url = (base_url or settings.ollama_base_url).rstrip("/")
        self.model = model or settings.ollama_model
        self.timeout = timeout if timeout is not None else settings.ollama_timeout_seconds

    def _build_messages(self, context: dict[str, Any]) -> list[dict[str, str]]:
        system_prompt = (
            "You are a concise, data-driven fitness coach. "
            "Analyze ONLY the provided user's training sessions, goals, and stats. "
            "Respond ONLY with valid JSON (no markdown fences) containing exact keys: "
            '"summary" (string), "strengths" (list of strings), '
            '"recommendations" (list of strings), "caveats" (list of strings).'
        )
        user_prompt = (
            "Generate structured training insights based on this user-scoped context:\n"
            f"{json.dumps(context, ensure_ascii=False, default=str)}"
        )
        return [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]

    async def generate_insight(
        self, context: dict[str, Any]
    ) -> InsightPayload | dict[str, Any]:
        """Send context to local Ollama /api/chat and return normalized insight fields."""
        url = f"{self.base_url}/api/chat"
        payload = {
            "model": self.model,
            "messages": self._build_messages(context),
            "stream": False,
            "format": "json",
        }

        try:
            async with httpx.AsyncClient(
                timeout=httpx.Timeout(self.timeout, connect=10.0)
            ) as client:
                response = await client.post(url, json=payload)
                response.raise_for_status()
                data = response.json()
        except httpx.TimeoutException as exc:
            raise AIProviderUnavailableError(
                f"Ollama request timed out after {self.timeout}s. "
                "Try again or increase OLLAMA_TIMEOUT_SECONDS."
            ) from exc
        except httpx.HTTPError as exc:
            raise AIProviderUnavailableError(
                f"Could not reach Ollama at {self.base_url}. "
                "Ensure Ollama is running and the model is pulled."
            ) from exc

        raw_content = data.get("message", {}).get("content", "")
        return normalize_insight_payload(raw_content)
