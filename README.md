# Cooking Recipe Step Planner

A terminal program that organizes cooking steps for a recipe. You enter steps
with a duration in minutes and say which steps must be done before others.
The program prints a valid cooking order, shows which steps can be done in
parallel, and estimates the total time. If the dependencies contain a circular
dependency, the recipe plan is reported as impossible.

**Keywords:** python, cli, topological-sort

## Requirements

- Python 3.10 or newer
- pytest (only for running the tests)

## How to run

Add steps (the ID is assigned automatically: 1, 2, 3, ...):

```
python main.py add "boil water" 10
python main.py add "chop vegetables" 5
python main.py add "cook pasta" 8
python main.py add "fry vegetables" 7
python main.py add "mix everything" 2
```

Define dependencies (`depend X Y` means step X needs step Y to be done first):

```
python main.py depend 3 1
python main.py depend 4 2
python main.py depend 5 3
python main.py depend 5 4
```

Show the steps and the cooking plan:

```
python main.py list
python main.py plan
```

Remove a step:

```
python main.py remove 2
```

A step cannot be removed while another step still depends on it.

Run `python main.py --help` to see all commands.

Running `python main.py` without a command opens an interactive menu with the
same features.

Use `--file` to work with a different JSON file:

```
python main.py --file my_recipe.json list
```

## Example output

```
Cooking plan:
  Stage 1 (can be done in parallel):
    [1] boil water: 0 -> 10 min
    [2] chop vegetables: 0 -> 5 min
  Stage 2 (can be done in parallel):
    [3] cook pasta: 10 -> 18 min
    [4] fry vegetables: 5 -> 12 min
  Stage 3:
    [5] mix everything: 18 -> 20 min

Total time: 20 minutes
(without parallel work it would be 32 minutes)
```

## Validation rules

- Step names must be unique (case-insensitive).
- Duration must be a positive number.
- Dependencies must point to existing steps, and a step cannot depend on itself.
- A dependency that would create a circular dependency is rejected.
- If a hand-edited `recipe.json` contains a cycle, the program reports an
  impossible plan and does not start.

## Data storage

All steps and dependencies are stored in `recipe.json`, so the data stays
between runs. Example:

```json
{
  "steps": [
    {"id": 1, "name": "boil water", "duration": 10, "depends_on": []},
    {"id": 2, "name": "cook pasta", "duration": 8, "depends_on": [1]}
  ]
}
```

## Project structure

| File | Purpose |
|---|---|
| `main.py` | Command line (argparse) and interactive menu |
| `cooking_step.py` | `CookingStep` data structure with validation |
| `step_manager.py` | Add, remove, list steps and add dependencies |
| `storage.py` | Saving and loading the JSON file |
| `planner.py` | Cycle detection, ordering, parallel stages, total time |
| `test_planner.py` | pytest tests |

## Run the tests

```
pip install pytest
python -m pytest
```
