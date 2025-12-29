---
id: 1
title: Create Feature Specification for Todo Console App
stage: spec
date: 2025-12-26
surface: agent
model: gemini-pro
feature: 1-todo-console-app
branch: 1-todo-console-app
user: {{USER}}
command: /sp.specify
labels: [spec, setup]
links:
  spec: specs/1-todo-console-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/1-todo-console-app/spec.md
  - specs/1-todo-console-app/checklists/requirements.md
tests:
  - None
---

## Prompt

/sp.specify
Here's a detailed specification prompt for your Todo In-Memory Python Console App: --- # Todo In-Memory Python Console Application - Technical Specification ## 1. Project Overview Build a command-line todo list management application in Python that stores tasks in memory during runtime. The application must provide a complete CRUD (Create, Read, Update, Delete) interface for managing tasks through an interactive console menu. ## 2. Technical Stack - **Language**: Python 3.13+ - **Package Manager**: UV - **Storage**: In-memory (Python data structures) - **Interface**: Command-line interface (CLI) ## 3. Functional Specifications ### 3.1 Task Data Model Each task must contain: - **ID**: Unique identifier (auto-generated, integer) - **Title**: Task name (string, required, max 100 characters) - **Description**: Detailed task information (string, optional, max 500 characters) - **Status**: Completion state (boolean: complete/incomplete, default: incomplete) - **Created At**: Timestamp of task creation (datetime, auto-generated) ### 3.2 Core Features #### Feature 1: Add Task - **Input**: Title (required), Description (optional) - **Process**: - Generate unique ID - Validate title is not empty - Set status to incomplete by default - Record creation timestamp - Store task in memory - **Output**: Confirmation message with assigned task ID - **Error Handling**: Reject empty titles, handle string length limits #### Feature 2: View All Tasks - **Input**: None (or optional filter by status) - **Process**: Retrieve all tasks from memory - **Output**: Formatted list displaying: - Task ID - Title - Description (truncated if too long) - Status indicator (✓ for complete, ✗ for incomplete) - Creation date - **Edge Cases**: Display friendly message when no tasks exist #### Feature 3: Update Task - **Input**: Task ID, new Title (optional), new Description (optional) - **Process**: - Locate task by ID - Update provided fields only - Preserve unchanged fields - Maintain original ID and creation timestamp - **Output**: Confirmation message showing updated task - **Error Handling**: Handle invalid ID, validate new inputs #### Feature 4: Delete Task - **Input**: Task ID - **Process**: - Locate task by ID - Remove from memory storage - **Output**: Confirmation message with deleted task details - **Error Handling**: Handle invalid/non-existent ID #### Feature 5: Mark Complete/Incomplete - **Input**: Task ID - **Process**: - Locate task by ID - Toggle status (complete ↔ incomplete) - **Output**: Confirmation message showing new status - **Error Handling**: Handle invalid ID ## 4. User Interface Specifications ### 4.1 Main Menu Display numbered menu options: ``` === TODO APPLICATION === 1. Add Task 2. View All Tasks 3. Update Task 4. Delete Task 5. Mark Task Complete/Incomplete 6. Exit Enter choice: ``` ### 4.2 Navigation Flow - Display menu after each operation completes - Clear, concise prompts for user input - Confirmation messages for all actions - Option to return to main menu or exit ### 4.3 Display Format Tasks should display in a readable format: ``` ID: 1 | [✓] Task Title Description: Task description here... Created: 2025-12-26 10:30:45 ``` ## 5. Project Structure ``` todo-app/ ├── pyproject.toml # UV configuration ├── README.md # Project documentation ├── src/ │ └── todo_app/ │ ├── __init__.py │ ├── main.py # Application entry point │ ├── models.py # Task data model │ ├── storage.py # In-memory storage management │ ├── cli.py # Command-line interface │ └── utils.py # Helper functions └── tests/ # Optional: unit tests └── __init__.py ``` ## 6. Data Structure Specifications ### 6.1 Storage Implementation - Use Python dictionary with task ID as key: `{id: Task}` - Maintain a counter for ID generation - Implement through a TaskStorage class ### 6.2 Task Class Structure ```python class Task: - id: int - title: str - description: str - is_complete: bool - created_at: datetime ``` ## 7. Input Validation Rules - **Task ID**: Must be positive integer, must exist in storage - **Title**: 1-100 characters, cannot be empty or whitespace only - **Description**: 0-500 characters - **Menu Choice**: Must be 1-6 (valid menu option) ## 8. Error Handling Requirements - Invalid menu selections → Re-prompt with error message - Non-existent task ID → "Task not found" message - Invalid input types → Clear error message and re-prompt - Empty required fields → Validation error with guidance - Graceful handling of unexpected inputs ## 9. Non-Functional Requirements ### 9.1 Code Quality - Follow PEP 8 style guidelines - Use type hints for function parameters and returns - Include docstrings for classes and functions - Meaningful variable and function names - Maximum function length: 30 lines ### 9.2 Performance - Operations should execute instantly (< 100ms) for up to 1000 tasks - Efficient lookup by ID using dictionary ### 9.3 Usability - Clear, concise user prompts - Consistent formatting across all outputs - Helpful error messages that guide user correction - No unexpected application crashes ## 10. Deliverables Checklist - [ ] Working console application - [ ] All 5 features fully implemented - [ ] Clean project structure with UV setup - [ ] Input validation on all user inputs - [ ] Error handling for edge cases - [ ] README with setup and usage instructions - [ ] Code follows PEP 8 conventions - [ ] Demonstration of all features working correctly ## 11. Success Criteria The application is complete when: 1. A user can perform all CRUD operations without errors 2. Invalid inputs are handled gracefully without crashes 3. Code is organized, readable, and maintainable 4. Application runs successfully using UV 5. All edge cases are handled appropriately 6. User experience is intuitive and clear ## 12. Out of Scope - Data persistence (file/database storage) - Multi-user support - Task categories or tags - Due dates or reminders - Search or filter functionality beyond basic view - Task prioritization - Undo/Redo functionality - Export/Import features

## Response snapshot

I have created the feature specification for the "Todo In-Memory Python Console App".

**Branch:** `1-todo-console-app`
**Specification File:** `specs/1-todo-console-app/spec.md`

The specification is complete and has passed all quality checks. It is ready for the next phase.

You can now proceed with `/sp.plan` to create a technical plan for this feature.

## Outcome

- ✅ Impact: High. Created a new feature specification.
- 🧪 Tests: None.
- 📁 Files: 2 files created.
- 🔁 Next prompts: /sp.plan
- 🧠 Reflection: The user provided a very detailed specification, which made the process straightforward. The initial attempt to use the `create-new-feature.sh` script failed due to the command length, but the manual fallback worked perfectly.

## Evaluation notes (flywheel)

- Failure modes observed: Shell command failed due to length.
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): n/a
