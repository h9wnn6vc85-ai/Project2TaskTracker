class Task:
    """Store information about one student task."""

    def __init__(
        self,
        task_name: str,
        course: str,
        due_date: str,
        priority: str,
        status: str = "Pending",
    ) -> None:
        """Create a new task."""
        self.task_name = task_name
        self.course = course
        self.due_date = due_date
        self.priority = priority
        self.status = status

    def mark_complete(self) -> None:
        """Mark the task as completed."""
        self.status = "Completed"

    def to_list(self) -> list[str]:
        """Return task information as a list."""
        return [
            self.task_name,
            self.course,
            self.due_date,
            self.priority,
            self.status,
        ]