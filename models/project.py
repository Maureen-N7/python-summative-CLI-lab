

from datetime import datetime


class Project:

    # Class attribute shared by all Project objects
    project_count = 0

    def __init__(self, title, description, due_date, owner, project_id=None):

        # Generate a new ID or preserve an existing one
        if project_id is None:
            Project.project_count += 1
            self.project_id = Project.project_count
        else:
            self.project_id = project_id
            Project.project_count = max(Project.project_count, project_id)

        self.title = title
        self.description = description
        self.due_date = due_date
        self.owner = owner
        self.tasks = []

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value or not value.strip():
            raise ValueError("Project title cannot be empty.")
        self._title = value.strip()

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if not value or not value.strip():
            raise ValueError("Project description cannot be empty.")
        self._description = value.strip()

    @property
    def due_date(self):
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        try:
            datetime.strptime(value, "%Y-%m-%d")
        except (ValueError, TypeError):
            raise ValueError("Due date must use YYYY-MM-DD format.")
        self._due_date = value

    def add_task(self, task):
        if task not in self.tasks:
            self.tasks.append(task)

    def to_dict(self):
        return {
            "project_id": self.project_id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "owner_id": self.owner.user_id,
            "task_ids": [
                task.task_id for task in self.tasks
            ]
        }

    def __str__(self):
        return (
            f"Project ID: {self.project_id}, "
            f"Title: {self.title}, "
            f"Description: {self.description}, "
            f"Due Date: {self.due_date}, "
            f"Owner: {self.owner.name}, "
            f"Tasks: {len(self.tasks)}"
        )
