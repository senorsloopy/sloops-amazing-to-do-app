import json 

tasks = []

def add_task(title, priority):
    id = 0
    if len(tasks) > 0:
        last_id = tasks[len(tasks) - 1]["id"]
        id = last_id + 1
    else:
        pass

    tasks.append({"id": id, "title": title, "priority": priority, "completed": False})
    save_tasks()
    print("Task added!")

def remove_task(task_id):
    for x in tasks:
        if x["id"] == task_id:
            tasks.remove(x)
            print("Task successfully removed.")
            save_tasks()
            break
    else:
        print("Task doesn't exist!")

def wipe_tasks():
    tasks.clear()
    save_tasks()
    print("Tasks wiped!")


def complete_task(task_id):
    try:
        if tasks[task_id]["completed"]:
            print("That task is already completed. Doing great!")
        else:
            tasks[task_id]["completed"] = True
            save_tasks()
            print("Task completed! Good job!")
    except: 
        print("That task does not exist.")

def get_tasks():
        try:
            with open("tasks.json", "r") as t:
                task_list = json.load(t)
                for x in task_list:
                    print(f"ID: {x["id"]}, Task Name: {x["title"]}, Priority: {x["priority"]}, Completed: {x["completed"]}\n")
        except json.JSONDecodeError:
            print("You have no saved tasks!")


def save_tasks():
    f = open("tasks.json", "w")
    json.dump(tasks, f, indent=4)
    f.close()
    


