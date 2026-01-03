"""Unit tests for CLI module.

Tests cover command handlers and error handling following constitution standards.
"""

import pytest
from unittest.mock import patch
from io import StringIO
from todo_crud.task_manager import reset_state, add_task


@pytest.fixture(autouse=True)
def reset_between_tests():
    """Reset state before each test for isolation."""
    reset_state()
    yield
    reset_state()


class TestHandleAdd:
    """Tests for handle_add command handler."""

    def test_handle_add_creates_task_with_valid_input(self):
        """handle_add should create task when given valid text."""
        from todo_crud.cli import handle_add
        with patch('builtins.print') as mock_print:
            handle_add("Buy groceries")
            mock_print.assert_called_with("Task added (ID: 1)")

    def test_handle_add_shows_error_for_empty_input(self):
        """handle_add should show error when text is empty."""
        from todo_crud.cli import handle_add
        with patch('builtins.print') as mock_print:
            handle_add("")
            mock_print.assert_called_with(
                "Error: Task text cannot be empty. Use 'add <task text>'"
            )

    def test_handle_add_shows_error_for_whitespace_only(self):
        """handle_add should show error when text is only whitespace."""
        from todo_crud.cli import handle_add
        with patch('builtins.print') as mock_print:
            handle_add("   ")
            mock_print.assert_called_with(
                "Error: Task text cannot be empty. Use 'add <task text>'"
            )


class TestHandleView:
    """Tests for handle_view command handler."""

    def test_handle_view_shows_empty_message_when_no_tasks(self):
        """handle_view should show helpful message when list is empty."""
        from todo_crud.cli import handle_view
        with patch('builtins.print') as mock_print:
            handle_view()
            mock_print.assert_any_call("No tasks yet. Use 'add <task text>' to create one.")

    def test_handle_view_displays_all_tasks(self):
        """handle_view should display all tasks with status."""
        from todo_crud.cli import handle_view
        add_task("Task A")
        add_task("Task B")
        with patch('builtins.print') as mock_print:
            handle_view()
            # Should call print for header and each task
            calls = [str(c) for c in mock_print.call_args_list]
            assert any("Task A" in c for c in calls)
            assert any("Task B" in c for c in calls)

    def test_handle_view_shows_completion_status(self):
        """handle_view should show [x] for complete, [ ] for incomplete."""
        from todo_crud.cli import handle_view
        add_task("Task A")
        add_task("Task B")
        # Mark first task complete
        from todo_crud.task_manager import complete_task
        complete_task(1)
        with patch('builtins.print') as mock_print:
            handle_view()
            calls = [str(c) for c in mock_print.call_args_list]
            output = " ".join(calls)
            assert "[x]" in output  # Completed task
            assert "[ ]" in output  # Incomplete task


class TestHandleComplete:
    """Tests for handle_complete command handler."""

    def test_handle_complete_marks_task_complete(self):
        """handle_complete should mark task as complete."""
        from todo_crud.cli import handle_complete
        add_task("Task")
        with patch('builtins.print') as mock_print:
            handle_complete("1")
            mock_print.assert_called_with("Task 1 marked as complete")

    def test_handle_complete_shows_error_for_invalid_id(self):
        """handle_complete should show error for non-existent ID."""
        from todo_crud.cli import handle_complete
        with patch('builtins.print') as mock_print:
            handle_complete("999")
            mock_print.assert_called_with("Error: Task 999 not found")

    def test_handle_complete_shows_error_for_non_numeric_input(self):
        """handle_complete should show error for non-numeric ID."""
        from todo_crud.cli import handle_complete
        with patch('builtins.print') as mock_print:
            handle_complete("abc")
            assert "Invalid task ID" in str(mock_print.call_args)

    def test_handle_complete_shows_error_for_missing_id(self):
        """handle_complete should show error when ID is missing."""
        from todo_crud.cli import handle_complete
        with patch('builtins.print') as mock_print:
            handle_complete("")
            mock_print.assert_called_with(
                "Error: Missing task ID. Use 'complete <id>'"
            )


class TestHandleUpdate:
    """Tests for handle_update command handler."""

    def test_handle_update_changes_task_text(self):
        """handle_update should change task text."""
        from todo_crud.cli import handle_update
        add_task("Original")
        with patch('builtins.print') as mock_print:
            handle_update("1 Updated text")
            mock_print.assert_called_with("Task 1 updated")

    def test_handle_update_shows_error_for_invalid_id(self):
        """handle_update should show error for non-existent ID."""
        from todo_crud.cli import handle_update
        with patch('builtins.print') as mock_print:
            handle_update("999 New text")
            mock_print.assert_called_with("Error: Task 999 not found")

    def test_handle_update_shows_error_for_empty_text(self):
        """handle_update should show error when new text is empty."""
        from todo_crud.cli import handle_update
        add_task("Task")
        # When "1 " is passed (ID + space + empty), it parses to "1" and shows missing args
        with patch('builtins.print') as mock_print:
            handle_update("1 ")  # ID with trailing space, no actual text
            calls = [str(c) for c in mock_print.call_args_list]
            # Either missing args or empty text error is acceptable
            output = " ".join(calls)
            assert "Error" in output

    def test_handle_update_shows_error_for_missing_args(self):
        """handle_update should show error when arguments are missing."""
        from todo_crud.cli import handle_update
        with patch('builtins.print') as mock_print:
            handle_update("")
            mock_print.assert_called_with(
                "Error: Missing arguments. Use 'update <id> <new text>'"
            )


class TestHandleDelete:
    """Tests for handle_delete command handler."""

    def test_handle_delete_removes_task(self):
        """handle_delete should remove task from list."""
        from todo_crud.cli import handle_delete
        add_task("Task")
        with patch('builtins.print') as mock_print:
            handle_delete("1")
            mock_print.assert_called_with("Task 1 deleted")

    def test_handle_delete_shows_error_for_invalid_id(self):
        """handle_delete should show error for non-existent ID."""
        from todo_crud.cli import handle_delete
        with patch('builtins.print') as mock_print:
            handle_delete("999")
            mock_print.assert_called_with("Error: Task 999 not found")

    def test_handle_delete_shows_error_for_non_numeric_input(self):
        """handle_delete should show error for non-numeric ID."""
        from todo_crud.cli import handle_delete
        with patch('builtins.print') as mock_print:
            handle_delete("abc")
            assert "Invalid task ID" in str(mock_print.call_args)


class TestHandleUnknown:
    """Tests for handle_unknown command handler."""

    def test_handle_unknown_shows_error_and_help(self):
        """handle_unknown should show error and suggest help."""
        from todo_crud.cli import handle_unknown
        with patch('builtins.print') as mock_print:
            handle_unknown("badcmd")
            calls = [str(c) for c in mock_print.call_args_list]
            output = " ".join(calls)
            assert "Unknown command" in output
            assert "help" in output


class TestShowHelp:
    """Tests for show_help function."""

    def test_show_help_displays_all_commands(self):
        """show_help should display all available commands."""
        from todo_crud.cli import show_help
        with patch('builtins.print') as mock_print:
            show_help()
            calls = [str(c) for c in mock_print.call_args_list]
            output = " ".join(calls)
            assert "add" in output
            assert "view" in output
            assert "complete" in output
            assert "update" in output
            assert "delete" in output
            assert "help" in output
            assert "exit" in output
