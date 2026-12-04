import argparse
import sys

from node import Node
from registry import (
    add_node,
    remove_node,
    show_nodes,
    add_edge,
    next_id,
)
from storage import load_nodes, save_nodes
from scheduler import print_schedule


def ask_weight():
    text = input("Enter weight: ")
    try:
        return float(text)
    except ValueError:
        raise ValueError("Weight must be a number")


def ask_id(prompt):
    text = input(prompt).strip()
    try:
        return int(text)
    except ValueError:
        raise ValueError("ID must be a whole number")


# ---- actions (used by both the commands and the menu) ----

def do_add(nodes, label, weight, filename):
    node_id = next_id(nodes)
    add_node(nodes, Node(node_id, label, weight))
    save_nodes(nodes, filename)
    print(f"Added with ID {node_id}.")


def do_remove(nodes, node_id, filename):
    if remove_node(nodes, node_id):
        save_nodes(nodes, filename)
        print("Removed successfully.")
    else:
        print("Not found.")


def do_link(nodes, node_id, parent_id, filename):
    if add_edge(nodes, node_id, parent_id):
        save_nodes(nodes, filename)
        print("Link added successfully.")
    else:
        print("That link already exists.")


# ---- interactive menu (no arguments) ----

def run_menu(nodes, filename):
    while True:
        print("\n--- Menu ---")
        print("1. Add node")
        print("2. Remove node")
        print("3. List nodes")
        print("4. Add link")
        print("5. Show schedule")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                label = input("Enter label: ")
                weight = ask_weight()
                do_add(nodes, label, weight, filename)

            elif choice == "2":
                node_id = ask_id("Enter ID to remove: ")
                do_remove(nodes, node_id, filename)

            elif choice == "3":
                show_nodes(nodes)

            elif choice == "4":
                node_id = ask_id("Enter the ID that needs another: ")
                parent_id = ask_id("Enter the required ID: ")
                do_link(nodes, node_id, parent_id, filename)

            elif choice == "5":
                print_schedule(nodes)

            elif choice == "6":
                print("Goodbye!")
                break

            else:
                print("Invalid option.")

        except ValueError as error:
            print("Error:", error)


# ---- argparse ----

def build_parser():
    parser = argparse.ArgumentParser(
        description="Run without a command to open the interactive menu."
    )
    parser.add_argument(
        "--file", default="data.json",
        help="JSON data file (default: data.json)",
    )

    sub = parser.add_subparsers(dest="command")

    p_add = sub.add_parser("add", help="add a node")
    p_add.add_argument("label", help='label, in quotes if it has spaces')
    p_add.add_argument("weight", type=float, help="positive number")

    p_remove = sub.add_parser("remove", help="remove a node")
    p_remove.add_argument("node_id", type=int, help="ID of the node")

    sub.add_parser("list", help="list all nodes")

    p_link = sub.add_parser("link", help="node X needs node Y to be done first")
    p_link.add_argument("node_id", type=int, help="the node that waits (X)")
    p_link.add_argument("needs_id", type=int, help="the node that must be done first (Y)")

    sub.add_parser("schedule", help="show order, layers and total")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    try:
        nodes = load_nodes(args.file)

        if args.command is None:
            run_menu(nodes, args.file)
        elif args.command == "add":
            do_add(nodes, args.label, args.weight, args.file)
        elif args.command == "remove":
            do_remove(nodes, args.node_id, args.file)
        elif args.command == "list":
            show_nodes(nodes)
        elif args.command == "link":
            do_link(nodes, args.node_id, args.needs_id, args.file)
        elif args.command == "schedule":
            print_schedule(nodes)

    except ValueError as error:
        print("Error:", error)
        sys.exit(1)


if __name__ == "__main__":
    main()