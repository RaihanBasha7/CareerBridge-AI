import os
import json
import tempfile

from fastapi import APIRouter, UploadFile, File
from backend.services.recommendation_engine import (
    generate_recommendations
)
from backend.services.pdf_parser import extract_resume_text
from backend.services.skill_matcher import (
    extract_skills,
    calculate_role_match
)
from backend.services.scoring_engine import calculate_scores
from backend.services.ollama_client import evaluate_resume
from backend.services.prompts import RESUME_PROMPT, PROFILE_INSIGHTS_PROMPT

router = APIRouter()


@router.post("/analyze")
async def analyze_resume(
    file: UploadFile = File(...),
    target_role: str = "AI Engineer"
):

    # Save uploaded PDF temporarily
    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as temp:

        content = await file.read()
        temp.write(content)
        temp_path = temp.name

    try:

        # Extract text from resume
        text = extract_resume_text(temp_path)

        # Extract skills
        skills = extract_skills(text)

        # Calculate role match
        role_match, missing = calculate_role_match(
            skills,
            target_role
        )

        # Calculate scores using Python
        scores = calculate_scores(
            text,
            skills,
            role_match
        )

        insights_prompt = PROFILE_INSIGHTS_PROMPT.format(
        resume_text=text[:8000]
        )

        insights_response = evaluate_resume(
            insights_prompt
        )

        try:
            insights = json.loads(
                insights_response
            )
        except:
            insights = {
                "strengths": [],
                "career_summary": ""
            }

        # Generate AI insights
        prompt = RESUME_PROMPT.format(
            target_role=target_role,
            resume_text=text[:12000]
        )

        llm_response = evaluate_resume(prompt)

        try:
            evaluation = json.loads(llm_response)

        except Exception:
            evaluation = {}
        # Safe defaults
        evaluation.setdefault("strengths", [])
        evaluation.setdefault("missing_skills", [])
        evaluation.setdefault("recommendations", [])
        evaluation.setdefault("career_summary", "")
        # Placement readiness score
        placement_score = int(
            (
                scores["overall_score"] * 0.6
            )
            +
            (
                role_match * 0.4
            )
        )

        # Readiness level
        if placement_score >= 85:
            readiness_level = "Job Ready"

        elif placement_score >= 70:
            readiness_level = "Advanced"

        elif placement_score >= 50:
            readiness_level = "Intermediate"

        else:
            readiness_level = "Beginner"

        # Merge missing skills
        all_missing = list(
            dict.fromkeys(
                missing +
                evaluation.get(
                    "missing_skills",
                    []
                )
            )
        )

        recommendations = generate_recommendations(
    all_missing
)

        return {
            "target_role": target_role,

            "placement_readiness_score": placement_score,
            "placement_readiness_level": readiness_level,

            "ats_score": scores["ats_score"],
            "technical_score": scores["technical_score"],
            "project_score": scores["project_score"],
            "experience_score": scores["experience_score"],
            "overall_score": scores["overall_score"],

            "role_match": role_match,

            "strengths": insights.get(
    "strengths",
    []
),

"career_summary": insights.get(
    "career_summary",
    ""
),

            "recommendations": recommendations,
            "extracted_skills": skills,
            "missing_skills": all_missing,
        }

    finally:

        if os.path.exists(temp_path):
            os.remove(temp_path)