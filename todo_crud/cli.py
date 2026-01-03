#!/usr/bin/env python3
"""
Todo CRUD Console Application
A simple command-line task manager with in-memory storage.
"""

import sys
from todo_crud.task_manager import (
    add_task, get_all_tasks, complete_task, update_task, delete_task
)
from todo_crud.models import task_to_display


def show_help() -> None:
    """Display available commands."""
    print("""
Available Commands:
  add <text>      - Add a new task
  view            - Show all tasks
  complete <id>   - Mark task as complete
  update <id> <text> - Update task text
  delete <id>     - Delete a task
  help            - Show this help message
  exit            - Quit the application
""")


def handle_add(args: str) -> None:
    """Handle the add command."""
    if not args or not args.strip():
        print("Error: Task text cannot be empty. Use 'add <task text>'")
        return
    task = add_task(args.strip())
    print(f"Task added (ID: {task['id']})")


def handle_view() -> None:
    """Handle the view command."""
    tasks = get_all_tasks()
    if not tasks:
        print("No tasks yet. Use 'add <task text>' to create one.")
        return

    print("Tasks:")
    for i, task in enumerate(tasks, 1):
        print(f"  {task_to_display(task, i)}")


def handle_complete(args: str) -> None:
    """Handle the complete command."""
    if not args:
        print("Error: Missing task ID. Use 'complete <id>'")
        return

    try:
        task_id = int(args.strip())
    except ValueError:
        print(f"Error: Invalid task ID '{args}'. Must be a number.")
        return

    if complete_task(task_id):
        print(f"Task {task_id} marked as complete")
    else:
        print(f"Error: Task {task_id} not found")


def handle_update(args: str) -> None:
    """Handle the update command."""
    parts = args.strip().split(maxsplit=1)
    if len(parts) < 2:
        print("Error: Missing arguments. Use 'update <id> <new text>'")
        return

    try:
        task_id = int(parts[0])
        new_text = parts[1]
    except ValueError:
        print(f"Error: Invalid task ID '{parts[0]}'. Must be a number.")
        return

    if not new_text.strip():
        print("Error: Task text cannot be empty.")
        return

    if update_task(task_id, new_text):
        print(f"Task {task_id} updated")
    else:
        print(f"Error: Task {task_id} not found")


def handle_delete(args: str) -> None:
    """Handle the delete command."""
    if not args:
        print("Error: Missing task ID. Use 'delete <id>'")
        return

    try:
        task_id = int(args.strip())
    except ValueError:
        print(f"Error: Invalid task ID '{args}'. Must be a number.")
        return

    if delete_task(task_id):
        print(f"Task {task_id} deleted")
    else:
        print(f"Error: Task {task_id} not found")


def handle_unknown(command: str) -> None:
    """Handle unknown commands."""
    print(f"Error: Unknown command '{command}'")
    print("Type 'help' for available commands.")


def main() -> None:
    """Main application loop."""
    print("=== Todo List Manager ===")
    print("Type 'help' for commands.\n")

    while True:
        try:
            user_input = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue

        # Parse command and arguments
        parts = user_input.split(maxsplit=1)
        command = parts[0].lower()
        args = parts[1] if len(parts) > 1 else ""

        # Route to handler
        if command == "exit":
            print("Goodbye!")
            break
        elif command == "help":
            show_help()
        elif command == "add":
            handle_add(args)
        elif command == "view":
            handle_view()
        elif command == "complete":
            handle_complete(args)
        elif command == "update":
            handle_update(args)
        elif command == "delete":
            handle_delete(args)
        else:
            handle_unknown(command)


if __name__ == "__main__":
    main()
