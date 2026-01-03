# Tasks: Todo CRUD Console Application

**Input**: Design documents from `/specs/1-todo-crud/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), data-model.md

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

---

## Phase 1: Foundation (Setup & Core Structure)

**Purpose**: Project initialization and basic infrastructure

- [X] T001 Create project directory structure per plan.md (`todo_crud/` package and `tests/` directory)
- [X] T002 Create `todo_crud/__init__.py` package marker file
- [X] T003 Create `tests/__init__.py` test package marker file
- [X] T004 [P] Define Task data structure in `todo_crud/models.py` (dict with id, text, completed fields)
- [X] T005 [P] Implement task ID counter and list initialization in `todo_crud/task_manager.py`
- [X] T006 Implement main CLI loop skeleton in `todo_crud/cli.py` (accept input, exit on 'quit')

**Checkpoint 1**: Foundation ready - structure defined, loop accepts input and exits cleanly

---

## Phase 2: User Story 1 - Add Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can add new tasks to their todo list

**Independent Test**: Launch app, run `add Buy groceries`, then `view` - task appears in list

### Implementation for User Story 1

- [X] T007 [US1] Implement `add_task(text)` function in `todo_crud/task_manager.py`
- [X] T008 [US1] Implement `handle_add(args)` command handler in `todo_crud/cli.py`
- [X] T009 [US1] Wire `add` command to handler in CLI command dictionary
- [X] T010 [US1] Add input validation for empty task text (prompt for valid input)

**Checkpoint 2**: User Story 1 complete - can add tasks, view confirms addition

---

## Phase 3: User Story 2 - View Tasks (Priority: P1)

**Goal**: Users can see all current tasks with their completion status

**Independent Test**: Add multiple tasks, run `view` - all tasks display with status indicators

### Implementation for User Story 2

- [X] T011 [US2] Implement `get_all_tasks()` function in `todo_crud/task_manager.py`
- [X] T012 [US2] Implement `handle_view()` command handler in `todo_crud/cli.py`
- [X] T013 [US2] Format task display with ID, status indicator ([ ]/[x]), and text
- [X] T014 [US2] Handle empty list case (display helpful message)

**Checkpoint 3**: User Story 2 complete - view shows all tasks with status

---

## Phase 4: User Story 3 - Mark Task Complete (Priority: P1)

**Goal**: Users can mark tasks as done to track progress

**Independent Test**: Add task, mark complete, view - task shows [x] status

### Implementation for User Story 3

- [X] T015 [US3] Implement `complete_task(id)` function in `todo_crud/task_manager.py`
- [X] T016 [US3] Implement `handle_complete(args)` command handler in `todo_crud/cli.py`
- [X] T017 [US3] Handle invalid task ID (display error message, graceful continue)
- [X] T018 [US3] Handle already-complete task (graceful, no error)

**Checkpoint 4**: User Story 3 complete - can mark tasks complete

---

## Phase 5: User Story 4 - Update Task Text (Priority: P2)

**Goal**: Users can edit task descriptions to correct mistakes

**Independent Test**: Add task with typo, update it, view shows corrected text

### Implementation for User Story 4

- [X] T019 [US4] Implement `update_task(id, text)` function in `todo_crud/task_manager.py`
- [X] T020 [US4] Implement `handle_update(args)` command handler in `todo_crud/cli.py`
- [X] T021 [US4] Add input validation for empty update text (preserve original)
- [X] T022 [US4] Handle invalid task ID (display error message)

**Checkpoint 5**: User Story 4 complete - can update task text

---

## Phase 6: User Story 5 - Delete Tasks (Priority: P2)

**Goal**: Users can remove tasks from their list

**Independent Test**: Add tasks, delete one, view confirms removal

### Implementation for User Story 5

- [X] T023 [US5] Implement `delete_task(id)` function in `todo_crud/task_manager.py`
- [X] T024 [US5] Implement `handle_delete(args)` command handler in `todo_crud/cli.py`
- [X] T025 [US5] Handle invalid task ID (display error message)
- [X] T026 [US5] Handle successful deletion confirmation

**Checkpoint 6**: User Story 5 complete - can delete tasks

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that enhance the complete application

- [X] T027 Implement `help` command showing all available commands
- [X] T028 Implement `exit` command with friendly goodbye message
- [X] T029 Add input validation for unknown commands (helpful error)
- [X] T030 Test complete add/view/update/complete/delete cycle end-to-end
- [X] T031 Test edge cases: empty input, invalid IDs, long text
- [ ] T032 Create `tests/test_task_manager.py` with unit tests for all operations
- [ ] T033 Create `tests/test_cli.py` with unit tests for CLI handlers
- [ ] T034 Verify quickstart.md examples work correctly

**Final Checkpoint**: All features working, all acceptance criteria met

---

## Dependencies & Execution Order

### Phase Dependencies

| Phase | Depends On | Blocks |
|-------|-----------|--------|
| Phase 1: Foundation | None | All subsequent phases |
| Phase 2: US1 Add | Phase 1 | Can proceed with Phase 3+ |
| Phase 3: US2 View | Phase 1 | Can proceed with Phase 4+ |
| Phase 4: US3 Complete | Phase 1 | Can proceed with Phase 5+ |
| Phase 5: US4 Update | Phase 1 | Can proceed with Phase 6+ |
| Phase 6: US5 Delete | Phase 1 | Can proceed with Phase 7 |
| Phase 7: Polish | All US complete | Final deliverable |

### User Story Dependencies

All user stories depend ONLY on Foundation (Phase 1) completion:
- US1 (Add): Can start after Phase 1
- US2 (View): Can start after Phase 1
- US3 (Complete): Can start after Phase 1
- US4 (Update): Can start after Phase 1
- US5 (Delete): Can start after Phase 1

**Note**: All stories are independent and can be implemented in parallel.

### Within Each User Story

- Task data structure (T004) must complete before any task operation
- Model definitions before CLI handlers
- Handler implementation before wiring commands
- Story complete before checkpoint validation

---

## Parallel Opportunities

### Within Phase 1 (Foundation)
- T002, T003, T004, T005 can run in parallel (different files, no dependencies)

### After Foundation
- All user stories (US1-US5) can proceed in parallel
- Each story's implementation tasks (model → handler → wiring) are sequential within story

### Example Parallel Execution

```
Developer A: US1 (Add) → US4 (Update)
Developer B: US2 (View) → US5 (Delete)
Developer C: US3 (Complete) → Polish phase
```

---

## Implementation Strategy

### MVP First (Phase 1 + Phase 2 + Phase 3 + Phase 4)

1. Complete Phase 1: Foundation
2. Complete Phase 2: US1 (Add)
3. Complete Phase 3: US2 (View)
4. Complete Phase 4: US3 (Complete)
5. **STOP and VALIDATE**: Core 3 features work - MVP ready!

### Incremental Delivery

1. Foundation ready → Checkpoint 1
2. Add User Story 1 → Checkpoint 2 → Validate
3. Add User Story 2 → Checkpoint 3 → Validate
4. Add User Story 3 → Checkpoint 4 → Validate
5. Add User Story 4 → Checkpoint 5 → Validate
6. Add User Story 5 → Checkpoint 6 → Validate
7. Polish phase → Final deliverable

### Sequential (Single Developer)

Phase 1 → Phase 2 → Phase 3 → Phase 4 → Phase 5 → Phase 6 → Phase 7

---

## Summary

| Metric | Value |
|--------|-------|
| Total Tasks | 34 |
| Foundation Tasks | 6 |
| User Story Tasks | 23 (4-5 per story) |
| Polish Tasks | 8 |
| Checkpoints | 7 (after each phase) |

### MVP Scope

Complete Phases 1-4 for MVP (Add, View, Complete tasks)
- Tasks T001-T018
- Core 3 features functional

### Full Feature Scope

All 7 phases for complete application
- Tasks T001-T034
- All 5 CRUD features
- Polish and testing
