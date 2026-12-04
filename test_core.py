import pytest

from node import Node
from registry import add_node, add_edge
from scheduler import build_layers, make_schedule
from storage import save_nodes, load_nodes


def make_data():
    nodes = []
    add_node(nodes, Node(1, "alpha", 10))
    add_node(nodes, Node(2, "beta", 5))
    add_node(nodes, Node(3, "gamma", 8))
    add_node(nodes, Node(4, "delta", 7))
    add_node(nodes, Node(5, "omega", 2))
    add_edge(nodes, 3, 1)
    add_edge(nodes, 4, 2)
    add_edge(nodes, 5, 3)
    add_edge(nodes, 5, 4)
    return nodes


def test_weight_must_be_positive():
    with pytest.raises(ValueError):
        Node(1, "bad", 0)
    with pytest.raises(ValueError):
        Node(1, "bad", -5)


def test_duplicate_label_rejected():
    nodes = []
    add_node(nodes, Node(1, "Alpha", 10))
    with pytest.raises(ValueError):
        add_node(nodes, Node(2, "alpha", 5))


def test_linkency_on_missing_node_rejected():
    nodes = []
    add_node(nodes, Node(1, "alpha", 10))
    with pytest.raises(ValueError):
        add_edge(nodes, 1, 99)


def test_loop_is_rejected():
    nodes = make_data()
    with pytest.raises(ValueError):
        add_edge(nodes, 1, 3)  # 3 already needs 1


def test_layers_are_independent_groups():
    layers = build_layers(make_data())
    ids = [[node.node_id for node in layer] for layer in layers]
    assert ids == [[1, 2], [3, 4], [5]]


def test_total_uses_parallel_work():
    schedule, total, sequential = make_schedule(make_data())
    assert total == 20
    assert sequential == 32


def test_impossible_schedule_reports_error():
    nodes = make_data()
    nodes[0].parents.append(5)  # force a loop by hand
    with pytest.raises(ValueError, match="Impossible"):
        build_layers(nodes)


def test_json_roundtrip(tmp_path):
    file = tmp_path / "data.json"
    nodes = make_data()
    save_nodes(nodes, str(file))
    loaded = load_nodes(str(file))
    assert [n.node_id for n in loaded] == [1, 2, 3, 4, 5]
    assert loaded[4].parents == [3, 4]