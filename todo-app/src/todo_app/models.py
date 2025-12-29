import datetime

class Task:
    """Represents a single task in the to-do list."""

    def __init__(self, id: int, title: str, description: str = ""):
        """
        Initializes a new Task.

        Args:
            id: The unique identifier for the task.
            title: The title of the task.
            description: A description of the task.
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty.")
        if len(title) > 100:
            raise ValueError("Title cannot be longer than 100 characters.")
        if len(description) > 500:
            raise ValueError("Description cannot be longer than 500 characters.")

        self.id = id
        self.title = title
        self.description = description
        self.is_complete = False
        self.created_at = datetime.datetime.now()

    def __str__(self) -> str:
        """Returns a user-friendly string representation of the task."""
        status = "✓" if self.is_complete else "✗"
        return f"[{status}] {self.title}"

    def __repr__(self) -> str:
        """Returns a developer-friendly string representation of the task."""
        return (
            f"Task(id={self.id}, title='{self.title}', "
            f"is_complete={self.is_complete})"
        )
