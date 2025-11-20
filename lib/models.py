
class Task:
    def __init__(self, title):
        if not title.strip():
            raise ValueError("Task title cannot be empty.")
        self.title = title
        self.completed = False

    def complete(self):
        if self.completed:
            print(f"⚠ Task '{self.title}' is already completed.")
        else:
            self.completed = True
            print(f"✅ Task '{self.title}' completed.")


class User:
    def __init__(self, name):
        if not name.strip():
            raise ValueError("User name cannot be empty.")
        self.name = name
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)
        print(f"📌 Task '{task.title}' added to {self.name}.")

    def list_tasks(self):
        if not self.tasks:
            print(f"📭 {self.name} has no tasks.")
        for idx, task in enumerate(self.tasks, 1):
            status = "✓" if task.completed else "✗"
            print(f"{idx}. [{status}] {task.title}")
