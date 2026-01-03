# Quickstart: Todo CRUD Console Application

## Prerequisites

- Python 3.x installed
- No additional dependencies required

## Installation

```bash
# No installation needed - run directly from source
cd TODO_LIST_phase1
```

## Running the Application

```bash
# Option 1: Run as module
python -m todo_crud.cli

# Option 2: Run CLI script directly
python todo_crud/cli.py
```

## Commands Reference

| Command | Description | Example |
|---------|-------------|---------|
| `add <text>` | Create a new task | `add Buy groceries` |
| `view` | Display all tasks | `view` |
| `complete <id>` | Mark task as done | `complete 1` |
| `update <id> <text>` | Edit task description | `update 1 Buy milk` |
| `delete <id>` | Remove a task | `delete 1` |
| `help` | Show available commands | `help` |
| `exit` | Quit the application | `exit` |

## Usage Example

```
$ python -m todo_crud.cli

=== Todo List Manager ===
Type 'help' for commands.

> add Buy groceries
Task added (ID: 1)

> add Call mom
Task added (ID: 2)

> view
Tasks:
1. [ ] Buy groceries
2. [ ] Call mom

> complete 1
Task 1 marked as complete

> view
Tasks:
1. [x] Buy groceries
2. [ ] Call mom

> exit
Goodbye!
```

## File Structure

```
todo_crud/
├── __init__.py
├── task_manager.py   # Core logic
├── cli.py           # Command interface
└── models.py        # Data structures
```

## Troubleshooting

**"Module not found" error**: Ensure you're running from the project root directory.

**Python version check**:
```bash
python --version
```

If using Python 2, run:
```bash
python3 -m todo_crud.cli
```
