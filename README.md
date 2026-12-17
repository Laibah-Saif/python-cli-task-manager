# Python CLI Task Manager

## Project Overview
The **Python CLI Task Manager** is a beginner-friendly, menu-based command-line project for organizing daily tasks. It contains two separate Python programs. The first manages tasks during a session, while the second independently collects task information and creates a progress report.

## Description of Both Programs

### 1. `task_manager.py`
This interactive application allows a user to:
- Add tasks with a title, description, category, unique ID, and initial `Pending` status.
- Display all tasks and search by task ID or exact title.
- Change a task status to `Pending` or `Completed`.
- Delete a task by ID.
- Filter tasks by `Study`, `Work`, `Personal`, or `Health`.
- Count total, pending, and completed tasks.
- Continue using the menu until Exit is selected.

Tasks are kept in a Python list while the program is running. They are not saved permanently after the program closes.

### 2. `task_summary_analyzer.py`
This is an independent program. It asks how many tasks should be analyzed, collects each task's title, category, and status, and prints:
- Total, completed, and pending task counts.
- Number of tasks in each category.
- Completion percentage.
- Separate lists of pending and completed task titles.

## Python Concepts Used
- **Variables and data types:** Store titles, descriptions, IDs, counts, and percentages.
- **Input/output:** `input()` collects information and `print()` displays menus and reports.
- **Conditions:** `if`, `elif`, and `else` validate choices and control program flow.
- **Loops:** `while` repeats menus and validation; `for` processes task records.
- **Functions:** Separate operations into reusable functions with parameters and return values.
- **Scope:** Global task list and ID counter are used by Program 1; local variables are used inside functions.
- **Strings:** `.strip()`, `.title()`, and `.casefold()` clean and compare text.
- **Lists and dictionaries:** Store task records and support adding, removing, searching, and filtering.
- **Tuples:** Define fixed category and status choices.
- **Validation and error handling:** Handle empty fields, invalid options, and non-numeric IDs/counts.
- **Formatted strings:** f-strings display readable task details and calculations.

## How to Run Both Programs
Install Python 3. No extra packages are required. Open a terminal in this project folder.

Run Program 1:
```bash
python task_manager.py
```

Run Program 2 separately:
```bash
python task_summary_analyzer.py
```

On some systems, use `python3` instead of `python`.

## Sample Input and Output

### Program 1 — sample session
Example input sequence:
```text
1
Read Python chapter
Complete chapter 4 exercises
Study
2
7
8
```

Illustrative output (menu text shortened):
```text
Task added successfully. Your task ID is 1.
ID: 1 | Title: Read Python chapter
Description: Complete chapter 4 exercises
Category: Study | Status: Pending
Total tasks: 1
Pending tasks: 1
Completed tasks: 0
Thank you for using CLI Task Manager. Goodbye!
```

### Program 2 — sample session
Example input:
```text
2
Read Python chapter
Study
Completed
Submit assignment
Study
Pending
```

Illustrative report:
```text
Total tasks: 2
Completed tasks: 1
Pending tasks: 1

Tasks in each category:
Study: 2
Work: 0
Personal: 0
Health: 0

Task completion percentage: 50.00%

Pending tasks:
- Submit assignment (Study)

Completed tasks:
- Read Python chapter (Study)
```

## Unit Cases & Test Cases with Test Results

The following automated checks were executed against the two programs. They use Python's standard-library `unittest` framework and simulated terminal input. “Pass” means the stated assertion completed successfully in this run.

| Program | Test scenario | Expected result | Actual result | Status |
|---|---|---|---|---|
| Program 1 | Add a valid task | Task is added with ID 1 and Pending status | Success message and task details displayed | PASS |
| Program 1 | Empty title and description | Each empty value is rejected and re-prompted | Validation messages displayed; task accepted after valid entries | PASS |
| Program 1 | Invalid category | Invalid category rejected | Validation message displayed; valid category accepted | PASS |
| Program 1 | Display empty task list | No-tasks message displayed | `No tasks available.` | PASS |
| Program 1 | Search existing and missing task | Existing task shown; missing task not found | Both outcomes displayed correctly | PASS |
| Program 1 | Update task status | Status changes to Completed | Update confirmation displayed | PASS |
| Program 1 | Delete task | Task removed with confirmation | Delete confirmation displayed; list empty afterward | PASS |
| Program 1 | Invalid menu choice | Error message; program continues | Invalid-choice message displayed; menu shown again | PASS |
| Program 1 | Exit | Application ends normally | Goodbye message displayed | PASS |
| Program 2 | Multiple valid tasks | All records collected and summarized | Counts and task lists matched inputs | PASS |
| Program 2 | Zero tasks | No crash; zero counts and 0% completion | Report displayed with zero counts and 0.00% | PASS |
| Program 2 | Empty title | Empty title rejected and re-prompted | Validation message displayed; valid title accepted | PASS |
| Program 2 | Invalid category and status | Invalid values rejected | Both validation messages displayed; valid values accepted | PASS |
| Program 2 | All tasks completed | Completion is 100% | Report showed 100.00% | PASS |
| Program 2 | All tasks pending | Completion is 0% | Report showed 0.00% | PASS |
| Program 2 | Mixed statuses | Counts and percentage are correct | 1 completed, 1 pending, 50.00% | PASS |
| Program 2 | Multiple tasks in same category | Category count includes all matching tasks | Study category count was 2 | PASS |

**Test execution note:** The test suite was run while preparing this project archive. It verifies representative end-to-end command-line input flows and report calculations. Run both programs yourself before submission as well.


## Repository Structure
```text
python-cli-task-manager/
├── task_manager.py
├── task_summary_analyzer.py
└── README.md
```


### Automated execution record

- Program 1 process exit code: `0`; stderr was not empty.
- Program 2 mixed-input process exit code: `0`; stderr was not empty.
- Individual assertion results:
  - PASS — Program 1 empty task list
  - PASS — Program 1 invalid menu
  - PASS — Program 1 empty title/description
  - PASS — Program 1 invalid category
  - PASS — Program 1 add valid task
  - PASS — Program 1 search existing
  - PASS — Program 1 search missing
  - PASS — Program 1 update status
  - PASS — Program 1 delete task
  - PASS — Program 1 exit
  - PASS — Program 2 multiple tasks
  - PASS — Program 2 empty title validation
  - PASS — Program 2 invalid category
  - PASS — Program 2 invalid status
  - PASS — Program 2 mixed status counts
  - PASS — Program 2 mixed completion percentage
  - PASS — Program 2 repeated category count
  - PASS — Program 2 zero tasks
  - PASS — Program 2 all completed
  - PASS — Program 2 all pending
  - PASS — Program 2 invalid task count
- Overall automated checks: **21/21 passed**.

## Author Details
- **GitHub Username:** `Laibah-Saif`
- **GitHub Repository:** `https://github.com/Laibah-Saif/python-cli-task-manager`
- **Email Address:** `laibahsaifdev@gmail.com`
