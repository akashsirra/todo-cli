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

def main():
    todos = load()
    while True:
        print("\n1.Add 2.List 3.Remove 4.Quit")
        c = input("> ")
        if c == "1":
            todos.append({"task": input("Task: "), "done": False})
            save(todos)
        elif c == "2":
            for i, t in enumerate(todos, 1):
                print(f"{i}. [{'✓' if t['done'] else ' '}] {t['task']}")
        elif c == "3":
            for i, t in enumerate(todos, 1):
                print(f"{i}. {t['task']}")
            idx = int(input("Number: ")) - 1
            if 0 <= idx < len(todos):
                todos.pop(idx)
                save(todos)
        elif c == "4":
            break

if __name__ == "__main__":
    main()
