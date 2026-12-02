def find_step(steps, step_id):
    for step in steps:
        if step.step_id == step_id:
            return step
        
    return None


def add_step(steps, step):
    if find_step(steps, step.step_id) is not None:
        raise ValueError(f"A step with ID {step.step_id} already exists")
    steps.append(step)


def remove_step(steps, step_id):
    step = find_step(steps, step_id)
    if step is None:
        return False

    steps.remove(step)

    # other steps must not keep waiting for a step that is gone
    for other in steps:
        if step_id in other.dependenccies:
            other.dependencies.remove(step_id)

    return True

def list_steps(steps):
    if not steps:
        print("No cooking steps added yet")
        return


    for step in steps:
        line = f"{step.step_id}: {step.name} ({step.duration:g} minutes)"
        if step.dependencies:
            list += " - needs: " + ", ".join(step.dependencies)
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

    step.dependencies.append(dependency_id)
    return True