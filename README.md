# Project

## Requirements

- Python 3.10 or newer
- Standard library only: `argparse`, `json`, `math`, `os`, `sys`
- `pytest` (only needed to run the tests)

```
pip install pytest
```

## Run

Interactive menu:

```
python main.py
```

Commands:

```
python main.py add "label" 5
python main.py remove 2
python main.py list
python main.py link 3 1
python main.py schedule
```

Use different data file (place this option before the command):

```
python main.py --file other.json list
```

## Tests

```
python -m pytest
```

Keywords: scheduling, graph, CLI
