def calculate_scores(text, extracted_skills, role_match):

    text_lower = text.lower()

    # ATS Score
    ats_score = 40

    if "education" in text_lower:
        ats_score += 5

    if "skills" in text_lower:
        ats_score += 8

    if "project" in text_lower:
        ats_score += 6

    if "experience" in text_lower:
        ats_score += 15

    if "github" in text_lower:
        ats_score += 7

    if "linkedin" in text_lower:
        ats_score += 5

    ats_score = min(100, ats_score)

    # Technical Score
    technical_score = min(
        len(extracted_skills) * 15,
        100
    )

    # Project Score
    project_score = 60 if "project" in text_lower else 20

    # Experience Score
    experience_score = 60 if "experience" in text_lower else 30

    # Overall Score
    overall_score = int(
        (
            ats_score +
            technical_score +
            project_score +
            experience_score
        ) / 4
    )

    return {
        "ats_score": ats_score,
        "technical_score": technical_score,
        "project_score": project_score,
        "experience_score": experience_score,
        "overall_score": overall_score
    }