"""User-scoped context builder for AI coaching insights (S5-07)."""

from datetime import datetime, timedelta, timezone
from typing import Any, Literal, Optional
import uuid

from sqlalchemy.orm import Session

from app.models.activity_type import ActivityType
from app.models.unit_type import UnitType
from app.services.goal import GoalService
from app.services.sessions import SessionService
from app.services.stats import get_user_streaks, get_user_summary

PeriodType = Literal["week", "month"]

MAX_SESSIONS_IN_CONTEXT = 20
MAX_NOTE_LENGTH = 160


def _truncate(text: Optional[str], max_len: int = MAX_NOTE_LENGTH) -> Optional[str]:
    if not text:
        return None
    cleaned = text.strip()
    if len(cleaned) <= max_len:
        return cleaned
    return cleaned[: max_len - 3].rstrip() + "..."


def _resolve_period_window(
    period: PeriodType, now: Optional[datetime] = None
) -> tuple[datetime, datetime]:
    end = now or datetime.now(timezone.utc)
    days = 7 if period == "week" else 30
    start = end - timedelta(days=days)
    return start, end


def pack_user_context(
    *,
    period: PeriodType,
    date_from: datetime,
    date_to: datetime,
    sessions: list[Any],
    goals: list[Any],
    stats_summary: dict[str, Any],
    streaks: dict[str, Any],
    activity_map: Optional[dict[str, str]] = None,
    unit_map: Optional[dict[str, str]] = None,
    focus: Optional[str] = None,
) -> dict[str, Any]:
    """Pack pre-loaded user-scoped records into a bounded, JSON-serializable dict.

    Pure transformation function so context packing can be unit-tested with fixtures
    without requiring a live database connection.
    """
    act_lookup = activity_map or {}
    unit_lookup = unit_map or {}

    scheduled_sessions = [
        s for s in sessions if getattr(s, "session_at", None) is not None
    ]
    scheduled_sessions.sort(
        key=lambda s: getattr(s, "session_at"), reverse=True
    )
    bounded_sessions = scheduled_sessions[:MAX_SESSIONS_IN_CONTEXT]

    packed_sessions: list[dict[str, Any]] = []
    for s in bounded_sessions:
        items_summary: list[dict[str, Any]] = []
        for item in getattr(s, "items", []) or []:
            act_id = str(getattr(item, "activity_type_id", "") or "")
            measurements_summary: list[dict[str, Any]] = []
            for m in getattr(item, "measurements", []) or []:
                u_id = str(getattr(m, "unit_type_id", "") or "")
                actual = getattr(m, "actual_value", None)
                planned = getattr(m, "planned_value", None)
                # Prefer actual measurement value; fall back to planned value if unrecorded
                value = actual if actual is not None else planned
                source = "actual" if actual is not None else "planned"
                if value is not None:
                    measurements_summary.append(
                        {
                            "unit_type_id": u_id,
                            "unit": unit_lookup.get(u_id, u_id),
                            "value": float(value),
                            "source": source,
                        }
                    )
            items_summary.append(
                {
                    "activity": act_lookup.get(act_id, act_id),
                    "measurements": measurements_summary,
                }
            )

        session_at = getattr(s, "session_at", None)
        packed_sessions.append(
            {
                "name": getattr(s, "name", ""),
                "session_at": session_at.isoformat() if hasattr(session_at, "isoformat") else str(session_at),
                "status": getattr(s, "status", None),
                "intensity": getattr(s, "intensity", None),
                "notes": _truncate(getattr(s, "notes", None)),
                "items": items_summary,
            }
        )

    packed_goals: list[dict[str, Any]] = []
    for g in goals:
        if not getattr(g, "active", True):
            continue
        u_id = str(getattr(g, "unit_type_id", "") or "")
        act_id = str(getattr(g, "activity_type_id", "") or "") if getattr(g, "activity_type_id", None) else None
        packed_goals.append(
            {
                "unit_type_id": u_id,
                "unit": unit_lookup.get(u_id, u_id),
                "activity": act_lookup.get(act_id, act_id) if act_id else "all",
                "target_value": float(getattr(g, "target_value", 0)),
                "period": getattr(g, "period", ""),
            }
        )

    context: dict[str, Any] = {
        "period": period,
        "window": {
            "from": date_from.isoformat(),
            "to": date_to.isoformat(),
        },
        "measurement_policy": "actual_preferred_planned_fallback",
        "sessions_total_in_period": len(scheduled_sessions),
        "sessions": packed_sessions,
        "goals": packed_goals,
        "stats": {
            "summary": stats_summary,
            "streaks": streaks,
        },
    }
    if focus and focus.strip():
        context["focus"] = _truncate(focus, max_len=100)

    return context


def build_user_context(
    db: Session,
    user_id: uuid.UUID,
    period: PeriodType = "week",
    focus: Optional[str] = None,
) -> dict[str, Any]:
    """Load and pack strictly current-user-scoped sessions, goals, and stats."""
    date_from, date_to = _resolve_period_window(period)

    activity_map = {str(a.id): a.name for a in db.query(ActivityType).all()}
    unit_map = {str(u.id): u.slug for u in db.query(UnitType).all()}

    session_service = SessionService(db)
    sessions = session_service.list_sessions(
        user_id=user_id,
        from_date=date_from,
        to_date=date_to,
        unscheduled=False,
    )

    goal_service = GoalService(db)
    goals = goal_service.list_goals(user_id=user_id)

    stats_summary = get_user_summary(
        db=db,
        user_id=str(user_id),
        date_from=date_from,
        date_to=date_to,
    )
    streaks = get_user_streaks(db=db, user_id=str(user_id))

    return pack_user_context(
        period=period,
        date_from=date_from,
        date_to=date_to,
        sessions=sessions,
        goals=goals,
        stats_summary=stats_summary,
        streaks=streaks,
        activity_map=activity_map,
        unit_map=unit_map,
        focus=focus,
    )
