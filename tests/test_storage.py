
import pytest

from models.user import User
from models.project import Project
from models.task import Task

from utils import storage


def test_save_and_load_data(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "DATA_DIR", tmp_path)

    data = [
        {"user_id": 1, "name": "John"},
        {"user_id": 2, "name": "Mary"}
    ]

    storage.save_data(data, "users.json")

    result = storage.load_data("users.json")

    assert result == data


def test_load_missing_file(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "DATA_DIR", tmp_path)

    assert storage.load_data("missing.json") == []


def test_load_invalid_json(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "DATA_DIR", tmp_path)

    file_path = tmp_path / "invalid.json"
    file_path.write_text("{invalid json")

    with pytest.raises(ValueError):
        storage.load_data("invalid.json")


def test_save_and_restore_relationships(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "DATA_DIR", tmp_path)

    user = User("John", "john@example.com")

    project = Project(
        "Website",
        "Build a website",
        "2027-01-15",
        user
    )

    user.add_project(project)

    task = Task("Design homepage", project, [user])
    project.add_task(task)

    storage.save_all_data([user], [project], [task])

    users, projects, tasks = storage.load_all_data()

    assert len(users) == 1
    assert len(projects) == 1
    assert len(tasks) == 1

    assert projects[0].owner == users[0]
    assert tasks[0].project == projects[0]
    assert tasks[0].assigned_to[0] == users[0]
