import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

with open(
    BASE_DIR / "data" / "recommendations.json",
    "r",
    encoding="utf-8"
) as f:
    RECOMMENDATIONS = json.load(f)


def generate_recommendations(missing_skills):

    recommendations = []

    for skill in missing_skills:

        if skill in RECOMMENDATIONS:

            recommendations.extend(
                RECOMMENDATIONS[skill]
            )

    return list(dict.fromkeys(recommendations))[:5]