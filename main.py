from cooking_step import CookingStep
from step_manager import (
    add_step,
    remove_step,
    list_steps,
    add_dependency,
)


def ask_duration():
    text = input("Enter duration in minutes: ")
    try:
        return float(text)
    except ValueError:
        raise ValueError("Duration must be a number")


def main():
    steps = []

    while True:
        print("\n--- Recipe Planner ---")
        print("1. Add cooking step")
        print("2. Remove cooking step")
        print("3. List cooking steps")
        print("4. Add dependency")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        # any ValueError (bad input, duplicate ID, missing step ...) is shown
        # as a message and the menu keeps running
        try:
            if choice == "1":
                step_id = input("Enter step ID (for example S1): ").strip()
                name = input("Enter step name: ")
                duration = ask_duration()

                step = CookingStep(step_id, name, duration)
                add_step(steps, step)

                print("Step added successfully.")

            elif choice == "2":
                step_id = input("Enter step ID to remove: ").strip()

                if remove_step(steps, step_id):
                    print("Step removed successfully.")
                else:
                    print("Step not found.")

            elif choice == "3":
                list_steps(steps)

            elif choice == "4":
                step_id = input("Enter the step ID that depends on another: ").strip()
                dependency_id = input("Enter the required step ID: ").strip()

                if add_dependency(steps, step_id, dependency_id):
                    print("Dependency added successfully.")
                else:
                    print("That dependency already exists.")

            elif choice == "5":
                print("Goodbye!")
                break

            else:
                print("Invalid option.")

        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()