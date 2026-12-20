
import pytest

from models.user import User
from models.project import Project
from models.task import Task


@pytest.fixture
def setup_task():
    user = User("John", "john@example.com")

    project = Project(
        "Website",
        "Build a website",
        "2027-01-15",
        user
    )

    task = Task("Design homepage", project, [user])

    return user, project, task


def test_task_creation(setup_task):
    user, project, task = setup_task

    assert task.title == "Design homepage"
    assert task.status == "Pending"
    assert task.project == project
    assert user in task.assigned_to


def test_task_rejects_empty_title(setup_task):
    user, project, task = setup_task

    with pytest.raises(ValueError):
        task.title = ""


def test_task_rejects_invalid_status(setup_task):
    user, project, task = setup_task

    with pytest.raises(ValueError):
        task.status = "Unknown"


def test_assign_multiple_users(setup_task):
    user, project, task = setup_task

    second_user = User("Mary", "mary@example.com")

    task.assign_user(second_user)

    assert len(task.assigned_to) == 2
    assert second_user in task.assigned_to


def test_mark_task_complete(setup_task):
    user, project, task = setup_task

    task.mark_complete()

    assert task.status == "Completed"


def test_task_to_dict(setup_task):
    user, project, task = setup_task

    result = task.to_dict()

    assert result["task_id"] == task.task_id
    assert result["title"] == "Design homepage"
    assert result["status"] == "Pending"
    assert result["project_id"] == project.project_id
    assert result["assigned_to"] == [user.user_id]
