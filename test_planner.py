import pytest

from cooking_step import CookingStep
from step_manager import add_step, add_dependency
from planner import build_stages, make_plan
from storage import save_steps, load_steps


def make_recipe():
    steps = []
    add_step(steps, CookingStep(1, "boil water", 10))
    add_step(steps, CookingStep(2, "chop vegetables", 5))
    add_step(steps, CookingStep(3, "cook pasta", 8))
    add_step(steps, CookingStep(4, "fry vegetables", 7))
    add_step(steps, CookingStep(5, "mix everything", 2))
    add_dependency(steps, 3, 1)
    add_dependency(steps, 4, 2)
    add_dependency(steps, 5, 3)
    add_dependency(steps, 5, 4)
    return steps


def test_duration_must_be_positive():
    with pytest.raises(ValueError):
        CookingStep(1, "bad", 0)
    with pytest.raises(ValueError):
        CookingStep(1, "bad", -5)


def test_duplicate_name_rejected():
    steps = []
    add_step(steps, CookingStep(1, "Boil water", 10))
    with pytest.raises(ValueError):
        add_step(steps, CookingStep(2, "boil water", 5))


def test_dependency_on_missing_step_rejected():
    steps = []
    add_step(steps, CookingStep(1, "boil water", 10))
    with pytest.raises(ValueError):
        add_dependency(steps, 1, 99)


def test_cycle_is_rejected():
    steps = make_recipe()
    with pytest.raises(ValueError):
        add_dependency(steps, 1, 3)  # 3 already needs 1


def test_stages_are_parallel_groups():
    stages = build_stages(make_recipe())
    ids = [[step.step_id for step in stage] for stage in stages]
    assert ids == [[1, 2], [3, 4], [5]]


def test_total_time_uses_parallel_work():
    schedule, total, sequential = make_plan(make_recipe())
    assert total == 20
    assert sequential == 32


def test_impossible_plan_reports_error():
    steps = make_recipe()
    steps[0].dependencies.append(5)  # force a cycle by hand
    with pytest.raises(ValueError, match="Impossible plan"):
        build_stages(steps)


def test_json_roundtrip(tmp_path):
    file = tmp_path / "recipe.json"
    steps = make_recipe()
    save_steps(steps, str(file))
    loaded = load_steps(str(file))
    assert [s.step_id for s in loaded] == [1, 2, 3, 4, 5]
    assert loaded[4].dependencies == [3, 4]