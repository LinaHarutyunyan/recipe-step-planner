from scheduler import creates_loop


def next_id(nodes):
    # first step gets 1, every next one gets (biggest existing ID) + 1
    if not nodes:
        return 1
    return max(node.node_id for node in nodes) + 1


def find_node(nodes, node_id):
    for node in nodes:
        if node.node_id == node_id:
            return node

    return None


def add_node(nodes, node):
    # Check if ID already exists
    if find_node(nodes, node.node_id) is not None:
        raise ValueError(f"ID {node.node_id} already exists")

    # Check if label already exists
    for existing_step in nodes:
        if existing_step.label.casefold() == node.label.casefold():
            raise ValueError(f"Step label '{node.label}' already exists")

    nodes.append(node)


def remove_node(nodes, node_id):
    node = find_node(nodes, node_id)

    if node is None:
        return False

    # Check if another node depends on this node
    for other in nodes:
        if node_id in other.parents:
            raise ValueError(
                f"Cannot remove {node_id}: "
                f"{other.node_id} depends on it"
            )

    nodes.remove(node)
    return True


def show_nodes(nodes):
    if not nodes:
        print("Nothing added yet")
        return

    for node in nodes:
        line = (
            f"{node.node_id}: {node.label} "
            f"({node.weight:g} units)"
        )

        if node.parents:
            line += " - needs: " + ", ".join(str(p) for p in node.parents)

        print(line)


def add_edge(nodes, node_id, parent_id):
    node = find_node(nodes, node_id)

    if node is None:
        raise ValueError(f"ID {node_id} does not exist")

    if find_node(nodes, parent_id) is None:
        raise ValueError(f"ID {parent_id} does not exist")

    if node_id == parent_id:
        raise ValueError("A node cannot depend on itself")

    if parent_id in node.parents:
        return False

    if creates_loop(nodes, node_id, parent_id):
        raise ValueError(
            f"Cannot add: {node_id} needs {parent_id}, "
            f"but {parent_id} already depends on {node_id} "
            f"(circular dependency)"
        )

    node.parents.append(parent_id)
    return True