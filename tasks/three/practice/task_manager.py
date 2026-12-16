import os
TASK_FILE = 'task.txt'

"""
task.txt contains the following:
buy groceries||not_done
finish python||done



tasks = [{"text": buy groceries, "done": False}, ...]

"""

def load_file():
    tasks = []
    if (os.path.exists(TASK_FILE)):
        with open(TASK_FILE, 'r', encoding = 'utf-8') as f:
            for line in f:
                text, status = line.strip().rsplit("||", 1)
                tasks.append({"text" : text, "done": status == "done"})   
    return tasks


def save_file(tasks):
    with open(TASK_FILE, 'w', encoding= 'utf-8') as f:
        for task in tasks:
            status = "done" if task["done"] else "not_done"
            f.write(f"{task["Text"]}||{status}\n")

def display_task(tasks):
    if not tasks:
        print("No Tasks Found")
    else:
        for i, task in enumerate(tasks, 1):
            checkbox = "✅" if task["done"] else " "
            print(f"{i}. [{checkbox}] {task["text"]}")







