"""
Task Summary and Progress Analyzer
Run: python task_summary_analyzer.py
"""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_task_count():
    """Read a non-negative number of tasks."""
    while True:
        try:
            count = int(input("How many tasks do you want to analyze? "))
            if count < 0:
                print("Please enter zero or a positive whole number.")
                continue
            return count
        except ValueError:
            print("Invalid input. Enter a whole number.")


def get_non_empty_title():
    while True:
        title = input("Task title: ").strip()
        if title:
            return title
        print("Task title cannot be empty. Please try again.")


def get_choice(prompt, choices):
    while True:
        print("Options:", ", ".join(choices))
        value = input(prompt).strip().title()
        if value in choices:
            return value
        print(f"Invalid choice. Select one of: {', '.join(choices)}.")


def collect_tasks(count):
    """Collect task records and return them as a list of dictionaries."""
    task_list = []
    for number in range(1, count + 1):
        print(f"\n--- Task {number} ---")
        title = get_non_empty_title()
        category = get_choice("Task category: ", CATEGORIES)
        status = get_choice("Task status: ", STATUSES)
        task_list.append({
            "title": title,
            "category": category,
            "status": status,
        })
    return task_list


def generate_report(task_list):
    total = len(task_list)
    completed_tasks = [task for task in task_list
                       if task["status"] == "Completed"]
    pending_tasks = [task for task in task_list
                     if task["status"] == "Pending"]

    category_counts = {category: 0 for category in CATEGORIES}
    for task in task_list:
        category_counts[task["category"]] += 1

    completion_percentage = (len(completed_tasks) / total * 100) if total else 0

    print("\n========== TASK SUMMARY REPORT ==========")
    print(f"Total tasks: {total}")
    print(f"Completed tasks: {len(completed_tasks)}")
    print(f"Pending tasks: {len(pending_tasks)}")
    print("\nTasks in each category:")
    for category, count in category_counts.items():
        print(f"{category}: {count}")
    print(f"\nTask completion percentage: {completion_percentage:.2f}%")

    print("\nPending tasks:")
    if pending_tasks:
        for task in pending_tasks:
            print(f"- {task['title']} ({task['category']})")
    else:
        print("None")

    print("\nCompleted tasks:")
    if completed_tasks:
        for task in completed_tasks:
            print(f"- {task['title']} ({task['category']})")
    else:
        print("None")
    print("=========================================")


def main():
    count = get_task_count()
    task_list = collect_tasks(count)
    generate_report(task_list)


if __name__ == "__main__":
    main()
