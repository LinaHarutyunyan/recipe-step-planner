import math


class CookingStep:
    def __init__(self,
                 step_id: int,
                 name: str,
                 duration: float,
                 dependencies: list[int] | None = None
    ):
        # bool is a subclass of int in Python, so True/False must be rejected separately
        if isinstance(step_id, bool) or not isinstance(step_id, int) or step_id <= 0:
            raise ValueError("Step ID must be a positive whole number")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Step name cannot be empty")

        if isinstance(duration, bool) or not isinstance(duration, (int, float)):
            raise ValueError("Duration must be a number")

        if not math.isfinite(duration) or duration <= 0:
            raise ValueError("Duration must be a positive number")

        self.step_id = step_id
        self.name = name.strip()
        self.duration = duration
        # list(...) makes a copy, so we don't share the list with other code
        self.dependencies = list(dependencies) if dependencies is not None else []