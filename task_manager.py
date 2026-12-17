"""
CLI Task Manager
Run: python task_manager.py
"""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")
tasks = []
next_task_id = 1


def get_non_empty_input(prompt):
    """Keep asking until the user enters non-empty text."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def choose_category():
    """Ask the user to select one of the available categories."""
    while True:
        print("Categories:", ", ".join(CATEGORIES))
        choice = input("Enter category: ").strip().title()
        if choice in CATEGORIES:
            return choice
        print("Invalid category. Choose Study, Work, Personal, or Health.")


def add_task():
    global next_task_id
    print("\n--- Add a New Task ---")
    title = get_non_empty_input("Task title: ")
    description = get_non_empty_input("Task description: ")
    category = choose_category()

    task = {
        "id": next_task_id,
        "title": title,
        "description": description,
        "category": category,
        "status": "Pending",
    }
    tasks.append(task)
    print(f"Task added successfully. Your task ID is {next_task_id}.")
    next_task_id += 1


def display_task(task):
    """Print all details of one task."""
    print(f"ID: {task['id']} | Title: {task['title']}")
    print(f"Description: {task['description']}")
    print(f"Category: {task['category']} | Status: {task['status']}")
    print("-" * 45)


def display_all_tasks():
    print("\n--- All Tasks ---")
    if not tasks:
        print("No tasks available.")
        return
    for task in tasks:
        display_task(task)


def find_task_by_id(task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def search_task():
    print("\n--- Search for a Task ---")
    choice = input("Search by (1) ID or (2) title: ").strip()
    if choice == "1":
        raw_id = input("Enter task ID: ").strip()
        try:
            task = find_task_by_id(int(raw_id))
        except ValueError:
            task = None
    elif choice == "2":
        title = input("Enter task title: ").strip().casefold()
        task = next((item for item in tasks
                     if item["title"].casefold() == title), None)
    else:
        print("Invalid search option.")
        return

    if task:
        display_task(task)
    else:
        print("Task not found.")


def update_task_status():
    print("\n--- Update Task Status ---")
    try:
        task_id = int(input("Enter task ID: ").strip())
    except ValueError:
        print("Invalid task ID. Enter a number.")
        return

    task = find_task_by_id(task_id)
    if task is None:
        print("Task ID not found.")
        return

    print("Statuses:", ", ".join(STATUSES))
    status = input("Enter new status: ").strip().title()
    if status not in STATUSES:
        print("Invalid status. Choose Pending or Completed.")
        return

    task["status"] = status
    print(f"Task {task_id} status updated to {status}.")


def delete_task():
    print("\n--- Delete a Task ---")
    try:
        task_id = int(input("Enter task ID to delete: ").strip())
    except ValueError:
        print("Invalid task ID. Enter a number.")
        return

    task = find_task_by_id(task_id)
    if task is None:
        print("Task ID not found.")
        return

    tasks.remove(task)
    print(f"Task {task_id} deleted successfully.")


def display_tasks_by_category():
    print("\n--- Tasks by Category ---")
    category = choose_category()
    matching_tasks = [task for task in tasks if task["category"] == category]
    if not matching_tasks:
        print(f"No tasks found in the {category} category.")
        return
    for task in matching_tasks:
        display_task(task)


def count_tasks():
    total = len(tasks)
    completed = sum(1 for task in tasks if task["status"] == "Completed")
    pending = sum(1 for task in tasks if task["status"] == "Pending")
    print(f"Total tasks: {total}")
    print(f"Pending tasks: {pending}")
    print(f"Completed tasks: {completed}")


def display_menu():
    print("""
========== CLI TASK MANAGER ==========
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
======================================
""")


def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-8): ").strip()
        if choice == "1":
            add_task()
        elif choice == "2":
            display_all_tasks()
        elif choice == "3":
            search_task()
        elif choice == "4":
            update_task_status()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            display_tasks_by_category()
        elif choice == "7":
            count_tasks()
        elif choice == "8":
            print("Thank you for using CLI Task Manager. Goodbye!")
            break
        else:
            print("Invalid menu choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
