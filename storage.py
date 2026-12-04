import json
import os

from node import Node
from registry import add_node
from scheduler import build_layers

DATA_FILE = "data.json"


def save_nodes(nodes, filename=DATA_FILE):
    data = {
        "nodes": [
            {
                "id": node.node_id,
                "label": node.label,
                "weight": node.weight,
                "links_on": node.parents,
            }
            for node in nodes
        ]
    }

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


def load_nodes(filename=DATA_FILE):
    # first run: no file yet, start empty
    if not os.path.exists(filename):
        return []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        nodes = []
        for item in data["nodes"]:
            node = Node(
                item["id"],
                item["label"],
                item["weight"],
                item["parents"],
            )
            add_node(nodes, node)

    except (json.JSONDecodeError, KeyError, TypeError):
        raise ValueError(f"File {filename} is corrupted or has a wrong format")

    # every parent must point to an existing node
    ids = {node.node_id for node in nodes}
    for node in nodes:
        for parent in node.parents:
            if parent not in ids:
                raise ValueError(
                    f"{node.node_id} depends on unknown ID {parent}"
                )

    # a hand-edited file could contain a loop
    build_layers(nodes)

    return nodes