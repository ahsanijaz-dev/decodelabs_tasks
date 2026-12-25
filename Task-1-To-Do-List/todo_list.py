
import json
import os

# ==================================
# DECODELABS PROJECT 1
# TO-DO LIST APPLICATION
# ==================================

FILE_NAME = "tasks.json"

my_tasks = []


# 1. Load tasks from JSON file
def load_tasks():
    global my_tasks

    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                my_tasks = json.load(file)
        except (json.JSONDecodeError, OSError):
            my_tasks = []
    else:
        my_tasks = []


# 2. Save tasks permanently
def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(my_tasks, file, indent=4)


# 3. Add a new task
def add_task():
    task_name = input("\nEnter your task: ").strip()

    if not task_name:
        print("Task cannot be empty!")
        return

    new_task = {
        "id": max((task["id"] for task in my_tasks), default=0) + 1,
        "task": task_name,
        "completed": False
    }

    my_tasks.append(new_task)
    save_tasks()

    print("\nTask added successfully!")


# 4. View all tasks
def view_tasks():
    print("\n========== YOUR TASKS ==========")

    if not my_tasks:
        print("No tasks available!")
        return

    for index, task in enumerate(my_tasks, start=1):

        status = "Completed" if task["completed"] else "Pending"

        print(f"{index}. {task['task']} [{status}]")


# 5. Mark task as completed
def complete_task():
    view_tasks()

    if not my_tasks:
        return

    try:
        task_id = int(input("\nEnter task number to complete: "))

        if 1 <= task_id <= len(my_tasks):
            my_tasks[task_id - 1]["completed"] = True
            save_tasks()
            print("Task marked as completed!")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# 6. Delete a task
def delete_task():
    view_tasks()

    if not my_tasks:
        return

    try:
        task_id = int(input("\nEnter task number to delete: "))

        if 1 <= task_id <= len(my_tasks):
            removed = my_tasks.pop(task_id - 1)
            save_tasks()
            print(f"Deleted: {removed['task']}")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


# 7. Main application
def main():

    load_tasks()

    while True:

        print("\n================================")
        print("       MY TO-DO LIST APP")
        print("================================")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")
        print("================================")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            complete_task()

        elif choice == "4":
            delete_task()

        elif choice == "5":
            print("\nThank you for using To-Do List!")
            print("Your tasks are saved successfully.")
            break

        else:
            print("Invalid choice! Please select 1-5.")


# 8. Program execution
if __name__ == "__main__":
    main()
