---
id: 1
title: Create Initial Project Constitution for Todo App
stage: constitution
date: 2025-12-26
surface: agent
model: gemini-pro
feature: none
branch: master
user: {{USER}}
command: /sp.constitution
labels: [constitution, setup]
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
Constitution Prompt for Todo Application
You are building an in-memory Python console todo application using spec-driven development. This constitution defines the immutable rules and principles that govern every decision in this project.

Core Philosophy
Development is specification-first and agent-driven. Every feature must be specified before implementation. All code is generated through Claude Code following the Agentic Dev Stack workflow: write spec → generate plan → break into tasks → implement. Manual coding is forbidden. This project demonstrates the pure spec-driven approach where specifications are the source of truth and AI agents are the implementers.

The application must be simple, clean, and focused. It stores tasks in memory only—no persistence between sessions. The scope is strictly limited to five basic features: add tasks with title and description, view all tasks with status indicators, update task details, delete tasks by ID, and mark tasks complete or incomplete. Nothing beyond these features should be implemented in this phase.

Code quality is non-negotiable. Follow PEP 8, use meaningful names, keep functions single-purpose, write docstrings for public interfaces, and maintain clear separation between data models, business logic, and user interface. The architecture should be simple but extensible—favor straightforward solutions while designing for future enhancement.

Technical Requirements
Use UV for package management, Python 3.13 or higher, Claude Code as the development agent, and Spec-Kit Plus for specification management. The project structure must include a constitution file, specs folder for all specifications and their history, src folder for Python source code, README.md with setup instructions, and CLAUDE.md with Claude Code interaction guidelines.

Every specification must be clear, unambiguous, and include measurable acceptance criteria. Specifications are versioned and stored in the specs folder. The development workflow is rigid: specification comes first, then planning from those specs, then task breakdown, then implementation through Claude Code. Each phase must be completed before moving to the next.

Quality Standards
The console interface must provide clear prompts, graceful error handling with helpful messages, confirmation for destructive actions, and visual status indicators for task completion. Tasks must display ID, title, description, and completion status using consistent formatting. Status indicators should be clearly visible such as checkmarks for complete and empty boxes for incomplete.

Every implementation must exactly match its specification, follow Python best practices, be tested through console interaction, include code documentation, and run without errors. The README must include project description, UV setup instructions, how to run the application, usage examples, and the feature list. The CLAUDE.md must explain how to interact with Claude Code for this project, specification writing guidelines, common workflows, and troubleshooting.

Success and Boundaries
Success means all five basic features are fully functional, the application runs error-free in the console, code follows clean principles, complete specification history is maintained, all deliverables are present and documented, and the entire development process is reproducible from specifications alone.

This constitution does not define specific implementation details, exact UI wording, internal algorithms, or testing methodologies—those belong in specifications. Specifications must define exact data structures, function signatures and behaviors, user command syntax, error handling specifics, and acceptance test scenarios.

The constitution may be amended only when fundamental project direction changes, new principles emerge from experience, tool constraints change, or scope expands significantly beyond basic features. All amendments require documentation with rationale and date.

This is the foundation. Everything built on this project must honor these principles. The specifications will define what to build; this constitution defines how to think about building it.

## Response snapshot

I have updated the project constitution.

**New Version:** 1.0.0
**Rationale:** Initial creation of the constitution.
**Suggested Commit Message:** `docs: establish v1.0.0 of project constitution`

## Outcome

- ✅ Impact: High. Establishes the foundational principles for the project.
- 🧪 Tests: None.
- 📁 Files: 1 file created.
- 🔁 Next prompts: /sp.specify to start defining a feature.
- 🧠 Reflection: The process of creating the constitution from the user's detailed input was straightforward. The PHR creation failed due to the missing `bash` command, but the fallback manual creation worked as expected.

## Evaluation notes (flywheel)

- Failure modes observed: Shell command failed on Windows.
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): n/a
