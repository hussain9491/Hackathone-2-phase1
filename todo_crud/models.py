# Task data model for Todo CRUD application
# Uses simple dictionary structure: {"id": int, "text": str, "completed": bool}

from typing import List, Dict, Optional


def create_task(text: str, task_id: int) -> Dict:
    """
    Create a new task dictionary with the given text and ID.

    Args:
        text: The task description
        task_id: Unique identifier for the task

    Returns:
        Dictionary with id, text, and completed fields
    """
    return {
        "id": task_id,
        "text": text,
        "completed": False
    }


def task_to_display(task: Dict, index: int) -> str:
    """
    Format a task for display with status indicator.

    Args:
        task: Task dictionary
        index: 1-based position in list

    Returns:
        Formatted string like "1. [ ] Buy groceries"
    """
    status = "[x]" if task["completed"] else "[ ]"
    return f"{index}. {status} {task['text']}"
