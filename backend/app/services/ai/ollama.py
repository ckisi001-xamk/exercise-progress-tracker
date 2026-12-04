"""Local Ollama AIProvider implementation using Ollama's /api/chat HTTP endpoint."""

import json
from typing import Any

import httpx

from app.core.config import settings
from app.services.ai.base import InsightPayload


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
            "Analyze the user's training sessions, goals, and stats. "
            "Respond ONLY with valid JSON containing exact keys: "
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
        """Send context to local Ollama /api/chat and return parsed insight dictionary."""
        url = f"{self.base_url}/api/chat"
        payload = {
            "model": self.model,
            "messages": self._build_messages(context),
            "stream": False,
            "format": "json",
        }

        async with httpx.AsyncClient(timeout=httpx.Timeout(self.timeout, connect=10.0)) as client:
            response = await client.post(url, json=payload)
            response.raise_for_status()
            data = response.json()

        raw_content = data.get("message", {}).get("content", "").strip()
        try:
            parsed = json.loads(raw_content)
            if isinstance(parsed, dict):
                return {
                    "summary": str(parsed.get("summary", "")),
                    "strengths": [str(x) for x in parsed.get("strengths", [])],
                    "recommendations": [str(x) for x in parsed.get("recommendations", [])],
                    "caveats": [str(x) for x in parsed.get("caveats", [])],
                }
        except json.JSONDecodeError:
            pass

        return {
            "summary": raw_content,
            "strengths": [],
            "recommendations": [],
            "caveats": ["Model response was not valid JSON; returned raw text in summary."],
        }
