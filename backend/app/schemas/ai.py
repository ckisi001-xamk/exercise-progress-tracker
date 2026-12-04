"""Pydantic request and response schemas for AI coaching insights."""

from typing import Literal, Optional
from pydantic import BaseModel, Field


class InsightRequest(BaseModel):
    period: Literal["week", "month"] = Field(
        default="week",
        description="Time window for context aggregation ('week' or 'month').",
    )
    focus: Optional[str] = Field(
        default=None,
        max_length=100,
        description="Optional coaching emphasis (e.g. 'recovery', 'endurance').",
    )


class InsightResponse(BaseModel):
    summary: str = Field(default="")
    strengths: list[str] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)
    caveats: list[str] = Field(default_factory=list)
