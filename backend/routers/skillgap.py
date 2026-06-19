import json
from fastapi import APIRouter
from backend.services.ollama_client import evaluate_resume
from backend.services.prompts import SKILL_GAP_PROMPT
from backend.models.schemas import SkillGapRequest

router = APIRouter()

@router.post("/analyze")
async def analyze_skill_gap(
    request: SkillGapRequest
):
    target_role = request.target_role
    skills = request.skills
    prompt = SKILL_GAP_PROMPT.format(
        target_role=target_role,
        skills=", ".join(skills)
    )
    response = evaluate_resume(prompt)
    try:
        result = json.loads(response)
    except Exception:
        result = {
            "role": target_role,
            "readiness_level": "Unknown",
            "critical_gaps": [],
            "important_gaps": [],
            "recommended_next_skills": [],
            "industry_expectation": "",
            "gap_summary": ""
        }

        # Calculate Skill Gap Score
        critical_count = len(
            result.get("critical_gaps", [])
        )
        important_count = len(
            result.get("important_gaps", [])
        )
        gap_score = 100 - (
            critical_count * 10 +
            important_count * 5
        )
        gap_score = max(gap_score, 0)
        result["skill_gap_score"] = gap_score
        if gap_score >= 80:
            radar_level = "Excellent"
        elif gap_score >= 60:
            radar_level = "Good"
        elif gap_score >= 40:
            radar_level = "Needs Improvement"
        else:
            radar_level = "High Risk"
        result["radar_level"] = radar_level

    return result