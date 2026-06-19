RESUME_PROMPT = """
You are CareerBridge AI.

CRITICAL INSTRUCTIONS:

Return ONLY valid JSON.

You MUST include ALL fields below.

Do NOT omit any field.

Do NOT add extra fields.

{{
    "ats_score": 0,
    "technical_score": 0,
    "project_score": 0,
    "experience_score": 0,
    "overall_score": 0,
    "placement_readiness": "",
    "strengths": [],
    "missing_skills": [],
    "recommendations": [],
    "career_summary": ""
}}

Target Role:
{target_role}

Resume:
{resume_text}
"""

PROFILE_INSIGHTS_PROMPT = """
You are a career mentor.

Analyze the resume.

Return ONLY valid JSON.

{{
    "strengths": [],
    "career_summary": ""
}}

Resume:

{resume_text}
"""

SKILL_GAP_PROMPT = """
You are an expert AI career coach.

Target Role:
{target_role}

Current Skills:
{skills}

Analyze the skill gaps.

Return ONLY valid JSON.

{{
    "role": "",
    "readiness_level": "",
    "critical_gaps": [],
    "important_gaps": [],
    "recommended_next_skills": [],
    "industry_expectation": "",
    "gap_summary": ""
}}
"""

ROADMAP_PROMPT = """
You are an expert AI career mentor.

CRITICAL:
Return ONLY valid JSON.
Do not use markdown.
Do not write explanations.

Target Role:
{target_role}

Missing Skills:
{missing_skills}

Generate a structured 90-day roadmap.

{{
    "duration": "90 Days",
    "phase_1": [],
    "phase_2": [],
    "phase_3": [],
    "final_project": "",
    "job_readiness_goal": ""
}}
"""

INTERVIEW_PROMPT = """
You are a professional technical interviewer.

Role:
{target_role}

Difficulty:
{difficulty}

Generate {question_count} interview questions.

Return ONLY valid JSON.

{{
    "role": "",
    "difficulty": "",
    "questions": [
        {{
            "question": "",
            "expected_topics": []
        }}
    ]
}}
"""