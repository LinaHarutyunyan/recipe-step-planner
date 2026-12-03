import json
import os

from cooking_step import CookingStep
from step_manager import add_step
from planner import build_stages

DATA_FILE = "recipe.json"


def save_steps(steps, filename=DATA_FILE):
    data = {
        "steps": [
            {
                "id": step.step_id,
                "name": step.name,
                "duration": step.duration,
                "depends_on": step.dependencies,
            }
            for step in steps
        ]
    }

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


def load_steps(filename=DATA_FILE):
    # first run: no file yet, start with an empty recipe
    if not os.path.exists(filename):
        return []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        steps = []
        for item in data["steps"]:
            step = CookingStep(
                item["id"],
                item["name"],
                item["duration"],
                item["depends_on"],
            )
            add_step(steps, step)

    except (json.JSONDecodeError, KeyError, TypeError):
        raise ValueError(f"File {filename} is corrupted or has a wrong format")

    # every dependency must point to an existing step
    ids = {step.step_id for step in steps}
    for step in steps:
        for dep in step.dependencies:
            if dep not in ids:
                raise ValueError(
                    f"{step.step_id} depends on unknown step {dep}"
                )

    # a hand-edited file could contain a cycle
    build_stages(steps)

    return steps