import csv
import os

from task import Task


class TaskStorage:
    """Save and load tasks using a CSV file."""

    def __init__(self, file_name: str = "tasks.csv") -> None:
        """Create storage using the selected file name."""
        self.file_name = file_name

    # AI-assisted section
    def save_tasks(self, tasks: list[Task]) -> None:
        """Save all tasks to the CSV file."""
        with open(self.file_name, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(
                ["Task Name", "Course", "Due Date", "Priority", "Status"]
            )

            for task in tasks:
                writer.writerow(task.to_list())

    # AI-assisted section
    def load_tasks(self) -> list[Task]:
        """Load tasks from the CSV file."""
        tasks = []

        if not os.path.exists(self.file_name):
            return tasks

        with open(self.file_name, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                task = Task(
                    row["Task Name"],
                    row["Course"],
                    row["Due Date"],
                    row["Priority"],
                    row["Status"],
                )
                tasks.append(task)

        return tasks