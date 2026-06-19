import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SKILL_FILE = BASE_DIR / "data" / "skills_taxonomy.json"

with open(SKILL_FILE, "r", encoding="utf-8") as f:
    ROLE_SKILLS = json.load(f)

def extract_skills(text):
    text = text.lower()
    all_skills = set()
    for role in ROLE_SKILLS:
        for skill in ROLE_SKILLS[role]:
            if skill.lower() in text:
                all_skills.add(skill)
    return list(all_skills)

def calculate_role_match(extracted_skills, target_role):
    required = ROLE_SKILLS.get(target_role, [])
    matched = []
    missing = []
    for skill in required:
        if skill in extracted_skills:
            matched.append(skill)
        else:
            missing.append(skill)

    if len(required) == 0:
        return 0, missing
    score = int((len(matched) / len(required)) * 100)
    return score, missing