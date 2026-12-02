import math


class CookingStep:
    def __init__(self,
                 step_id: str,
                 name: str,
                 duration: float, 
                 dependencies: list[str] | None = None
    ):
        if not isinstance(step_id, str) or not step_id.strip():
            raise ValueError("Step ID cannot be empty")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Step name cannot be empty")

        if not isinstance(duration, (int, float)):
            raise ValueError("Duration must be number")

        if not math.isfinite(duration) or duration <= 0:
            raise ValueError("Duration must be a positive number")
        
        self.step_id = step_id.strip()
        self.name = name.strip()
        self.duration = duration
        # list(...) makes a copy, so we don't share the list with other code
        self.dependencies = list(dependencies) if dependencies is not None else []

# if __name__ == "__main__":
#     step1 = CookingStep("S1", "Wash vegetables", 5)
#     step2 = CookingStep("S2", "Chop vegetables", 10, ["S1"])
#     step3 = CookingStep("S3", "Boil water", 8)

#     print(step1.name, step1.duration, step1.dependencies)
#     print(step2.name, step2.duration, step2.dependencies)
#     print(step3.name, step3.duration, step3.dependencies)