import argparse
import sys

from cooking_step import CookingStep
from step_manager import (
    add_step,
    remove_step,
    list_steps,
    add_dependency,
    next_id,
)
from storage import load_steps, save_steps
from planner import print_plan


def ask_duration():
    text = input("Enter duration in minutes: ")
    try:
        return float(text)
    except ValueError:
        raise ValueError("Duration must be a number")


def ask_id(prompt):
    text = input(prompt).strip()
    try:
        return int(text)
    except ValueError:
        raise ValueError("Step ID must be a whole number")


# ---- actions (used by both the commands and the menu) ----

def do_add(steps, name, duration, filename):
    step_id = next_id(steps)
    add_step(steps, CookingStep(step_id, name, duration))
    save_steps(steps, filename)
    print(f"Step added successfully with ID {step_id}.")


def do_remove(steps, step_id, filename):
    if remove_step(steps, step_id):
        save_steps(steps, filename)
        print("Step removed successfully.")
    else:
        print("Step not found.")


def do_depend(steps, step_id, dependency_id, filename):
    if add_dependency(steps, step_id, dependency_id):
        save_steps(steps, filename)
        print("Dependency added successfully.")
    else:
        print("That dependency already exists.")


# ---- interactive menu (no arguments) ----

def run_menu(steps, filename):
    while True:
        print("\n--- Recipe Planner ---")
        print("1. Add cooking step")
        print("2. Remove cooking step")
        print("3. List cooking steps")
        print("4. Add dependency")
        print("5. Show cooking plan")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                name = input("Enter step name: ")
                duration = ask_duration()
                do_add(steps, name, duration, filename)

            elif choice == "2":
                step_id = ask_id("Enter step ID to remove: ")
                do_remove(steps, step_id, filename)

            elif choice == "3":
                list_steps(steps)

            elif choice == "4":
                step_id = ask_id("Enter the step ID that depends on another: ")
                dependency_id = ask_id("Enter the required step ID: ")
                do_depend(steps, step_id, dependency_id, filename)

            elif choice == "5":
                print_plan(steps)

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
        description="Cooking Recipe Step Planner. "
                    "Run without a command to open the interactive menu."
    )
    parser.add_argument(
        "--file", default="recipe.json",
        help="JSON file with the recipe (default: recipe.json)",
    )

    sub = parser.add_subparsers(dest="command")

    p_add = sub.add_parser("add", help="add a cooking step")
    p_add.add_argument("name", help='step name, in quotes if it has spaces')
    p_add.add_argument("duration", type=float, help="duration in minutes")

    p_remove = sub.add_parser("remove", help="remove a cooking step")
    p_remove.add_argument("step_id", type=int, help="ID of the step")

    sub.add_parser("list", help="list all cooking steps")

    p_dep = sub.add_parser("depend", help="step X needs step Y to be done first")
    p_dep.add_argument("step_id", type=int, help="the step that waits (X)")
    p_dep.add_argument("needs_id", type=int, help="the step that must be done first (Y)")

    sub.add_parser("plan", help="show cooking order, parallel stages and total time")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    try:
        steps = load_steps(args.file)

        if args.command is None:
            run_menu(steps, args.file)
        elif args.command == "add":
            do_add(steps, args.name, args.duration, args.file)
        elif args.command == "remove":
            do_remove(steps, args.step_id, args.file)
        elif args.command == "list":
            list_steps(steps)
        elif args.command == "depend":
            do_depend(steps, args.step_id, args.needs_id, args.file)
        elif args.command == "plan":
            print_plan(steps)

    except ValueError as error:
        print("Error:", error)
        sys.exit(1)


if __name__ == "__main__":
    main()