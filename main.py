
import argparse

from rich.console import Console
from rich.table import Table

from models.user import User
from models.project import Project
from models.task import Task

from utils.storage import save_all_data, load_all_data


# Create a Rich console for displaying messages
console = Console()

def add_user(args):
    """Create and save a new user."""

    users, projects, tasks = load_all_data()

    try:
        user = User(args.name, args.email)

        users.append(user)

        save_all_data(users, projects, tasks)

        console.print(
            f"[green]User '{user.name}' added successfully![/green]"
        )

    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")

def list_users(args):
    """Display all registered users."""

    users, projects, tasks = load_all_data()

    if not users:
        console.print("[yellow]No users found.[/yellow]")
        return

    table = Table(title="Registered Users")

    table.add_column("User ID", style="cyan")
    table.add_column("Name", style="green")
    table.add_column("Email", style="magenta")
    table.add_column("Projects", justify="center")

    for user in users:
        table.add_row(
            str(user.user_id),
            user.name,
            user.email,
            str(len(user.projects))
        )

    console.print(table)

def add_project(args):
    """Create a project and assign an owner."""

    users, projects, tasks = load_all_data()

    # Find the user who owns the project
    owner = next(
        (user for user in users if user.user_id == args.user_id),
        None
    )

    if owner is None:
        console.print(
            f"[red]User ID {args.user_id} does not exist.[/red]"
        )
        return

    try:
        project = Project(
            args.title,
            args.description,
            args.due_date,
            owner
        )

        # Connect the project to its owner
        owner.add_project(project)

        projects.append(project)

        save_all_data(users, projects, tasks)

        console.print(
            f"[green]Project '{project.title}' created successfully![/green]"
        )

    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")

def list_projects(args):
    """Display all projects."""

    users, projects, tasks = load_all_data()

    if not projects:
        console.print("[yellow]No projects found.[/yellow]")
        return

    table = Table(title="All Projects")

    table.add_column("Project ID", style="cyan")
    table.add_column("Title", style="green")
    table.add_column("Owner", style="magenta")
    table.add_column("Due Date", style="yellow")
    table.add_column("Tasks", justify="center")

    for project in projects:
        table.add_row(
            str(project.project_id),
            project.title,
            project.owner.name,
            project.due_date,
            str(len(project.tasks))
        )

    console.print(table)

def add_task(args):
    """Create a task and assign contributors."""

    users, projects, tasks = load_all_data()

    # Find the project
    project = next(
        (p for p in projects if p.project_id == args.project_id),
        None
    )

    if project is None:
        console.print(
            f"[red]Project ID {args.project_id} does not exist.[/red]"
        )
        return

    # Find contributors
    contributors = []

    for user_id in args.assignee_ids or []:
        user = next(
            (u for u in users if u.user_id == user_id),
            None
        )

        if user is None:
            console.print(
                f"[red]User ID {user_id} does not exist.[/red]"
            )
            return

        contributors.append(user)

    try:
        task = Task(
            args.title,
            project,
            assigned_to=contributors
        )

        project.add_task(task)
        tasks.append(task)

        save_all_data(users, projects, tasks)

        console.print(
            f"[green]Task '{task.title}' added successfully![/green]"
        )

    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")

def list_tasks(args):
    """Display tasks belonging to a project."""

    users, projects, tasks = load_all_data()

    project = next(
        (p for p in projects if p.project_id == args.project_id),
        None
    )

    if project is None:
        console.print(
            f"[red]Project ID {args.project_id} does not exist.[/red]"
        )
        return

    if not project.tasks:
        console.print("[yellow]This project has no tasks.[/yellow]")
        return

    table = Table(title=f"Tasks: {project.title}")

    table.add_column("Task ID", style="cyan")
    table.add_column("Title", style="green")
    table.add_column("Status", style="yellow")
    table.add_column("Contributors", style="magenta")

    for task in project.tasks:
        contributors = ", ".join(
            f"{user.name} (ID: {user.user_id})"
            for user in task.assigned_to
        ) or "Unassigned"

        table.add_row(
            str(task.task_id),
            task.title,
            task.status,
            contributors
        )

    console.print(table)

def complete_task(args):
    """Mark a task as completed."""

    users, projects, tasks = load_all_data()

    task = next(
        (t for t in tasks if t.task_id == args.task_id),
        None
    )

    if task is None:
        console.print(
            f"[red]Task ID {args.task_id} does not exist.[/red]"
        )
        return

    task.mark_complete()

    save_all_data(users, projects, tasks)

    console.print(
        f"[green]Task '{task.title}' marked as completed![/green]"
    )

def create_parser():
    """Create and configure CLI commands."""

    parser = argparse.ArgumentParser(
        description="Project Management CLI Tool"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Add user command
    add_user_parser = subparsers.add_parser(
        "add-user",
        help="Add a new user"
    )

    add_user_parser.add_argument(
        "--name",
        required=True,
        help="User's name"
    )

    add_user_parser.add_argument(
        "--email",
        required=True,
        help="User's email address"
    )

    add_user_parser.set_defaults(func=add_user)

    # List users command
    list_users_parser = subparsers.add_parser(
        "list-users",
        help="Display all registered users"
    )

    list_users_parser.set_defaults(func=list_users)

    # Add project command
    add_project_parser = subparsers.add_parser(
        "add-project",
        help="Create a new project"
    )

    add_project_parser.add_argument(
        "--user-id",
        type=int,
        required=True,
        help="ID of the project owner"
    )

    add_project_parser.add_argument(
        "--title",
        required=True,
        help="Project title"
    )

    add_project_parser.add_argument(
        "--description",
        required=True,
        help="Project description"
    )

    add_project_parser.add_argument(
        "--due-date",
        required=True,
        help="Project due date (YYYY-MM-DD)"
    )

    add_project_parser.set_defaults(func=add_project)

    # List projects command
    list_projects_parser = subparsers.add_parser(
        "list-projects",
        help="Display all projects"
    )

    list_projects_parser.set_defaults(func=list_projects)

    # Add task command
    add_task_parser = subparsers.add_parser(
        "add-task",
        help="Add a task to a project"
    )

    add_task_parser.add_argument(
        "--project-id",
        type=int,
        required=True,
        help="ID of the project"
    )

    add_task_parser.add_argument(
        "--title",
        required=True,
        help="Task title"
    )

    add_task_parser.add_argument(
        "--assignee-ids",
        type=int,
        nargs="*",
        help="IDs of users assigned to the task"
    )

    add_task_parser.set_defaults(func=add_task)

    # List tasks command
    list_tasks_parser = subparsers.add_parser(
        "list-tasks",
        help="Display tasks in a project"
    )

    list_tasks_parser.add_argument(
        "--project-id",
        type=int,
        required=True,
        help="ID of the project"
    )

    list_tasks_parser.set_defaults(func=list_tasks)

    # Complete task command
    complete_task_parser = subparsers.add_parser(
        "complete-task",
        help="Mark a task as completed"
    )

    complete_task_parser.add_argument(
        "--task-id",
        type=int,
        required=True,
        help="ID of the task"
    )

    complete_task_parser.set_defaults(func=complete_task)

    return parser

if __name__ == "__main__":
    parser = create_parser()
    args = parser.parse_args()
    args.func(args)

