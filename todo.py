import json, os

FILE = "todos.json"

def load():
    if os.path.exists(FILE):
        with open(FILE) as f:
            return json.load(f)
    return []

def save(todos):
    with open(FILE, "w") as f:
        json.dump(todos, f, indent=2)

def select_task(todos):
    if not todos:
        print("No tasks saved.")
        return None

    for i, todo in enumerate(todos, 1):
        print(f"{i}. {todo['task']}")

    try:
        index = int(input("Number: ")) - 1
    except ValueError:
        print("Enter a task number.")
        return None

    if 0 <= index < len(todos):
        return index
    print("Task number out of range.")
    return None


def main():
    todos = load()
    while True:
        print("\n1.Add 2.List 3.Remove 4.Quit 5.Toggle done")
        c = input("> ")
        if c == "1":
            todos.append({"task": input("Task: "), "done": False})
            save(todos)
        elif c == "2":
            for i, t in enumerate(todos, 1):
                print(f"{i}. [{'✓' if t['done'] else ' '}] {t['task']}")
        elif c in {"3", "5"}:
            idx = select_task(todos)
            if idx is not None:
                if c == "3":
                    todos.pop(idx)
                else:
                    todos[idx]["done"] = not todos[idx]["done"]
                save(todos)
        elif c == "4":
            break

if __name__ == "__main__":
    main()
