# Quickstart for Todo In-Memory Python Console Application

This guide provides the basic steps to run the application.

## Prerequisites

- Python 3.13+
- UV package manager

## Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-name>
    ```

2.  **Create a virtual environment and install dependencies:**
    ```bash
    uv venv
    uv pip install -r requirements.txt
    ```
    *(Note: `requirements.txt` will be created during development)*

## Running the Application

To run the application, execute the `main.py` script from the root of the project:

```bash
uv run python src/todo_app/main.py
```

This will start the interactive command-line interface.

## Usage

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
