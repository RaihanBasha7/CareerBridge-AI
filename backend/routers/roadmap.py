import json

from fastapi import APIRouter

from backend.services.ollama_client import evaluate_resume
from backend.services.prompts import ROADMAP_PROMPT

router = APIRouter()


@router.post("/generate")
async def generate_roadmap(
    target_role: str,
    missing_skills: list[str]
):

    prompt = ROADMAP_PROMPT.format(
        target_role=target_role,
        missing_skills=", ".join(missing_skills)
    )

    response = evaluate_resume(prompt)

    try:
        roadmap = json.loads(response)

    except Exception:

        roadmap = {
            "duration": "90 Days",
            "phase_1": [],
            "phase_2": [],
            "phase_3": [],
            "final_project": "",
            "job_readiness_goal": ""
        }

    return roadmap