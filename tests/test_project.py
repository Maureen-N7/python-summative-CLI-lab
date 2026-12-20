
import pytest

from models.user import User
from models.project import Project


@pytest.fixture
def owner():
    return User("John", "john@example.com")


def test_project_creation(owner):
    project = Project(
        "Website",
        "Build a company website",
        "2027-01-15",
        owner
    )

    assert project.title == "Website"
    assert project.description == "Build a company website"
    assert project.due_date == "2027-01-15"
    assert project.owner == owner


def test_project_rejects_empty_title(owner):
    with pytest.raises(ValueError):
        Project("", "Description", "2027-01-15", owner)


def test_project_rejects_empty_description(owner):
    with pytest.raises(ValueError):
        Project("Website", "", "2027-01-15", owner)


def test_project_rejects_invalid_due_date(owner):
    with pytest.raises(ValueError):
        Project("Website", "Description", "15-01-2027", owner)


def test_project_starts_with_no_tasks(owner):
    project = Project(
        "Website",
        "Build a website",
        "2027-01-15",
        owner
    )

    assert project.tasks == []


def test_project_to_dict(owner):
    project = Project(
        "Website",
        "Build a website",
        "2027-01-15",
        owner
    )

    result = project.to_dict()

    assert result["project_id"] == project.project_id
    assert result["title"] == "Website"
    assert result["owner_id"] == owner.user_id
    assert result["task_ids"] == []
