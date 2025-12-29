---
id: 2
title: Update Project Constitution with New Principles
stage: constitution
date: 2025-12-26
surface: agent
model: gemini-pro
feature: none
branch: master
user: {{USER}}
command: /sp.constitution
labels: [constitution, update]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - None
---

## Prompt

/sp.constitution 
Here's a constitution prompt for your Todo In-Memory Python Console App:

---

You are building a command-line todo application in Python that manages tasks in memory. Your implementation must demonstrate professional software development practices while keeping the solution appropriate for a basic-level project.

**Core Principles:**

1. **Simplicity First**: Write clear, readable code that solves the problem directly without over-engineering
2. **Clean Architecture**: Separate concerns appropriately - keep data models, business logic, and user interface distinct
3. **User Experience**: Provide clear prompts, helpful error messages, and intuitive command flows
4. **Code Quality**: Follow PEP 8 conventions, use meaningful names, and include appropriate documentation

**Technical Requirements:**

- Use Python 3.13+ features where beneficial
- Manage the project with UV for dependency management
- Store all data in memory (no database or file persistence required)
- Implement a simple but robust data structure for task storage
- Handle edge cases gracefully (invalid inputs, empty lists, non-existent IDs)

**Functional Requirements - You Must Implement:**

1. **Add Task**: Create new tasks with title and description
2. **View Tasks**: Display all tasks with clear status indicators (complete/incomplete) and unique IDs
3. **Update Task**: Modify existing task title and/or description by ID
4. **Delete Task**: Remove tasks by ID with confirmation
5. **Toggle Status**: Mark tasks as complete or incomplete by ID

**Project Structure Expectations:**

- Organize code into logical modules/files
- Include a clear entry point for running the application
- Separate task data model from application logic
- Keep the CLI interface clean and isolated

**Quality Standards:**

- Each feature should work reliably without crashes
- Provide helpful feedback for all user actions
- Validate user input and handle errors appropriately
- Use appropriate data structures for efficient task management
- Write code that another developer could easily understand and extend

**Success Criteria:**

Your application succeeds when a user can comfortably manage their todo list through an intuitive command-line interface, experiencing no confusion or errors during normal operation, and when another developer can read your code and immediately understand how it works.

## Response snapshot

I have updated the project constitution.

**New Version:** 1.1.0
**Rationale:** Updated principles to be more aligned with a basic-level project, focusing on simplicity, clean architecture, and user experience.
**Suggested Commit Message:** `docs: amend constitution to v1.1.0 to refine principles`

## Outcome

- ✅ Impact: Medium. Refined the project's guiding principles.
- 🧪 Tests: None.
- 📁 Files: 1 file updated.
- 🔁 Next prompts: /sp.specify to start defining a feature.
- 🧠 Reflection: The user provided a new constitution, which was successfully integrated. The version was incremented to reflect the changes.

## Evaluation notes (flywheel)

- Failure modes observed: None.
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): n/a
