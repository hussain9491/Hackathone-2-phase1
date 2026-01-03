# Data Model: Todo CRUD Console Application

## Task Entity

Represents a single todo item stored in memory.

### Schema

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `id` | integer | Yes | Auto-generated | Unique identifier (1-based, auto-incremented) |
| `text` | string | Yes | N/A | Task description content |
| `completed` | boolean | Yes | False | Whether task is marked as done |

### Validation Rules

- `id`: Must be unique, positive integer, 1-based
- `text`: Non-empty string, 1-200 characters recommended
- `completed`: Boolean, false by default

### State Transitions

```
New Task (completed=False)
        ↓ [mark_complete]
Task Complete (completed=True)
        ↓ [uncomplete - not implemented in Phase I]
New Task (completed=False)
```

Note: Un-completing a task is not required for Phase I.

## In-Memory Storage

### Storage Structure

```python
# Global state in task_manager.py
tasks: List[Dict] = []
next_id: int = 1
```

### Example State

```python
[
    {"id": 1, "text": "Buy groceries", "completed": False},
    {"id": 2, "text": "Call mom", "completed": True},
    {"id": 3, "text": "Finish report", "completed": False}
]
```

## Operations

| Operation | Input | Output | Side Effect |
|-----------|-------|--------|-------------|
| `add_task(text)` | text: str | task: dict | Appends to tasks list |
| `get_all_tasks()` | None | list: List[dict] | None |
| `get_task(id)` | id: int | task: dict or None | None |
| `complete_task(id)` | id: int | bool (success) | Updates completed=True |
| `update_task(id, text)` | id: int, text: str | bool (success) | Updates text |
| `delete_task(id)` | id: int | bool (success) | Removes from list |

## No External Dependencies

This data model uses only Python standard library:
- `List` from `typing`
- No database, ORM, or external libraries
