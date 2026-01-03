# Task Manager - Core business logic for Todo CRUD application
# Manages in-memory task storage with auto-incrementing IDs

from typing import List, Dict, Optional
from todo_crud.models import create_task

# In-memory storage - persists while app runs
tasks: List[Dict] = []
next_id: int = 1


def reset_state() -> None:
    """Reset state for testing purposes."""
    global tasks, next_id
    tasks = []
    next_id = 1


def add_task(text: str) -> Dict:
    """
    Add a new task to the task list.

    Args:
        text: The task description

    Returns:
        The created task dictionary
    """
    global next_id
    task = create_task(text, next_id)
    tasks.append(task)
    next_id += 1
    return task


def get_all_tasks() -> List[Dict]:
    """
    Get all tasks.

    Returns:
        List of all task dictionaries
    """
    return tasks.copy()


def get_task(task_id: int) -> Optional[Dict]:
    """
    Get a task by its ID.

    Args:
        task_id: The task ID to find

    Returns:
        Task dictionary if found, None otherwise
    """
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def complete_task(task_id: int) -> bool:
    """
    Mark a task as complete.

    Args:
        task_id: The task ID to mark complete

    Returns:
        True if task was found and updated, False otherwise
    """
    task = get_task(task_id)
    if task is not None:
        task["completed"] = True
        return True
    return False


def update_task(task_id: int, text: str) -> bool:
    """
    Update a task's text content.

    Args:
        task_id: The task ID to update
        text: The new task text

    Returns:
        True if task was found and updated, False otherwise
    """
    task = get_task(task_id)
    if task is not None:
        task["text"] = text
        return True
    return False


def delete_task(task_id: int) -> bool:
    """
    Delete a task from the list.

    Args:
        task_id: The task ID to delete

    Returns:
        True if task was found and removed, False otherwise
    """
    global tasks
    original_count = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]
    return len(tasks) < original_count


def get_task_count() -> int:
    """Return the number of tasks in the list."""
    return len(tasks)
