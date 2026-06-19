from fastapi import FastAPI
from backend.database import init_db
from backend.routers.resume import router as resume_router
from backend.routers.skillgap import router as skillgap_router
from backend.routers.roadmap import router as roadmap_router
from backend.routers.learning import (
    router as learning_router
)
from backend.routers.interview import router as interview_router
from backend.routers.readiness import router as readiness_router

app = FastAPI(
    title="CareerBridge AI"
)

@app.on_event("startup")
def startup():

    init_db()

app.include_router(
    resume_router,
    prefix="/resume",
    tags=["Resume Intelligent Agent"]
)

app.include_router(
    skillgap_router,
    prefix="/skillgap",
    tags=["Skill Gap Radar"]
)

app.include_router(
    roadmap_router,
    prefix="/roadmap",
    tags=["Roadmap Generator"]
)

app.include_router(
    learning_router,
    prefix="/learning",
    tags=["Learning Navigator"]
)

app.include_router(
    interview_router,
    prefix="/interview",
    tags=["Mock Interview Agent"]
)

app.include_router(
    readiness_router,
    prefix="/readiness",
    tags=["Readiness Tracker"]
)

@app.get("/")
def root():

    return {
        "message": "CareerBridge AI Running"
    }