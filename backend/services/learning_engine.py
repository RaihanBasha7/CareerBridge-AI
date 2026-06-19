import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

RESOURCE_FILE = (
    BASE_DIR /
    "data" /
    "resources.json"
)

with open(
    RESOURCE_FILE,
    "r",
    encoding="utf-8"
) as f:
    RESOURCES = json.load(f)


def get_learning_resources(
    skills
):

    result = {}

    for skill in skills:

        if skill in RESOURCES:

            result[skill] = (
                RESOURCES[skill]
            )

    return result