from planner import would_create_cycle


def next_id(steps):
    # first step gets 1, every next one gets (biggest existing ID) + 1
    if not steps:
        return 1
    return max(step.step_id for step in steps) + 1


def find_step(steps, step_id):
    for step in steps:
        if step.step_id == step_id:
            return step

    return None


def add_step(steps, step):
    # Check if ID already exists
    if find_step(steps, step.step_id) is not None:
        raise ValueError(f"Step ID {step.step_id} already exists")

    # Check if name already exists
    for existing_step in steps:
        if existing_step.name.casefold() == step.name.casefold():
            raise ValueError(f"Step name '{step.name}' already exists")

    steps.append(step)


def remove_step(steps, step_id):
    step = find_step(steps, step_id)

    if step is None:
        return False

    # Check if another step depends on this step
    for other in steps:
        if step_id in other.dependencies:
            raise ValueError(
                f"Cannot remove {step_id}: "
                f"{other.step_id} depends on it"
            )

    steps.remove(step)
    return True


def list_steps(steps):
    if not steps:
        print("No cooking steps added yet")
        return

    for step in steps:
        line = (
            f"{step.step_id}: {step.name} "
            f"({step.duration:g} minutes)"
        )

        if step.dependencies:
            line += " - needs: " + ", ".join(str(dep) for dep in step.dependencies)

        print(line)


def add_dependency(steps, step_id, dependency_id):
    step = find_step(steps, step_id)

    if step is None:
        raise ValueError(f"Step {step_id} does not exist")

    if find_step(steps, dependency_id) is None:
        raise ValueError(f"Step {dependency_id} does not exist")

    if step_id == dependency_id:
        raise ValueError("A step cannot depend on itself")

    if dependency_id in step.dependencies:
        return False

    if would_create_cycle(steps, step_id, dependency_id):
        raise ValueError(
            f"Cannot add: {step_id} needs {dependency_id}, "
            f"but {dependency_id} already depends on {step_id} "
            f"(circular dependency)"
        )

    step.dependencies.append(dependency_id)
    return True