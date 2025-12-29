from todo_app.storage import TaskStorage
from todo_app.cli import CLI

def main():
    """The main entry point for the application."""
    storage = TaskStorage()
    cli = CLI(storage)
    cli.run()

if __name__ == "__main__":
    main()
