from typing import Dict, List, Optional
from .models import Task

class TaskStorage:
    """Manages the in-memory storage of tasks."""

    def __init__(self):
        """Initializes the TaskStorage."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Adds a new task to the storage.

        Args:
            title: The title of the task.
            description: A description of the task.

        Returns:
            The newly created task.
        """
        task = Task(id=self._next_id, title=title, description=description)
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieves a task by its ID.

        Args:
            task_id: The ID of the task to retrieve.

        Returns:
            The task if found, otherwise None.
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieves all tasks.

        Returns:
            A list of all tasks.
        """
        return list(self._tasks.values())

    def update_task(
        self, task_id: int, title: Optional[str] = None, description: Optional[str] = None
    ) -> Optional[Task]:
        """
        Updates a task's title and/or description.

        Args:
            task_id: The ID of the task to update.
            title: The new title of the task.
            description: The new description of the task.

        Returns:
            The updated task if found, otherwise None.
        """
        task = self.get_task(task_id)
        if task:
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Deletes a task.

        Args:
            task_id: The ID of the task to delete.

        Returns:
            True if the task was deleted, otherwise False.
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def toggle_complete(self, task_id: int) -> Optional[Task]:
        """
        Toggles the completion status of a task.

        Args:
            task_id: The ID of the task to toggle.

        Returns:
            The updated task if found, otherwise None.
        """
        task = self.get_task(task_id)
        if task:
            task.is_complete = not task.is_complete
        return task
