"""AI coaching insights API router."""

from fastapi import APIRouter, Depends, HTTPException, status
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


def _resolve_provider() -> AIProvider:
    try:
        return get_ai_provider()
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(exc),
        ) from exc


@router.post(
    "/insights",
    response_model=InsightResponse,
    summary="Generate personalized AI training insights for the current user",
)
async def create_ai_insight(
    payload: InsightRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    provider: AIProvider = Depends(_resolve_provider),
) -> InsightResponse:
    try:
        return await generate_user_insight(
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
