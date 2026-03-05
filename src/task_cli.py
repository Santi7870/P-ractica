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


def build_parser():
    parser = argparse.ArgumentParser(description="Simple task tracker CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", nargs="+", help="Task description")

    subparsers.add_parser("list", help="List all tasks")

    done_parser = subparsers.add_parser("done", help="Mark task as completed")
    done_parser.add_argument("id", type=int, help="Task id")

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


if __name__ == "__main__":
    main()
