from gui import TaskTrackerGUI


def main() -> None:
    """Start the student task tracker."""
    app = TaskTrackerGUI()
    app.mainloop()


if __name__ == "__main__":
    main()