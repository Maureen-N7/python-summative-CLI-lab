
import pytest

from models.user import User


def test_user_creation():
    user = User("John", "john@example.com")

    assert user.name == "John"
    assert user.email == "john@example.com"


def test_user_inherits_from_person():
    from models.person import Person

    user = User("Mary", "mary@example.com")

    assert isinstance(user, Person)


def test_user_rejects_empty_name():
    with pytest.raises(ValueError):
        User("", "john@example.com")


def test_user_rejects_invalid_email():
    with pytest.raises(ValueError):
        User("John", "invalid-email")


def test_user_starts_with_no_projects():
    user = User("Jane", "jane@example.com")

    assert user.projects == []


def test_user_to_dict():
    user = User("Peter", "peter@example.com")

    result = user.to_dict()

    assert result["name"] == "Peter"
    assert result["email"] == "peter@example.com"
    assert result["user_id"] == user.user_id
    assert result["project_ids"] == []
