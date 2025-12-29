# Tasks: Todo In-Memory Python Console Application

**Input**: Design documents from `/specs/1-todo-console-app/`
**Prerequisites**: plan.md, spec.md, data-model.md

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Project Setup & Foundation

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory `todo-app/`
- [X] T002 Initialize UV project in `todo-app/`: `uv init`
- [X] T003 Configure `pyproject.toml` with Python 3.13+ requirement.
- [X] T004 Create directory structure: `src/todo_app/` and `tests/`
- [X] T005 [P] Create `src/todo_app/__init__.py`
- [X] T006 [P] Create `src/todo_app/main.py` with a "Hello World" entry point.
- [X] T007 [P] Create `src/todo_app/models.py`
- [X] T008 [P] Create `src/todo_app/storage.py`
- [X] T009 [P] Create `src/todo_app/cli.py`
- [X] T010 [P] Create `src/todo_app/utils.py`
- [X] T011 [P] Create `README.md`

## Phase 2: Data Model Implementation

**Purpose**: Core data structures for the application.

- [X] T012 [US1] Implement the `Task` class in `src/todo_app/models.py` with attributes: `id`, `title`, `description`, `is_complete`, `created_at`. Include `__str__` and `__repr__` methods.
- [X] T013 [US1] Implement the `TaskStorage` class in `src/todo_app/storage.py`.
- [X] T014 [US1] Implement `add_task` method in `TaskStorage`.
- [X] T015 [US1] Implement `get_task` method in `TaskStorage`.
- [X] T016 [US1] Implement `get_all_tasks` method in `TaskStorage`.
- [X] T017 [US2] Implement `update_task` method in `TaskStorage`.
- [X] T018 [US3] Implement `delete_task` method in `TaskStorage`.
- [X] T019 [US4] Implement `toggle_complete` method in `TaskStorage`.
- [X] T020 [P] Implement utility functions for input validation, date formatting, and string truncation in `src/todo_app/utils.py`.

## Phase 3: CLI Interface - Basic Structure

**Purpose**: A working menu system for the user to interact with.

- [X] T021 Implement the `CLI` class in `src/todo_app/cli.py`.
- [X] T022 Implement `display_menu` method in `CLI`.
- [X] T023 Implement `get_user_choice` method in `CLI`.
- [X] T024 Implement the main `run` loop in `CLI`.
- [X] T025 [P] Implement helper methods for getting user input in `CLI`: `get_string_input`, `get_task_id_input`, `confirm_action`.

## Phase 4: Feature Implementation - Create & Read (User Story 1)

**Goal**: Users can add tasks and view the complete list.
**Independent Test**: Run the app, add a task, then view all tasks to see the newly added task.

- [X] T026 [US1] Implement `add_task_flow` in `CLI`.
- [X] T027 [US1] Implement `view_tasks_flow` in `CLI`.
- [X] T028 [US1] Integrate `add_task_flow` and `view_tasks_flow` with the main run loop in `CLI`.

## Phase 5: Feature Implementation - Update (User Story 2)

**Goal**: Users can update existing tasks.
**Independent Test**: Run the app, add a task, then update the task's title and/or description. View the task again to confirm the changes.

- [X] T029 [US2] Implement `update_task_flow` in `CLI`.
- [X] T030 [US2] Integrate `update_task_flow` with the main run loop in `CLI`.

## Phase 6: Feature Implementation - Delete (User Story 3)

**Goal**: Users can delete tasks.
**Independent Test**: Run the app, add a task, then delete it. View all tasks to confirm it's gone.

- [X] T031 [US3] Implement `delete_task_flow` in `CLI`.
- [X] T032 [US3] Integrate `delete_task_flow` with the main run loop in `CLI`.

## Phase 7: Feature Implementation - Status Toggle (User Story 4)

**Goal**: Users can mark tasks as complete or incomplete.
**Independent Test**: Run the app, add a task, then toggle its status. View the task to confirm the status has changed.

- [X] T033 [US4] Implement `toggle_task_status_flow` in `CLI`.
- [X] T034 [US4] Integrate `toggle_task_status_flow` with the main run loop in `CLI`.

## Phase 8: Polish & Integration

**Purpose**: Final improvements to UX and documentation.

- [X] T035 Wire all components together in `src/todo_app/main.py`.
- [X] T036 [P] Improve user experience with welcome messages, "Press Enter to continue" prompts, and standardized message formatting.
- [X] T037 [P] Refine input validation and error messages.
- [X] T038 Write the `README.md` with setup, usage, and feature documentation.
- [X] T039 Add docstrings to all classes and methods.
- [X] T040 Final code cleanup: remove debug statements, commented-out code, and unused imports.

## Dependencies & Execution Order

- **Phase 1** must be completed before any other phase.
- **Phase 2** depends on Phase 1.
- **Phase 3** depends on Phase 2.
- **User Story Phases (4-7)** can be implemented in any order after Phase 3 is complete, but the numbered order is recommended.
- **Phase 8** is the final phase and depends on all other phases being complete.

## Parallel Execution Examples

- In **Phase 1**, tasks T005-T011 can be run in parallel.
- In **Phase 2**, task T020 can be done in parallel with T012-T019.
- In **Phase 3**, task T025 can be done in parallel with T021-T024.
