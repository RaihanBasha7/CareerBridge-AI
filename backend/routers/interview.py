import json

from fastapi import APIRouter

from backend.services.ollama_client import evaluate_resume
from backend.services.prompts import INTERVIEW_PROMPT

router = APIRouter()


@router.post("/generate")
async def generate_interview(
    target_role: str,
    difficulty: str = "Beginner",
    question_count: int = 5
):

    prompt = INTERVIEW_PROMPT.format(
        target_role=target_role,
        difficulty=difficulty,
        question_count=question_count
    )

    response = evaluate_resume(prompt)

    try:
        result = json.loads(response)

    except Exception:

        result = {
            "role": target_role,
            "difficulty": difficulty,
            "questions": []
        }

    return result