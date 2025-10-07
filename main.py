from task_manager import TaskManager

def main():
    tm = TaskManager()
    tm.load_from_file()

    while True:
        print("\n=== TaskForge: Console Task Manager ===")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Mark as Complete")
        print("5. Delete Task")
        print("6. Filter Tasks")
        print("7. Save & Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Enter title: ")
            priority = input("Priority (Low/Medium/High): ")
            due_date = input("Due date (YYYY-MM-DD): ")
            tm.add_task(title, priority, due_date)
        elif choice == "2":
            tm.view_tasks()
        elif choice == "3":
            task_id = input("Enter task ID prefix: ")
            tm.update_task(task_id)
        elif choice == "4":
            task_id = input("Enter task ID prefix: ")
            tm.mark_complete(task_id)
        elif choice == "5":
            task_id = input("Enter task ID prefix: ")
            tm.delete_task(task_id)
        elif choice == "6":
            by = input("Filter by (status/due_date): ")
            tm.filter_tasks(by)
        elif choice == "7":
            tm.save_to_file()
            print("👋 Exiting... Have a productive day!")
            break
        else:
            print("❌ Invalid choice!")

if __name__ == "__main__":
    main()
