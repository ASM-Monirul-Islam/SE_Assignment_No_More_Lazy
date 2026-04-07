class TodoManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task_name):
        # A task is a dictionary: {"name": str, "completed": bool}
        if not task_name:
            return "Error: Task name cannot be empty"
        self.tasks.append({"name": task_name, "completed": False})
        return "Success"

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["completed"] = True
            return True
        return False

    def get_tasks(self, filter_type="all"):
        if filter_type == "completed":
            return [t for t in self.tasks if t["completed"]]
        elif filter_type == "pending":
            return [t for t in self.tasks if not t["completed"]]
        return self.tasks

    def clear_completed(self):
        initial_count = len(self.tasks)
        self.tasks = [t for t in self.tasks if not t["completed"]]
        return initial_count - len(self.tasks) # Returns number of removed items
    