from datetime import datetime, timezone
import json
from types import SimpleNamespace
import uuid

from app.services.ai.context import MAX_NOTE_LENGTH, pack_user_context


def test_pack_user_context_prefers_actual_and_bounds_size():
    u_id = str(uuid.uuid4())
    act_id = str(uuid.uuid4())
    now = datetime(2026, 12, 4, 12, 0, tzinfo=timezone.utc)

    scheduled_session = SimpleNamespace(
        name="Maastopyörälenkki",
        session_at=now,
        status="completed",
        intensity="moderate",
        notes="X" * 300,
        items=[
            SimpleNamespace(
                activity_type_id=act_id,
                measurements=[
                    SimpleNamespace(
                        unit_type_id=u_id,
                        planned_value=60.0,
                        actual_value=75.0,
                    )
                ],
            )
        ],
    )
    unscheduled_session = SimpleNamespace(
        name="Luonnos",
        session_at=None,
        status="planned",
        intensity=None,
        notes=None,
        items=[],
    )
    active_goal = SimpleNamespace(
        unit_type_id=u_id,
        activity_type_id=act_id,
        target_value=180.0,
        period="week",
        active=True,
    )

    ctx = pack_user_context(
        period="week",
        date_from=now,
        date_to=now,
        sessions=[scheduled_session, unscheduled_session],
        goals=[active_goal],
        stats_summary={"total_sessions": 1},
        streaks={"current_streak": 2},
        activity_map={act_id: "Cycling"},
        unit_map={u_id: "duration_min"},
        focus="endurance",
    )

    # Serializable and bounded
    serialized = json.dumps(ctx)
    assert "endurance" in serialized
    assert len(ctx["sessions"]) == 1
    assert len(ctx["sessions"][0]["notes"]) <= MAX_NOTE_LENGTH
    meas = ctx["sessions"][0]["items"][0]["measurements"][0]
    assert meas["value"] == 75.0
    assert meas["source"] == "actual"
    assert ctx["goals"][0]["unit_type_id"] == u_id
    assert "stats" in ctx
