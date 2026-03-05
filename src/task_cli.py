import argparse
import json
from pathlib import Path

DATA_FILE = Path("tasks.json")


def load_tasks(path: Path = DATA_FILE):
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_tasks(tasks, path: Path = DATA_FILE):
    with path.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


def add_task(description: str, path: Path = DATA_FILE):
    description = description.strip()
    if not description:
        raise ValueError("Task description cannot be empty")

    tasks = load_tasks(path)
    next_id = max((task["id"] for task in tasks), default=0) + 1
    tasks.append({"id": next_id, "description": description, "done": False})
    save_tasks(tasks, path)
    return next_id


def list_tasks(path: Path = DATA_FILE):
    tasks = load_tasks(path)
    if not tasks:
        print("No tasks yet")
        return

    for task in tasks:
        marker = "x" if task["done"] else " "
        print(f"[{marker}] {task['id']}. {task['description']}")


def complete_task(task_id: int, path: Path = DATA_FILE):
    tasks = load_tasks(path)
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks, path)
            return True
    return False


def reopen_task(task_id: int, path: Path = DATA_FILE):
    tasks = load_tasks(path)
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = False
            save_tasks(tasks, path)
            return True
    return False


def delete_task(task_id: int, path: Path = DATA_FILE):
    tasks = load_tasks(path)
    filtered_tasks = [task for task in tasks if task["id"] != task_id]
    if len(filtered_tasks) == len(tasks):
        return False
    save_tasks(filtered_tasks, path)
    return True


def edit_task(task_id: int, description: str, path: Path = DATA_FILE):
    description = description.strip()
    if not description:
        raise ValueError("Task description cannot be empty")

    tasks = load_tasks(path)
    for task in tasks:
        if task["id"] == task_id:
            task["description"] = description
            save_tasks(tasks, path)
            return True
    return False


def task_stats(path: Path = DATA_FILE):
    tasks = load_tasks(path)
    total = len(tasks)
    completed = sum(1 for task in tasks if task["done"])
    pending = total - completed
    return {"total": total, "completed": completed, "pending": pending}


def build_parser():
    parser = argparse.ArgumentParser(description="Simple task tracker CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", nargs="+", help="Task description")

    subparsers.add_parser("list", help="List all tasks")

    done_parser = subparsers.add_parser("done", help="Mark task as completed")
    done_parser.add_argument("id", type=int, help="Task id")

    reopen_parser = subparsers.add_parser("reopen", help="Mark task as pending")
    reopen_parser.add_argument("id", type=int, help="Task id")

    delete_parser = subparsers.add_parser("delete", help="Delete task by id")
    delete_parser.add_argument("id", type=int, help="Task id")

    edit_parser = subparsers.add_parser("edit", help="Edit task description by id")
    edit_parser.add_argument("id", type=int, help="Task id")
    edit_parser.add_argument("description", nargs="+", help="New task description")

    subparsers.add_parser("stats", help="Show summary of tasks")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "add":
        description = " ".join(args.description)
        task_id = add_task(description)
        print(f"Task {task_id} added")
    elif args.command == "list":
        list_tasks()
    elif args.command == "done":
        if complete_task(args.id):
            print(f"Task {args.id} completed")
        else:
            print(f"Task {args.id} not found")
    elif args.command == "reopen":
        if reopen_task(args.id):
            print(f"Task {args.id} reopened")
        else:
            print(f"Task {args.id} not found")
    elif args.command == "delete":
        if delete_task(args.id):
            print(f"Task {args.id} deleted")
        else:
            print(f"Task {args.id} not found")
    elif args.command == "edit":
        description = " ".join(args.description)
        if edit_task(args.id, description):
            print(f"Task {args.id} updated")
        else:
            print(f"Task {args.id} not found")
    elif args.command == "stats":
        stats = task_stats()
        print(f"Total: {stats['total']}")
        print(f"Completed: {stats['completed']}")
        print(f"Pending: {stats['pending']}")


if __name__ == "__main__":
    main()
