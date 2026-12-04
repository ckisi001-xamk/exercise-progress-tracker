"""AI coaching insights API router with per-user TTL cache and rate limiting (S5-11)."""

from collections import defaultdict, deque
import time
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.core.deps import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.ai import InsightRequest, InsightResponse
from app.services.ai.base import AIProvider
from app.services.ai.cloud import AIProviderNotConfiguredError
from app.services.ai.factory import get_ai_provider
from app.services.ai.insights import generate_user_insight
from app.services.ai.ollama import AIProviderUnavailableError

router = APIRouter(prefix="/ai", tags=["ai"])

# S5-11: Per-user TTL cache (seconds) and sliding-window rate limit
CACHE_TTL_SECONDS = 300.0
RATE_LIMIT_WINDOW_SECONDS = 60.0
RATE_LIMIT_MAX_REQUESTS = 5

_insight_cache: dict[tuple[str, str, str], tuple[float, InsightResponse]] = {}
_user_request_timestamps: dict[str, deque[float]] = defaultdict(deque)


def _resolve_provider() -> AIProvider:
    try:
        return get_ai_provider()
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(exc),
        ) from exc


def _enforce_rate_limit(user_id: str, now: float) -> None:
    timestamps = _user_request_timestamps[user_id]
    cutoff = now - RATE_LIMIT_WINDOW_SECONDS
    while timestamps and timestamps[0] < cutoff:
        timestamps.popleft()
    if len(timestamps) >= RATE_LIMIT_MAX_REQUESTS:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Rate limit exceeded for AI insights. Please wait a minute before generating again.",
        )
    timestamps.append(now)


@router.post(
    "/insights",
    response_model=InsightResponse,
    summary="Generate personalized AI training insights for the current user",
)
async def create_ai_insight(
    payload: InsightRequest,
    response: Response,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    provider: AIProvider = Depends(_resolve_provider),
) -> InsightResponse:
    now = time.monotonic()
    user_key = str(current_user.id)
    focus_key = (payload.focus or "").strip().lower()
    cache_key = (user_key, payload.period, focus_key)

    cached_entry = _insight_cache.get(cache_key)
    if cached_entry is not None:
        expires_at, cached_response = cached_entry
        if now < expires_at:
            response.headers["X-AI-Cache"] = "HIT"
            return cached_response
        del _insight_cache[cache_key]

    _enforce_rate_limit(user_key, now)

    try:
        result = await generate_user_insight(
            db=db,
            user_id=current_user.id,
            provider=provider,
            period=payload.period,
            focus=payload.focus,
        )
    except AIProviderNotConfiguredError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(exc),
        ) from exc
    except AIProviderUnavailableError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(exc),
        ) from exc

    _insight_cache[cache_key] = (time.monotonic() + CACHE_TTL_SECONDS, result)
    response.headers["X-AI-Cache"] = "MISS"
    return result
