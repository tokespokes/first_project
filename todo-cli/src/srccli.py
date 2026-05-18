# src/cli.py
import argparse
import sys
from .storage import TaskStorage
from .models import Task

def create_parser():
    parser = argparse.ArgumentParser(description="Simple Todo CLI App")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", type=str, help="Task title")
    add_parser.add_argument("--desc", type=str, default="", help="Task description")

    # List command
    subparsers.add_parser("list", help="List all tasks")

    # Done command
    done_parser = subparsers.add_parser("done", help="Mark task as completed")
    done_parser.add_argument("id", type=int, help="Task ID")

    # Remove command
    rm_parser = subparsers.add_parser("rm", help="Remove a task")
    rm_parser.add_argument("id", type=int, help="Task ID")

    return parser

def run(args=None):
    parser = create_parser()
    parsed_args = parser.parse_args(args)
    storage = TaskStorage()

    if parsed_args.command == "add":
        task = Task(title=parsed_args.title, description=parsed_args.desc)
        storage.add_task(task)
        print(f"Задача добавлена: {task.title}")

    elif parsed_args.command == "list":
        tasks = storage.load_tasks()
        if not tasks:
            print("Список задач пуст.")
        else:
            print("\nВаши задачи:")
            for task in tasks:
                print(task)
            print()

    elif parsed_args.command == "done":
        try:
            storage.toggle_task(parsed_args.id)
            print(f"Задача {parsed_args.id} обновлена.")
        except ValueError as e:
            print(e)

    elif parsed_args.command == "rm":
        try:
            storage.remove_task(parsed_args.id)
            print(f"Задача {parsed_args.id} удалена.")
        except ValueError as e:
            print(e)
    
    else:
        parser.print_help()

if __name__ == "__main__":
    run()