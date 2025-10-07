import json
from datetime import datetime, timedelta
from task import Task

class TaskManager:
    def __init__(self):
        self.task_list = []

    def add_task(self, title, priority, due_date):
        task = Task(title, priority, due_date)
        self.task_list.append(task)
        print("✅ Task added successfully!")

    def view_tasks(self, tasks=None):
        tasks = tasks or self.task_list
        if not tasks:
            print("No tasks found.")
            return
        print("\nID      | Title                | Priority | Due Date     | Status")
        print("-" * 60)
        for t in tasks:
            print(t)

    def update_task(self, task_id):
        for t in self.task_list:
            if t.id.startswith(task_id):
                t.title = input(f"Enter new title [{t.title}]: ") or t.title
                t.priority = input(f"Enter new priority [{t.priority}]: ") or t.priority
                t.due_date = input(f"Enter new due date [{t.due_date}]: ") or t.due_date
                print("✅ Task updated successfully!")
                return
        print("❌ Task not found!")

    def mark_complete(self, task_id):
        for t in self.task_list:
            if t.id.startswith(task_id):
                t.status = "Completed"
                print("✅ Task marked as completed!")
                return
        print("❌ Task not found!")

    def delete_task(self, task_id):
        self.task_list = [t for t in self.task_list if not t.id.startswith(task_id)]
        print("🗑️ Task deleted (if it existed).")

    def filter_tasks(self, by):
        if by == "status":
            status = input("Enter status (Pending/Completed): ").capitalize()
            filtered = [t for t in self.task_list if t.status == status]
        elif by == "due_date":
            choice = input("Filter by (today/week): ").lower()
            today = datetime.today().date()
            if choice == "today":
                filtered = [t for t in self.task_list if t.due_date == str(today)]
            else:
                week_end = today + timedelta(days=7)
                filtered = [t for t in self.task_list if today <= datetime.strptime(t.due_date, "%Y-%m-%d").date() <= week_end]
        else:
            filtered = []
        self.view_tasks(filtered)

    def save_to_file(self, filename="tasks.json"):
        with open(filename, "w") as f:
            json.dump([t.to_dict() for t in self.task_list], f, indent=4)
        print("💾 Tasks saved successfully!")

    def load_from_file(self, filename="tasks.json"):
        try:
            with open(filename, "r") as f:
                data = json.load(f)
                self.task_list = [Task.from_dict(d) for d in data]
            print("📂 Tasks loaded successfully!")
        except FileNotFoundError:
            print("⚠️ No saved tasks found.")
