import json
from task_manager import add_task, remove_task, get_tasks, save_tasks, complete_task, wipe_tasks

print("Welcome to Sloop's Awesome To-Do List!")
print("""
Write 'add' to add tasks.
Write 'remove' to remove tasks.
Write 'complete' to complete a task.
Write 'get' to show tasks.
Write 'save' to save tasks.
Write 'wipe' to wipe all tasks.
Write 'quit' to quit program.""")

while (1):
    mode = input("Choose your operation: ")
    if mode == "add":
        task_title = input("What is the name of the task? ")
        task_priority = input("What is the priority of the task? ")
        add_task(task_title, task_priority)
        continue
    elif mode == "remove":
        task_id = int(input("Enter the ID of the task you want to remove: "))
        remove_task(task_id)
        continue
    elif mode == "complete":
        task_id = int(input("Enter the ID of the completed task: "))
        complete_task(task_id)
        continue
    elif mode == "get":
        get_tasks()
        continue
    elif mode == "save":
        save_tasks()
        print("Tasks saved!")
        continue
    elif mode == "wipe":
        wipe_tasks()
        continue
    elif mode == "quit":
        print("Goodbye!")
        break
    else:
        print("Invalid operation.")



    
