from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.sessions import SessionMiddleware
from app.api.health import router as health_router
from app.api.auth import router as auth_router
from app.api.sessions import router as sessions_router
from app.api.workout_plans import router as plans_router
from app.api.activity_types import router as activity_types_router
from app.api.goals import router as goals_router
from app.api.progress import router as progress_router
from app.api.calendar import router as calendar_router
from app.api.stats import router as stats_router
from app.api.ai import router as ai_router
from app.db.session import engine
from app.admin import setup_admin
from app.core.config import settings

app = FastAPI(title="Exercise Progress Tracker API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(SessionMiddleware, secret_key=settings.sqladmin_secret_key)

app.include_router(health_router)
app.include_router(auth_router)
app.include_router(sessions_router)
app.include_router(plans_router)
app.include_router(activity_types_router)
app.include_router(goals_router)
app.include_router(progress_router)
app.include_router(calendar_router)
app.include_router(stats_router)
app.include_router(ai_router)

setup_admin(app, engine)
