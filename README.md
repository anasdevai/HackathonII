<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.13+"/>
  <img src="https://img.shields.io/badge/UV-Package%20Manager-7C3AED?style=for-the-badge&logo=uv&logoColor=white" alt="UV"/>
  <img src="https://img.shields.io/badge/Gemini-CLI-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Gemini CLI"/>
  <img src="https://img.shields.io/badge/SpecKit-Plus-FF6B6B?style=for-the-badge" alt="SpecKit Plus"/>
</p>

<h1 align="center">📝 Todo CLI with SpecKit Plus & Gemini CLI</h1>

<p align="center">
  <strong>A demonstration of AI-assisted Spec-Driven Development (SDD)</strong>
</p>

<p align="center">
  <em>Built for Hackathon 2025 — Showcasing how modern AI tools can accelerate software development through structured specifications</em>
</p>

---

## ✨ What is This Project?

This repository demonstrates a complete **Spec-Driven Development (SDD)** workflow using **SpecKit Plus** and **Gemini CLI** to build a fully functional **Todo CLI Application** in Python.

Instead of writing code from scratch, this project showcases how an AI agent can:

1. 📋 **Create detailed specifications** from high-level requirements
2. 🏗️ **Design architecture** with proper separation of concerns
3. 📝 **Generate implementation tasks** with acceptance criteria
4. 💻 **Write production-ready code** following best practices
5. ✅ **Validate the implementation** against the spec

---

## 🚀 The Todo Application

### Features

| Feature | Description |
|---------|-------------|
| ➕ **Add Task** | Create new tasks with title and optional description |
| 📋 **View Tasks** | Display all tasks with status indicators (✓/✗) |
| ✏️ **Update Task** | Modify existing task title or description |
| 🗑️ **Delete Task** | Remove tasks by ID with confirmation |
| 🔄 **Toggle Status** | Mark tasks as complete or incomplete |

### Quick Demo

```
=== TODO APPLICATION ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit
Enter choice: 1

Enter task title: Learn SpecKit Plus
Enter task description (optional): Master AI-assisted development

✓ Task created successfully! ID: 1
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.13+** | Core application language |
| **UV** | Modern Python package management |
| **SpecKit Plus** | Spec-driven development framework |
| **Gemini CLI** | AI-powered code generation |
| **In-Memory Storage** | Simple dictionary-based task storage |

---

## 📁 Project Structure

```
📦 Todo-CLI-using-with-SpecKit-Plus-Gemini-CLI
├── 📂 .gemini/           # Gemini CLI configuration
├── 📂 .specify/          # SpecKit Plus templates & scripts
│   ├── memory/           # Project constitution
│   └── templates/        # Spec, plan, and task templates
├── 📂 specs/             # Feature specifications
│   └── 1-todo-console-app/
│       ├── spec.md       # Detailed feature spec
│       ├── plan.md       # Architecture & implementation plan
│       └── tasks.md      # Breakdown of implementation tasks
├── 📂 history/           # Prompt history records (PHRs)
│   └── prompts/          # AI conversation logs
├── 📂 todo-app/          # The actual application
│   ├── src/todo_app/
│   │   ├── main.py       # Entry point
│   │   ├── models.py     # Task data model
│   │   ├── storage.py    # In-memory task storage
│   │   ├── cli.py        # Command-line interface
│   │   └── utils.py      # Helper utilities
│   └── pyproject.toml    # UV project configuration
├── GEMINI.md             # AI agent instructions
└── README.md             # You are here! 👋
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.13+** installed on your system
- **UV** package manager ([Install UV](https://github.com/astral-sh/uv))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/huzaifa11002/Todo-CLI-using-with-SpecKit-Plus-Gemini-CLI.git
   cd Todo-CLI-using-with-SpecKit-Plus-Gemini-CLI
   ```

2. **Navigate to the todo-app directory**
   ```bash
   cd todo-app
   ```

3. **Create virtual environment with UV**
   ```bash
   uv venv
   ```

4. **Run the application**
   ```bash
   uv run python src/todo_app/main.py
   ```

---

## 📖 Understanding SpecKit Plus Workflow

This project follows the **SpecKit Plus** methodology, which emphasizes:

### 1️⃣ Constitution (``.specify/memory/constitution.md``)
Defines core principles, technical requirements, and quality standards that guide all development.

### 2️⃣ Specification (``specs/<feature>/spec.md``)
Detailed feature requirements including:
- Functional specifications
- Data models
- User interface design
- Error handling rules
- Success criteria

### 3️⃣ Planning (``specs/<feature>/plan.md``)
Architecture decisions and implementation strategy:
- Component breakdown
- File organization
- Technical approach

### 4️⃣ Tasks (``specs/<feature>/tasks.md``)
Granular implementation tasks with:
- Acceptance criteria
- Test cases
- Dependencies

### 5️⃣ History (``history/prompts/``)
Complete record of AI interactions preserving:
- Original prompts
- Agent responses
- Decision rationale

---

## 🤖 Gemini CLI Integration

This project leverages **Gemini CLI** as the AI backbone for code generation. The ``GEMINI.md`` file configures the agent with:

- Project-specific rules and constraints
- Development guidelines (PHR creation, ADR suggestions)
- Quality standards and code conventions
- Execution workflows

---

## 📊 Project Metrics

| Metric | Value |
|--------|-------|
| **Lines of Application Code** | ~400 |
| **Spec Documents** | 6 files |
| **Features Implemented** | 5 core features |
| **Time to Develop** | AI-assisted in minutes |
| **Code Coverage** | Full CRUD operations |

---

## 🎯 Key Highlights

- ✅ **100% AI-Assisted Development** — Every line of code traced back to specs
- ✅ **Full Documentation** — Specs, plans, and tasks all documented
- ✅ **Clean Architecture** — Proper separation of concerns (MVC pattern)
- ✅ **Input Validation** — Comprehensive error handling
- ✅ **PEP 8 Compliant** — Following Python style guidelines
- ✅ **Type Hints** — Full type annotation coverage

---

## 🧪 Running the Application

```bash
# From the todo-app directory
uv run python src/todo_app/main.py
```

### Sample Workflow

```
=== TODO APPLICATION ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit

Enter choice: 1
Enter task title: Complete hackathon project
Enter task description (optional): Build Todo CLI with SpecKit Plus

✓ Task created successfully! ID: 1

Enter choice: 2

=== YOUR TASKS ===
ID: 1 | [✗] Complete hackathon project
     Description: Build Todo CLI with SpecKit Plus
     Created: 2025-01-02 23:30:00

Enter choice: 5
Enter task ID to toggle: 1

✓ Task 1 marked as complete!

Enter choice: 2

=== YOUR TASKS ===
ID: 1 | [✓] Complete hackathon project
     Description: Build Todo CLI with SpecKit Plus
     Created: 2025-01-02 23:30:00
```

---

## 📜 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🙏 Acknowledgments

- **SpecKit Plus** — For the spec-driven development methodology
- **Gemini CLI** — For AI-powered code generation
- **UV** — For modern Python package management
- **Hackathon 2025** — For the opportunity to showcase this workflow

---

<p align="center">
  <strong>Built with 💜 using AI-Assisted Development</strong>
</p>

<p align="center">
  <em>Demonstrating the future of software development — where specifications drive implementation</em>
</p>
