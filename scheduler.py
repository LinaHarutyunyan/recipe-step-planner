def _by_id(nodes):
    return {node.node_id: node for node in nodes}


def creates_loop(nodes, node_id, parent_id):
    """Would 'node_id needs parent_id' create a loop?

    It does if parent_id already (directly or through other nodes)
    depends on node_id.
    """
    by_id = _by_id(nodes)
    stack = [parent_id]
    seen = set()

    while stack:
        current = stack.pop()
        if current == node_id:
            return True
        if current in seen:
            continue
        seen.add(current)

        node = by_id.get(current)
        if node is not None:
            stack.extend(node.parents)

    return False


def build_layers(nodes):
    """Split nodes into layers. Nodes in one layer are independent of each other."""
    by_id = _by_id(nodes)
    remaining = {node.node_id: set(node.parents) for node in nodes}
    done = set()
    layers = []

    while remaining:
        # nodes whose parents are all finished
        ready = sorted(nid for nid, deps in remaining.items() if deps <= done)

        if not ready:
            raise ValueError(
                "Impossible schedule: there is a circular dependency between nodes"
            )

        layers.append([by_id[nid] for nid in ready])
        for nid in ready:
            del remaining[nid]
        done.update(ready)

    return layers


def make_schedule(nodes):
    """Return (schedule, total, sequential).

    schedule is a list of layers; each layers is a list of (node, start, finish).
    """
    layers = build_layers(nodes)
    finish = {}
    schedule = []

    for layer in layers:
        row = []
        for node in layer:
            # a node can start when all its parents are finished
            start = max((finish[p] for p in node.parents), default=0)
            finish[node.node_id] = start + node.weight
            row.append((node, start, finish[node.node_id]))
        schedule.append(row)

    total = max(finish.values(), default=0)
    sequential = sum(node.weight for node in nodes)
    return schedule, total, sequential


def print_schedule(nodes):
    if not nodes:
        print("Nothing added yet")
        return

    schedule, total, sequential = make_schedule(nodes)

    print("\nSchedule:")
    for number, row in enumerate(schedule, start=1):
        note = " (can run together)" if len(row) > 1 else ""
        print(f"  Layer {number}{note}:")
        for node, start, end in row:
            print(f"    [{node.node_id}] {node.label}: {start:g} -> {end:g} min")

    print(f"\nTotal: {total:g} units")
    print(f"(one by one it would be {sequential:g} units)")