from typing import Optional
from .storage import TaskStorage
from . import utils

class CLI:
    """The command-line interface for the to-do application."""

    def __init__(self, task_storage: TaskStorage):
        """
        Initializes the CLI.

        Args:
            task_storage: The storage manager for tasks.
        """
        self._task_storage = task_storage
        self._is_running = False

    def display_menu(self):
        """Displays the main menu."""
        print("\n=== TODO APPLICATION ===")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")

    def get_user_choice(self) -> int:
        """
        Gets the user's menu choice.

        Returns:
            The user's menu choice as an integer.
        """
        while True:
            try:
                choice = int(input("Enter choice: "))
                if 1 <= choice <= 6:
                    return choice
                else:
                    print("Invalid choice. Please enter a number between 1 and 6.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    def run(self):
        """Runs the main application loop."""
        self._is_running = True
        print("Welcome to the To-Do Application!")
        while self._is_running:
            self.display_menu()
            choice = self.get_user_choice()
            self._handle_choice(choice)

    def _handle_choice(self, choice: int):
        """
        Handles the user's menu choice.

        Args:
            choice: The user's menu choice.
        """
        if choice == 1:
            self.add_task_flow()
        elif choice == 2:
            self.view_tasks_flow()
        elif choice == 3:
            self.update_task_flow()
        elif choice == 4:
            self.delete_task_flow()
        elif choice == 5:
            self.toggle_task_status_flow()
        elif choice == 6:
            self._is_running = False
            print("Exiting...")
        
        if self._is_running:
            input("\nPress Enter to continue...")


    def add_task_flow(self):
        """Handles the flow for adding a new task."""
        print("\n--- Add Task ---")
        title = self.get_string_input("Enter title: ", max_length=100)
        description = self.get_string_input(
            "Enter description (optional): ", required=False, max_length=500
        )
        try:
            task = self._task_storage.add_task(title, description)
            print(f"Task '{task.title}' added with ID {task.id}.")
        except ValueError as e:
            print(f"Error: {e}")

    def view_tasks_flow(self):
        """Handles the flow for viewing all tasks."""
        print("\n--- View All Tasks ---")
        tasks = self._task_storage.get_all_tasks()
        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                status = utils.get_status_indicator(task.is_complete)
                created_date = utils.format_date(task.created_at)
                desc = utils.truncate_string(task.description, 40)
                print(
                    f"ID: {task.id} | [{status}] {task.title}\n"
                    f"  Description: {desc}\n"
                    f"  Created: {created_date}"
                )
                print("-" * 20)

    def update_task_flow(self):
        """Handles the flow for updating a task."""
        print("\n--- Update Task ---")
        task_id = self.get_task_id_input("Enter task ID to update: ")
        task = self._task_storage.get_task(task_id)
        if not task:
            print("Task not found.")
            return

        print(f"Updating task: {task.title}")
        new_title = self.get_string_input(
            f"Enter new title (or press Enter to keep '{task.title}'): ",
            required=False,
            max_length=100,
        )
        new_description = self.get_string_input(
            f"Enter new description (or press Enter to keep '{task.description}'): ",
            required=False,
            max_length=500,
        )

        updated_task = self._task_storage.update_task(
            task_id,
            title=new_title if new_title else task.title,
            description=new_description if new_description is not None else task.description,
        )
        if updated_task:
            print(f"Task {updated_task.id} updated successfully.")

    def delete_task_flow(self):
        """Handles the flow for deleting a task."""
        print("\n--- Delete Task ---")
        task_id = self.get_task_id_input("Enter task ID to delete: ")
        task = self._task_storage.get_task(task_id)
        if not task:
            print("Task not found.")
            return

        print(f"Deleting task: {task.title}")
        if self.confirm_action("Are you sure you want to delete this task?"):
            if self._task_storage.delete_task(task_id):
                print("Task deleted successfully.")
            else:
                print("Error: Task could not be deleted.")
        else:
            print("Deletion cancelled.")

    def toggle_task_status_flow(self):
        """Handles the flow for toggling a task's status."""
        print("\n--- Toggle Task Status ---")
        task_id = self.get_task_id_input("Enter task ID to toggle status: ")
        task = self._task_storage.toggle_complete(task_id)
        if not task:
            print("Task not found.")
            return

        new_status = "complete" if task.is_complete else "incomplete"
        print(f"Task '{task.title}' marked as {new_status}.")

    def get_string_input(
        self,
        prompt: str, 
        required: bool = True, 
        max_length: Optional[int] = None
    ) -> str:
        """
        Gets a string input from the user.

        Args:
            prompt: The prompt to display to the user.
            required: Whether the input is required.
            max_length: The maximum length of the input.

        Returns:
            The user's input.
        """
        while True:
            value = input(prompt).strip()
            if required and not value:
                print("Input cannot be empty.")
                continue
            if max_length and len(value) > max_length:
                print(f"Input cannot be longer than {max_length} characters.")
                continue
            return value

    def get_task_id_input(self, prompt: str) -> int:
        """
        Gets a task ID input from the user.

        Args:
            prompt: The prompt to display to the user.

        Returns:
            The user's input as an integer.
        """
        while True:
            try:
                return int(self.get_string_input(prompt))
            except ValueError:
                print("Invalid input. Please enter a number.")

    def confirm_action(self, message: str) -> bool:
        """
        Asks the user to confirm an action.

        Args:
            message: The message to display to the user.

        Returns:
            True if the user confirms, otherwise False.
        """
        return self.get_string_input(f"{message} (y/n): ").lower() == "y"