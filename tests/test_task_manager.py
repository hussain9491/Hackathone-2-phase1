"""Unit tests for task_manager module.

Tests cover all CRUD operations following constitution testing standards.
"""

import pytest
from todo_crud.task_manager import (
    reset_state, add_task, get_all_tasks, get_task,
    complete_task, update_task, delete_task, get_task_count
)


@pytest.fixture(autouse=True)
def reset_between_tests():
    """Reset state before each test for isolation."""
    reset_state()
    yield
    reset_state()


class TestAddTask:
    """Tests for add_task function."""

    def test_add_task_creates_new_task_with_auto_incremented_id(self):
        """Adding first task should have ID 1."""
        task = add_task("Buy groceries")
        assert task["id"] == 1
        assert task["text"] == "Buy groceries"
        assert task["completed"] is False

    def test_add_multiple_tasks_increments_ids_sequentially(self):
        """Each new task should get next sequential ID."""
        task1 = add_task("First task")
        task2 = add_task("Second task")
        task3 = add_task("Third task")
        assert task1["id"] == 1
        assert task2["id"] == 2
        assert task3["id"] == 3

    def test_add_task_adds_to_task_list(self):
        """Added task should appear in get_all_tasks."""
        add_task("Test task")
        tasks = get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0]["text"] == "Test task"

    def test_add_task_returns_created_task(self):
        """add_task should return the created task dict."""
        task = add_task("Test task")
        assert isinstance(task, dict)
        assert "id" in task
        assert "text" in task
        assert "completed" in task


class TestGetTask:
    """Tests for get_task function."""

    def test_get_task_returns_none_for_nonexistent_id(self):
        """Looking up non-existent ID should return None."""
        result = get_task(999)
        assert result is None

    def test_get_task_returns_correct_task(self):
        """Looking up existing ID should return that task."""
        add_task("Task A")
        add_task("Task B")
        task = get_task(2)
        assert task["text"] == "Task B"


class TestGetAllTasks:
    """Tests for get_all_tasks function."""

    def test_get_all_tasks_returns_copy(self):
        """get_all_tasks should return a copy, not the original list."""
        add_task("Test")
        tasks = get_all_tasks()
        tasks.clear()  # Modifying copy should not affect original
        assert get_task_count() == 1

    def test_get_all_tasks_returns_empty_list_when_no_tasks(self):
        """get_all_tasks on empty list should return empty list."""
        tasks = get_all_tasks()
        assert tasks == []


class TestCompleteTask:
    """Tests for complete_task function."""

    def test_complete_task_changes_status_to_true(self):
        """Completing a task should set completed to True."""
        add_task("Task")
        result = complete_task(1)
        task = get_task(1)
        assert result is True
        assert task["completed"] is True

    def test_complete_task_returns_false_for_nonexistent_id(self):
        """Completing non-existent task should return False."""
        result = complete_task(999)
        assert result is False

    def test_complete_task_only_affects_target_task(self):
        """Completing one task should not affect others."""
        add_task("Task A")
        add_task("Task B")
        complete_task(1)
        assert get_task(1)["completed"] is True
        assert get_task(2)["completed"] is False


class TestUpdateTask:
    """Tests for update_task function."""

    def test_update_task_changes_text(self):
        """Updating task should change its text."""
        add_task("Original")
        result = update_task(1, "Updated")
        assert result is True
        assert get_task(1)["text"] == "Updated"

    def test_update_task_returns_false_for_nonexistent_id(self):
        """Updating non-existent task should return False."""
        result = update_task(999, "New text")
        assert result is False

    def test_update_task_only_affects_target_task(self):
        """Updating one task should not affect others."""
        add_task("Task A")
        add_task("Task B")
        update_task(1, "Modified A")
        assert get_task(1)["text"] == "Modified A"
        assert get_task(2)["text"] == "Task B"


class TestDeleteTask:
    """Tests for delete_task function."""

    def test_delete_task_removes_from_list(self):
        """Deleting task should remove it from the list."""
        add_task("Task A")
        add_task("Task B")
        result = delete_task(1)
        assert result is True
        assert get_task_count() == 1
        assert get_task(1) is None

    def test_delete_task_returns_false_for_nonexistent_id(self):
        """Deleting non-existent task should return False."""
        result = delete_task(999)
        assert result is False

    def test_delete_task_renumbers_ids(self):
        """Deleting a task should not renumber remaining IDs."""
        add_task("A")
        add_task("B")
        add_task("C")
        delete_task(2)
        assert get_task(1)["text"] == "A"
        assert get_task(2) is None  # ID 2 deleted
        assert get_task(3)["text"] == "C"  # ID 3 unchanged


class TestTaskCount:
    """Tests for get_task_count function."""

    def test_get_task_count_returns_zero_for_empty_list(self):
        """Empty task list should return count of 0."""
        assert get_task_count() == 0

    def test_get_task_count_returns_correct_count(self):
        """Task count should reflect number of tasks."""
        assert get_task_count() == 0
        add_task("A")
        assert get_task_count() == 1
        add_task("B")
        assert get_task_count() == 2
        delete_task(1)
        assert get_task_count() == 1
