
# Cognifyz Internship - Task 3
# CRUD Task Management App

tasks = []


def add_task():
    task = input("Enter new task: ").strip()

    if task:
        tasks.append({"task": task, "status": "Pending"})
        print("Task added successfully!")
    else:
        print("Task cannot be empty!")


def view_tasks():
    if not tasks:
        print("No tasks available.")
        return

    print("\n===== YOUR TASKS =====")

    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task['task']} - {task['status']}")


def update_task():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number to update: "))

        if 1 <= number <= len(tasks):
            new_task = input("Enter updated task: ").strip()

            if new_task:
                tasks[number - 1]["task"] = new_task
                print("Task updated successfully!")
            else:
                print("Task cannot be empty!")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


def delete_task():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number to delete: "))

        if 1 <= number <= len(tasks):
            removed_task = tasks.pop(number - 1)
            print("Deleted task:", removed_task["task"])
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


def mark_completed():
    view_tasks()

    if not tasks:
        return

    try:
        number = int(input("Enter task number to mark completed: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["status"] = "Completed"
            print("Task marked as completed!")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


while True:
    print("\n===== TASK MANAGEMENT APP =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Completed")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        update_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        mark_completed()

    elif choice == "6":
        print("Thank you for using Task Management App!")
        break

    else:
        print("Invalid choice! Please select between 1 and 6.")
