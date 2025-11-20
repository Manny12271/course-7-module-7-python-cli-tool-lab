# cli_tool.py

import argparse
from lib.models import Task, User

# Global dictionary to store users and their tasks
users = {}


def add_task(args):
    """Add a task for a user."""
    user = users.get(args.user)
    if not user:
        user = User(args.user)
        users[args.user] = user

    try:
        task = Task(args.title)
        user.add_task(task)
    except ValueError as e:
        print(f"❌ {e}")


def complete_task(args):
    """Mark a user's task as complete."""
    user = users.get(args.user)
    if not user:
        print(f"❌ User '{args.user}' not found.")
        return

    for task in user.tasks:
        if task.title == args.title:
            task.complete()
            return

    print(f"❌ Task '{args.title}' not found for user '{args.user}'.")


def list_tasks(args):
    """List all tasks for a user."""
    user = users.get(args.user)
    if not user:
        print(f"❌ User '{args.user}' not found.")
        return
    if not user.tasks:
        print(f"📭 {user.name} has no tasks.")
        return

    print(f"Tasks for {user.name}:")
    for idx, task in enumerate(user.tasks, 1):
        status = "✓" if task.completed else "✗"
        print(f"{idx}. [{status}] {task.title}")


def main():
    parser = argparse.ArgumentParser(description="Task Manager CLI")
    subparsers = parser.add_subparsers(title="Commands", dest="command")

    # Add-task subparser
    add_parser = subparsers.add_parser(
        "add-task", help="Add a task for a user"
    )
    add_parser.add_argument("user", help="Name of the user")
    add_parser.add_argument("title", help="Title of the task")
    add_parser.set_defaults(func=add_task)

    # Complete-task subparser
    complete_parser = subparsers.add_parser(
        "complete-task", help="Mark a user's task as completed"
    )
    complete_parser.add_argument("user", help="Name of the user")
    complete_parser.add_argument("title", help="Title of the task to complete")
    complete_parser.set_defaults(func=complete_task)

    # List-tasks subparser
    list_parser = subparsers.add_parser(
        "list-tasks", help="List all tasks for a user"
    )
    list_parser.add_argument("user", help="Name of the user")
    list_parser.set_defaults(func=list_tasks)

    args = parser.parse_args()
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
