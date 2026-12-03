def _by_id(steps):
    return {step.step_id: step for step in steps}


def would_create_cycle(steps, step_id, dependency_id):
    """Would 'step_id needs dependency_id' create a cycle?

    It does if dependency_id already (directly or through other steps)
    depends on step_id.
    """
    by_id = _by_id(steps)
    stack = [dependency_id]
    seen = set()

    while stack:
        current = stack.pop()
        if current == step_id:
            return True
        if current in seen:
            continue
        seen.add(current)

        step = by_id.get(current)
        if step is not None:
            stack.extend(step.dependencies)

    return False


def build_stages(steps):
    """Split steps into stages. Steps in one stage can be done in parallel."""
    by_id = _by_id(steps)
    remaining = {step.step_id: set(step.dependencies) for step in steps}
    done = set()
    stages = []

    while remaining:
        # steps whose dependencies are all finished
        ready = sorted(sid for sid, deps in remaining.items() if deps <= done)

        if not ready:
            raise ValueError(
                "Impossible plan: there is a circular dependency between steps"
            )

        stages.append([by_id[sid] for sid in ready])
        for sid in ready:
            del remaining[sid]
        done.update(ready)

    return stages


def make_plan(steps):
    """Return (schedule, total_time, sequential_time).

    schedule is a list of stages; each stage is a list of (step, start, finish).
    """
    stages = build_stages(steps)
    finish = {}
    schedule = []

    for stage in stages:
        row = []
        for step in stage:
            # a step can start when all its dependencies are finished
            start = max((finish[dep] for dep in step.dependencies), default=0)
            finish[step.step_id] = start + step.duration
            row.append((step, start, finish[step.step_id]))
        schedule.append(row)

    total_time = max(finish.values(), default=0)
    sequential_time = sum(step.duration for step in steps)
    return schedule, total_time, sequential_time


def print_plan(steps):
    if not steps:
        print("No cooking steps added yet")
        return

    schedule, total_time, sequential_time = make_plan(steps)

    print("\nCooking plan:")
    for number, row in enumerate(schedule, start=1):
        note = " (can be done in parallel)" if len(row) > 1 else ""
        print(f"  Stage {number}{note}:")
        for step, start, end in row:
            print(f"    [{step.step_id}] {step.name}: {start:g} -> {end:g} min")

    print(f"\nTotal time: {total_time:g} minutes")
    print(f"(without parallel work it would be {sequential_time:g} minutes)")