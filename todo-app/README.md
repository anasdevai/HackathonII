# Todo In-Memory Python Console Application

A simple command-line todo application built in Python.

## Features

- Add tasks with a title and description.
- View all tasks with their status.
- Update existing tasks.
- Delete tasks by their ID.
- Mark tasks as complete or incomplete.

## Requirements

- Python 3.13+
- UV

## Installation

1.  Clone the repository:
    ```bash
    git clone <repository-url>
    cd todo-app
    ```

2.  Create a virtual environment and install dependencies:
    ```bash
    uv venv
    ```
    *(Note: This project has no external dependencies)*

## Usage

To run the application, execute the `main.py` script from the root of the `todo-app` directory:

```bash
uv run python src/todo_app/main.py
```

The application will present a menu of options:

```
=== TODO APPLICATION ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit
Enter choice:
```

Follow the on-screen prompts to manage your tasks.

## Project Structure

```
todo-app/
├── pyproject.toml
├── README.md
├── src/
│   └── todo_app/
│       ├── __init__.py
│       ├── main.py
│       ├── models.py
│       ├── storage.py
│       ├── cli.py
│       └── utils.py
└── tests/
    └── __init__.py
```