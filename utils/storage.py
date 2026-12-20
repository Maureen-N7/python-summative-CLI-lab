
import json
from pathlib import Path
from models.user import User
from models.project import Project
from models.task import Task


# Get the data folder location
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def save_data(data, filename):
    """
    Save Python data into a JSON file.
    """

    # Create the data folder if it doesn't exist
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    file_path = DATA_DIR / filename

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        print(f"Data successfully saved to {filename}")

    except OSError as error:
        raise OSError(f"Unable to save data: {error}")


def load_data(filename):
    """
    Load data from a JSON file.
    """

    file_path = DATA_DIR / filename

    # If the file doesn't exist, return an empty list
    if not file_path.exists():
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError as error:
        raise ValueError(
            f"The file {filename} contains invalid JSON."
        ) from error

    except OSError as error:
        raise OSError(f"Unable to read data: {error}")



def save_all_data(users, projects, tasks):
    """Save all application data into JSON files."""

    save_data(
        [user.to_dict() for user in users],
        "users.json"
    )

    save_data(
        [project.to_dict() for project in projects],
        "projects.json"
    )

    save_data(
        [task.to_dict() for task in tasks],
        "tasks.json"
    )


def load_all_data():
    """Load all objects and restore their relationships."""

    user_records = load_data("users.json")
    project_records = load_data("projects.json")
    task_records = load_data("tasks.json")

    # Step 1: Rebuild users
    users = {}

    for record in user_records:
        user = User(
            record["name"],
            record["email"],
            user_id=record["user_id"]
        )
        users[user.user_id] = user

    # Step 2: Rebuild projects and connect owners
    projects = {}

    for record in project_records:
        owner = users[record["owner_id"]]

        project = Project(
            record["title"],
            record["description"],
            record["due_date"],
            owner,
            project_id=record["project_id"]
        )

        owner.add_project(project)
        projects[project.project_id] = project

    # Step 3: Rebuild tasks and connect contributors
    tasks = {}

    for record in task_records:
        project = projects[record["project_id"]]

        contributors = [
            users[user_id]
            for user_id in record["assigned_to"]
        ]

        task = Task(
            record["title"],
            project,
            assigned_to=contributors,
            task_id=record["task_id"],
            status=record["status"]
        )

        project.add_task(task)
        tasks[task.task_id] = task

    return (
        list(users.values()),
        list(projects.values()),
        list(tasks.values())
    )
