from pydantic import BaseModel

class ResumeResponse(BaseModel):
    ats_score: int
    role_match: int
    extracted_skills: list
    missing_skills: list

class SkillGapRequest(BaseModel):
    target_role: str
    skills: list[str]