import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime

from task import Task
from storage import TaskStorage


class TaskTrackerGUI(tk.Tk):
    """Create the graphical interface for the task tracker."""

    def __init__(self) -> None:
        """Set up the task tracker window."""
        super().__init__()

        self.title("Student Task Tracker")
        self.geometry("750x500")

        self.storage = TaskStorage()
        self.tasks: list[Task] = []

        self.create_widgets()
        self.load_saved_tasks()

    def create_widgets(self) -> None:
        """Create the labels, inputs, buttons, and task table."""
        tk.Label(self, text="Student Task Tracker", font=("Arial", 20)).grid(
            row=0, column=0, columnspan=4, pady=15
        )

        tk.Label(self, text="Task Name:").grid(
            row=1, column=0, padx=10, pady=5, sticky="e"
        )
        self.task_name_entry = tk.Entry(self, width=25)
        self.task_name_entry.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(self, text="Course:").grid(
            row=2, column=0, padx=10, pady=5, sticky="e"
        )
        self.course_entry = tk.Entry(self, width=25)
        self.course_entry.grid(row=2, column=1, padx=10, pady=5)

        tk.Label(self, text="Due Date (MM/DD/YYYY):").grid(
            row=3, column=0, padx=10, pady=5, sticky="e"
        )
        self.due_date_entry = tk.Entry(self, width=25)
        self.due_date_entry.grid(row=3, column=1, padx=10, pady=5)

        tk.Label(self, text="Priority:").grid(
            row=4, column=0, padx=10, pady=5, sticky="e"
        )

        self.priority_box = ttk.Combobox(
            self,
            values=["Low", "Medium", "High"],
            state="readonly",
            width=22,
        )
        self.priority_box.grid(row=4, column=1, padx=10, pady=5)
        self.priority_box.set("Medium")

        tk.Button(self, text="Add Task", command=self.add_task).grid(
            row=5, column=0, padx=5, pady=15
        )

        tk.Button(self, text="Clear", command=self.clear_inputs).grid(
            row=5, column=1, padx=5, pady=15
        )

        tk.Button(self, text="Mark Complete", command=self.mark_complete).grid(
            row=5, column=2, padx=5, pady=15
        )

        tk.Button(self, text="Delete Task", command=self.delete_task).grid(
            row=5, column=3, padx=5, pady=15
        )

        columns = ("Task", "Course", "Due Date", "Priority", "Status")

        self.task_table = ttk.Treeview(
            self,
            columns=columns,
            show="headings",
            height=12,
        )

        for column in columns:
            self.task_table.heading(column, text=column)
            self.task_table.column(column, width=130)

        self.task_table.grid(
            row=6,
            column=0,
            columnspan=4,
            padx=15,
            pady=10,
        )

    # AI-assisted section
    def add_task(self) -> None:
        """Validate input and add a new task."""
        task_name = self.task_name_entry.get().strip()
        course = self.course_entry.get().strip()
        due_date = self.due_date_entry.get().strip()
        priority = self.priority_box.get()

        if task_name == "" or course == "" or due_date == "":
            messagebox.showwarning(
                "Invalid Input",
                "Please complete all fields.",
            )
            return

        try:
            datetime.strptime(due_date, "%m/%d/%Y")
        except ValueError:
            messagebox.showwarning(
                "Invalid Date",
                "Enter the date as MM/DD/YYYY.",
            )
            return

        new_task = Task(
            task_name,
            course,
            due_date,
            priority,
        )

        self.tasks.append(new_task)

        try:
            self.storage.save_tasks(self.tasks)
            self.refresh_table()
            self.clear_inputs()
        except OSError as error:
            messagebox.showerror("File Error", str(error))

    def clear_inputs(self) -> None:
        """Clear the task input fields."""
        self.task_name_entry.delete(0, tk.END)
        self.course_entry.delete(0, tk.END)
        self.due_date_entry.delete(0, tk.END)
        self.priority_box.set("Medium")

    # AI-assisted section
    def delete_task(self) -> None:
        """Delete the selected task."""
        selected = self.task_table.selection()

        if not selected:
            messagebox.showwarning(
                "No Task Selected",
                "Please select a task to delete.",
            )
            return

        task_index = int(selected[0])
        self.tasks.pop(task_index)

        try:
            self.storage.save_tasks(self.tasks)
            self.refresh_table()
        except OSError as error:
            messagebox.showerror("File Error", str(error))

    # AI-assisted section
    def mark_complete(self) -> None:
        """Mark the selected task as completed."""
        selected = self.task_table.selection()

        if not selected:
            messagebox.showwarning(
                "No Task Selected",
                "Please select a task.",
            )
            return

        task_index = int(selected[0])
        self.tasks[task_index].mark_complete()

        try:
            self.storage.save_tasks(self.tasks)
            self.refresh_table()
        except OSError as error:
            messagebox.showerror("File Error", str(error))

    # AI-assisted section
    def refresh_table(self) -> None:
        """Refresh the table using the current task list."""
        for item in self.task_table.get_children():
            self.task_table.delete(item)

        for index, task in enumerate(self.tasks):
            self.task_table.insert(
                "",
                tk.END,
                iid=str(index),
                values=task.to_list(),
            )

    # AI-assisted section
    def load_saved_tasks(self) -> None:
        """Load saved tasks when the application starts."""
        try:
            self.tasks = self.storage.load_tasks()
            self.refresh_table()
        except (OSError, KeyError) as error:
            messagebox.showerror("File Error", str(error))