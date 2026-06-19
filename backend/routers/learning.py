from fastapi import APIRouter

from backend.services.learning_engine import (
    get_learning_resources
)

router = APIRouter()


@router.post("/resources")
async def learning_resources(
    missing_skills: list[str]
):

    resources = (
        get_learning_resources(
            missing_skills
        )
    )

    return {
        "resources": resources
    }