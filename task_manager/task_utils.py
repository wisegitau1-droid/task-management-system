from datetime import datetime
from task_manager.validation import(
    validate_task_title,
    validate_task_description,
    validate_due_date
)
# Define tasks list
tasks=[]

# Implement add_task function
def add_task(title,description,due_date):
    if not validate_task_title(title):
        print("Invalid task title.")
        return
    if not validate_task_description(description):
        print("Invalid task description.")
        return
    if not validate_due_date(due_date):
        print("Invalid due date. Use YYYY-MM-DD.")
        return

    task={
        "title":title,
        "description":description,
        "due_date":datetime.strptime(due_date,"%Y-%m-%d"),
        "completed":False
    }
    tasks.append(task)
    print("Task added successfully!")
# Implement mark_task_as_complete function
def mark_task_as_complete(index,tasks=tasks):
    if index < 0 or index >= len(tasks):
        print("Invalid task number.")
        return

    tasks[index]["completed"]=True
    print("Task marked as complete!")
# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending_tasks = [
        task for task in tasks if not task["completed"]
    ]

    if not pending_tasks:
        print("No pending tasks.")
        return
    for task in pending_tasks:
        print("Title:",task["title"])
        print("Description:",task["description"])
        print("Due date:",task["due_date"].strftime("%Y-%m-%d"))
        print()


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks)== 0:
        progress= 0
    else:
        completed_tasks= sum(
            1 for task in tasks if task["completed"]
        )
        progress =(completed_tasks / len(tasks))* 100
    return progress