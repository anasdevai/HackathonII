<!--
Sync Impact Report:
- Version change: 1.0.0 -> 1.1.0
- List of modified principles: All principles have been updated.
- Added sections: Functional Requirements, Project Structure Expectations, Success Criteria
- Removed sections: Success and Boundaries
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md
  - ✅ .specify/templates/spec-template.md
  - ✅ .specify/templates/tasks-template.md
- Follow-up TODOs: None
-->
# Todo Application Constitution

## Core Principles

### I. Simplicity First
Write clear, readable code that solves the problem directly without over-engineering.

### II. Clean Architecture
Separate concerns appropriately - keep data models, business logic, and user interface distinct.

### III. User Experience
Provide clear prompts, helpful error messages, and intuitive command flows.

### IV. Code Quality
Follow PEP 8 conventions, use meaningful names, and include appropriate documentation.

## Technical Requirements

- Use Python 3.13+ features where beneficial
- Manage the project with UV for dependency management
- Store all data in memory (no database or file persistence required)
- Implement a simple but robust data structure for task storage
- Handle edge cases gracefully (invalid inputs, empty lists, non-existent IDs)

## Functional Requirements

1.  **Add Task**: Create new tasks with title and description
2.  **View Tasks**: Display all tasks with clear status indicators (complete/incomplete) and unique IDs
3.  **Update Task**: Modify existing task title and/or description by ID
4.  **Delete Task**: Remove tasks by ID with confirmation
5.  **Toggle Status**: Mark tasks as complete or incomplete by ID

## Project Structure Expectations

- Organize code into logical modules/files
- Include a clear entry point for running the application
- Separate task data model from application logic
- Keep the CLI interface clean and isolated

## Quality Standards

- Each feature should work reliably without crashes
- Provide helpful feedback for all user actions
- Validate user input and handle errors appropriately
- Use appropriate data structures for efficient task management
- Write code that another developer could easily understand and extend

## Success Criteria

Your application succeeds when a user can comfortably manage their todo list through an intuitive command-line interface, experiencing no confusion or errors during normal operation, and when another developer can read your code and immediately understand how it works.

## Governance

The constitution may be amended only when fundamental project direction changes, new principles emerge from experience, tool constraints change, or scope expands significantly beyond basic features. All amendments require documentation with rationale and date.

**Version**: 1.1.0 | **Ratified**: 2025-12-26 | **Last Amended**: 2025-12-26
