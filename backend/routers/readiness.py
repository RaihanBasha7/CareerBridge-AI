from fastapi import APIRouter

router = APIRouter()


@router.post("/calculate")
async def calculate_readiness(
    placement_score: int,
    skill_gap_score: int,
    roadmap_completion: int
):

    readiness_score = int(
        (
            placement_score * 0.4
        )
        +
        (
            skill_gap_score * 0.4
        )
        +
        (
            roadmap_completion * 0.2
        )
    )

    if readiness_score >= 80:
        status = "Interview Ready"

    elif readiness_score >= 60:
        status = "Almost Ready"

    elif readiness_score >= 40:
        status = "In Progress"

    else:
        status = "Needs Work"

    return {
        "readiness_score": readiness_score,
        "status": status
    }