"""AIProvider protocol defining the contract for coaching insight providers."""

from typing import Any, Protocol, TypedDict, runtime_checkable


class InsightPayload(TypedDict):
    """Structured coaching output expected from any AIProvider implementation."""

    summary: str
    strengths: list[str]
    recommendations: list[str]
    caveats: list[str]


@runtime_checkable
class AIProvider(Protocol):
    """Vendor-agnostic interface for generating training insights from user context."""

    async def generate_insight(
        self, context: dict[str, Any]
    ) -> InsightPayload | dict[str, Any]:
        """Generate structured coaching feedback from a user-scoped context dictionary.

        Expected return structure:
            {
                "summary": str,
                "strengths": list[str],
                "recommendations": list[str],
                "caveats": list[str],
            }
        """
        ...
