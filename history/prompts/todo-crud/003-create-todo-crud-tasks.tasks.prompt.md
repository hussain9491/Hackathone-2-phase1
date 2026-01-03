---
id: "003"
title: create-todo-crud-tasks
stage: tasks
date: 2026-01-03
surface: agent
model: claude-sonnet-4-5-20250929
feature: todo-crud
branch: 1-todo-crud
user: user1542
command: /sp.tasks
labels: [todo-app, console, python, tasks]
links:
  spec: specs/1-todo-crud/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/1-todo-crud/tasks.md
tests: []
---

## Prompt

/sp.tasks

Analyzes specification and plan, generates task breakdown:

1. Atomic Unit Definition: Each task 15-30 min, one criterion
2. Dependency Ordering: Sequential with phases
3. Checkpoint Placement: After each phase
4. Lineage Traceability: Links to spec features
5. Acceptance Criteria: Testable outcome

Phase 1: Foundation
- Task 1.1: Define Task data structure (dict or class) — Criterion: Structure holds id, description, completed
- Task 1.2: Set up main app loop for commands — Criterion: Loop accepts input and exits on 'quit'

Checkpoint 1: Review structure against spec

Phase 2: Core Features
- Task 2.1: Implement Add task — Criterion: Adds to list, assigns ID, views confirm
- Task 2.2: Implement View tasks — Criterion: Prints all tasks with status
- Task 2.3: Implement Delete task — Criterion: Removes by ID, view shows gone

Checkpoint 2: Test add/view/delete cycle

Phase 3: Remaining Features
- Task 3.1: Implement Update task — Criterion: Changes description by ID
- Task 3.2: Implem

## Response snapshot

Created comprehensive task breakdown for Todo CRUD Console Application.

Created file:
- specs/1-todo-crud/tasks.md - 34 tasks across 7 phases with clear dependencies

Task breakdown:
- Phase 1: Foundation (6 tasks) - structure, models, main loop
- Phase 2: US1 Add Tasks (4 tasks) - add_task(), handler, validation
- Phase 3: US2 View Tasks (4 tasks) - get_all_tasks(), display formatting
- Phase 4: US3 Mark Complete (4 tasks) - complete_task(), error handling
- Phase 5: US4 Update Task (4 tasks) - update_task(), input validation
- Phase 6: US5 Delete Task (4 tasks) - delete_task(), confirmation
- Phase 7: Polish (8 tasks) - help, exit, edge cases, tests

MVP scope: Phases 1-4 (Add, View, Complete) = Tasks T001-T018

## Outcome

- ✅ Impact: Task list ready for implementation with 34 atomic tasks
- 🧪 Tests: Optional (included in Phase 7 polish)
- 📁 Files: 1 file created (tasks.md)
- 🔁 Next prompts: /sp.implement - Start implementation phases
- 🧠 Reflection: Tasks organized by user story for independent implementation. Clear checkpoints after each phase. Parallel opportunities identified.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
