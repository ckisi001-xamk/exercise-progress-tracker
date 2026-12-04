"""Application service orchestrating user-scoped context building and AIProvider calls."""

from typing import Optional
import uuid

from sqlalchemy.orm import Session

from app.schemas.ai import InsightResponse
from app.services.ai.base import AIProvider
from app.services.ai.context import PeriodType, build_user_context


async def generate_user_insight(
    *,
    db: Session,
    user_id: uuid.UUID,
    provider: AIProvider,
    period: PeriodType = "week",
    focus: Optional[str] = None,
) -> InsightResponse:
    """Build current-user context and request structured insight from the active AIProvider."""
    context = build_user_context(
        db=db,
        user_id=user_id,
        period=period,
        focus=focus,
    )
    raw_insight = await provider.generate_insight(context)
    return InsightResponse.model_validate(raw_insight)
