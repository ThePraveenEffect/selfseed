from fastapi import APIRouter

from app.api.v1.endpoints import session
from app.api.v1.endpoints import db
from app.api.v1.endpoints import habits
from app.api.v1.endpoints import goals
from app.api.v1.endpoints import ai
from app.api.v1.endpoints import roadmap
from app.api.v1.endpoints import dashboard
from app.api.v1.endpoints import pose
from app.api.v1.endpoints import users
from app.api.v1.endpoints import profile
from app.api.v1.endpoints import workouts
from app.api.v1.endpoints import journal
from app.api.v1.endpoints import notifications
from app.api.v1.endpoints import home
from app.api.v1.endpoints import auth
from app.api.v1.endpoints import analytics
from app.api.v1.endpoints import body_scan

api_router = APIRouter()

api_router.include_router(session.router, prefix="/session", tags=["Session"])
api_router.include_router(db.router, prefix="/health", tags=["Health"])
api_router.include_router(habits.router, prefix="/habits", tags=["Habits"])
api_router.include_router(goals.router, prefix="/goals", tags=["Goals"])
api_router.include_router(ai.router, prefix="/ai", tags=["AI"])
api_router.include_router(roadmap.router, prefix="/roadmaps", tags=["Roadmaps"])
api_router.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])
api_router.include_router(pose.router, prefix="/pose", tags=["Pose"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(profile.router, prefix="/profile", tags=["Profile"])
api_router.include_router(workouts.router, prefix="/workouts", tags=["Workouts"])
api_router.include_router(journal.router, prefix="/journal", tags=["Journal"])
api_router.include_router(
    notifications.router, prefix="/notifications", tags=["Notifications"]
)
api_router.include_router(home.router, prefix="/home", tags=["Home"])
api_router.include_router(auth.router, prefix="/auth", tags=["Auth"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["Analytics"])
api_router.include_router(body_scan.router, prefix="/body-scan", tags=["BodyScan"])
