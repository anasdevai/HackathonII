---
id: 2
title: Create Development Plan for Todo Console App
stage: plan
date: 2025-12-26
surface: agent
model: gemini-pro
feature: 1-todo-console-app
branch: 1-todo-console-app
user: {{USER}}
command: /sp.plan
labels: [plan, setup]
links:
  spec: specs/1-todo-console-app/spec.md
  plan: specs/1-todo-console-app/plan.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/1-todo-console-app/plan.md
  - specs/1-todo-console-app/research.md
  - specs/1-todo-console-app/data-model.md
  - specs/1-todo-console-app/quickstart.md
tests:
  - None
---

## Prompt

/sp.plan 
Here's a comprehensive plan prompt for your Todo In-Memory Python Console App:

---

# Todo In-Memory Python Console Application - Development Plan

## Project Context

You are tasked with building a command-line todo application in Python 3.13+ using UV for package management. The application will store tasks in memory and provide full CRUD functionality through an interactive console interface.

## Development Approach

Break down the project into logical phases, building from foundation to features. Each phase should produce working, testable code before moving to the next phase.

---

## Phase 1: Project Setup & Foundation (Est. 30 minutes)

### Tasks:
1. **Initialize Project Structure**
   - Create project directory: `todo-app/`
   - Set up UV project: `uv init`
   - Configure `pyproject.toml` with Python 3.13+ requirement
   - Create directory structure: `src/todo_app/`, `tests/`

2. **Create Core Files**
   - `src/todo_app/__init__.py`
   - `src/todo_app/main.py` (entry point stub)
   - `src/todo_app/models.py` (Task model)
   - `src/todo_app/storage.py` (storage management)
   - `src/todo_app/cli.py` (CLI interface)
   - `src/todo_app/utils.py` (helper functions)
   - `README.md` (basic documentation)

3. **Verify Environment**
   - Test UV installation
   - Confirm Python 3.13+ is available
   - Create and test basic "Hello World" entry point

### Deliverable: 
Empty project structure with working entry point that can be executed via UV.

---

## Phase 2: Data Model Implementation (Est. 45 minutes)

### Tasks:

1. **Build Task Class (`models.py`)**
   - Define Task dataclass/class with attributes:
     - `id: int`
     - `title: str`
     - `description: str`
     - `is_complete: bool`
     - `created_at: datetime`
   - Add `__str__` method for readable display
   - Add `__repr__` method for debugging
   - Include validation logic (title length, etc.)

2. **Create Storage Manager (`storage.py`)**
   - Implement `TaskStorage` class with:
     - Private dictionary for task storage: `_tasks: dict[int, Task]`
     - ID counter: `_next_id: int`
   - Implement methods:
     - `add_task(title, description) -> Task`
     - `get_task(task_id) -> Task | None`
     - `get_all_tasks() -> list[Task]`
     - `update_task(task_id, title, description) -> Task | None`
     - `delete_task(task_id) -> bool`
     - `toggle_complete(task_id) -> Task | None`

3. **Add Utility Functions (`utils.py`)**
   - Input validation functions
   - Date formatting helpers
   - String truncation for display
   - Status indicator formatter (✓/✗)

### Deliverable:
Complete data layer with Task model and TaskStorage that can be tested independently.

### Testing Checkpoint:
Create simple test script to verify:
- Task creation with all fields
- Storage add/retrieve operations
- ID generation works correctly

---

## Phase 3: CLI Interface - Basic Structure (Est. 45 minutes)

### Tasks:

1. **Build Menu System (`cli.py`)**
   - Create `CLI` class
   - Implement `display_menu()` method
   - Implement `get_user_choice() -> int` method with validation
   - Create main loop structure: `run()`

2. **Implement Menu Navigation**
   - Handle menu choice input
   - Route to appropriate feature handlers
   - Implement exit functionality
   - Add clear screen/formatting utilities

3. **Create Input Helper Methods**
   - `get_string_input(prompt, required=True, max_length=None) -> str`
   - `get_task_id_input(prompt) -> int`
   - `confirm_action(message) -> bool`

### Deliverable:
Working menu system that displays options and handles navigation (even if features aren't implemented yet).

### Testing Checkpoint:
- Menu displays correctly
- User can select options
- Invalid inputs are handled gracefully
- Exit option works

---

## Phase 4: Feature Implementation - Create & Read (Est. 1 hour)

### Tasks:

1. **Implement Add Task Feature**
   - Create `add_task_flow()` method in CLI
   - Prompt for title (required)
   - Prompt for description (optional)
   - Call storage.add_task()
   - Display success message with task ID
   - Handle validation errors

2. **Implement View Tasks Feature**
   - Create `view_tasks_flow()` method in CLI
   - Retrieve all tasks from storage
   - Format task display with:
     - ID, status indicator, title
     - Description (truncated if needed)
     - Creation date
   - Handle empty task list scenario
   - Add visual separators for readability

3. **Enhance Display Formatting**
   - Create formatted output templates
   - Add borders/dividers
   - Implement color coding (optional, using basic ANSI)
   - Table-like alignment

### Deliverable:
Users can add tasks and view the complete list with proper formatting.

### Testing Checkpoint:
- Add multiple tasks with various titles/descriptions
- View empty list (shows appropriate message)
- View populated list (displays correctly)
- Long titles/descriptions are handled properly

---

## Phase 5: Feature Implementation - Update & Delete (Est. 1 hour)

### Tasks:

1. **Implement Update Task Feature**
   - Create `update_task_flow()` method in CLI
   - Prompt for task ID
   - Display current task details
   - Prompt for new title (optional - keep current if empty)
   - Prompt for new description (optional)
   - Call storage.update_task()
   - Display updated task confirmation
   - Handle non-existent ID error

2. **Implement Delete Task Feature**
   - Create `delete_task_flow()` method in CLI
   - Prompt for task ID
   - Display task to be deleted
   - Request confirmation
   - Call storage.delete_task()
   - Display deletion confirmation
   - Handle non-existent ID error

3. **Add Error Handling**
   - Wrap operations in try-except blocks
   - Display user-friendly error messages
   - Prevent application crashes
   - Allow user to retry or return to menu

### Deliverable:
Users can update and delete tasks with proper confirmation and error handling.

### Testing Checkpoint:
- Update existing task (title only, description only, both)
- Update non-existent task ID (error handled)
- Delete task with confirmation
- Cancel deletion
- Delete non-existent task ID (error handled)

---

## Phase 6: Feature Implementation - Status Toggle (Est. 30 minutes)

### Tasks:

1. **Implement Mark Complete/Incomplete Feature**
   - Create `toggle_task_status_flow()` method in CLI
   - Prompt for task ID
   - Display current task with status
   - Call storage.toggle_complete()
   - Display new status clearly
   - Handle non-existent ID error

2. **Enhance Status Display**
   - Update view to clearly show complete vs incomplete
   - Consider visual indicators (✓, ✗, [ ], [X])
   - Show status change in confirmation messages

### Deliverable:
Users can toggle task completion status with clear visual feedback.

### Testing Checkpoint:
- Mark incomplete task as complete
- Mark complete task as incomplete
- Status persists when viewing all tasks
- Toggle non-existent task (error handled)

---

## Phase 7: Polish & Integration (Est. 1 hour)

### Tasks:

1. **Wire Everything Together (`main.py`)**
   - Import necessary modules
   - Initialize TaskStorage instance
   - Initialize CLI with storage
   - Add entry point: `if __name__ == "__main__":`
   - Test full application flow

2. **Improve User Experience**
   - Add welcome message on startup
   - Add "Press Enter to continue..." prompts
   - Improve spacing and readability
   - Add operation success/failure feedback
   - Standardize message formatting

3. **Input Validation Refinement**
   - Ensure all inputs are validated
   - Add helpful hints in prompts
   - Show example inputs where helpful
   - Validate integer inputs for menu and IDs

4. **Error Message Improvements**
   - Make error messages specific and actionable
   - Provide guidance on how to fix errors
   - Consistent error message formatting

### Deliverable:
Polished, fully integrated application with excellent UX.

### Testing Checkpoint:
- Complete end-to-end workflow (add → view → update → toggle → delete)
- Test all error scenarios
- Verify input validation on all prompts
- Check message clarity and consistency

---

## Phase 8: Documentation & Final Testing (Est. 45 minutes)

### Tasks:

1. **Write README.md**
   - Project description
   - Features list
   - Requirements (Python 3.13+, UV)
   - Installation instructions
   - Usage instructions with examples
   - Project structure explanation

2. **Code Documentation**
   - Add/verify docstrings for all classes
   - Add/verify docstrings for all methods
   - Add inline comments for complex logic
   - Ensure type hints are present

3. **Comprehensive Testing**
   - Test every feature multiple times
   - Test edge cases:
     - Very long titles/descriptions
     - Special characters in input
     - Rapid consecutive operations
     - All error paths
   - Verify no crashes occur
   - Test on fresh installation

4. **Code Cleanup**
   - Remove debug print statements
   - Remove commented-out code
   - Ensure consistent formatting (PEP 8)
   - Check for unused imports
   - Verify no hardcoded values

### Deliverable:
Production-ready application with complete documentation.

### Final Checklist:
- [ ] All 5 features work correctly
- [ ] No crashes on any input
- [ ] Error messages are helpful
- [ ] Code is clean and documented
- [ ] README is complete and accurate
- [ ] Application can be installed via UV
- [ ] PEP 8 compliant

---

## Recommended Development Order

1. **Start with foundation** → Don't skip project setup
2. **Build data layer first** → Models and storage before UI
3. **Test as you go** → Verify each component works independently
4. **Implement features incrementally** → One complete feature at a time
5. **Polish at the end** → Don't over-optimize early

## Time Estimate

- **Total Development Time**: 5-6 hours
- **Testing Time**: 1 hour
- **Documentation**: 45 minutes
- **Buffer**: 1 hour
- **Grand Total**: 7-8 hours

## Success Metrics

Your development is successful when:
1. Every phase deliverable is achieved before moving forward
2. Each testing checkpoint passes completely
3. Final checklist is 100% complete
4. Application runs without errors in a clean environment
5. Another developer can understand and extend your code

## Risk Mitigation

- **Risk**: UV setup issues → **Mitigation**: Test UV early in Phase 1
- **Risk**: Scope creep → **Mitigation**: Stick strictly to 5 core features
- **Risk**: Over-engineering → **Mitigation**: Remember this is basic level
- **Risk**: Poor UX → **Mitigation**: Test with fresh eyes in Phase 7

---

## Response snapshot

I have created the development plan for the "Todo In-Memory Python Console App" feature.

**Branch:** `1-todo-console-app`
**Plan File:** `specs/1-todo-console-app/plan.md`

The planning phase is complete. The following artifacts have been generated:
- `specs/1-todo-console-app/plan.md`
- `specs/1-todo-console-app/research.md`
- `specs/1-todo-console-app/data-model.md`
- `specs/1-todo-console-app/quickstart.md`

The project is now ready for the task breakdown phase. You can proceed with `/sp.tasks`.

## Outcome

- ✅ Impact: High. Created a detailed development plan.
- 🧪 Tests: None.
- 📁 Files: 4 files created.
- 🔁 Next prompts: /sp.tasks
- 🧠 Reflection: The user provided a very detailed plan, which made this step easy. The `bash` script failures are a recurring issue that needs to be addressed.

## Evaluation notes (flywheel)

- Failure modes observed: Shell command failed.
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): n/a
