import json

FILENAME = "tasks.json"

def load_tasks():
    try:
        with open(FILENAME, "r") as f:
            return json.load(f)
    except:
        return []

def save_tasks(tasks):
    with open(FILENAME, "w") as f:
        json.dump(tasks, f)

def add_task(task):
    tasks = load_tasks()
    tasks.append({"task": task, "done": False})
    save_tasks(tasks)

def view_tasks():
    tasks = load_tasks()
    for i, t in enumerate(tasks):
        status = "Done" if t["done"] else "Pending"
        print(f"{i+1}. {t['task']} - {status}")

if __name__ == "__main__":
    while True:
        print("1.Add 2.View 3.Exit")
        choice = input("Choose: ")
        if choice == "1":
            add_task(input("Enter task: "))
        elif choice == "2":
            view_tasks()
        else:
            break
