

class Task:

    # Class attribute shared by all Task objects
    task_count = 0

    def __init__(self, title, project, assigned_to=None, task_id=None, status="Pending"):

        # Generate a new ID or preserve an existing one
        if task_id is None:
            Task.task_count += 1
            self.task_id = Task.task_count
        else:
            self.task_id = task_id
            Task.task_count = max(Task.task_count, task_id)

        self.title = title
        self.status = status
        self.project = project

        # A task can have multiple contributors
        self.assigned_to = []

        if assigned_to:
            for user in assigned_to:
                self.assign_user(user)

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value or not value.strip():
            raise ValueError("Task title cannot be empty.")
        self._title = value.strip()

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        allowed_statuses = ["Pending", "In Progress", "Completed"]

        if value not in allowed_statuses:
            raise ValueError("Invalid task status.")

        self._status = value

    def assign_user(self, user):
        if user not in self.assigned_to:
            self.assigned_to.append(user)

    def mark_complete(self):
        self.status = "Completed"

    def to_dict(self):
        return {
            "task_id": self.task_id,
            "title": self.title,
            "status": self.status,
            "project_id": self.project.project_id,
            "assigned_to": [
                user.user_id for user in self.assigned_to
            ]
        }

    def __str__(self):
        contributors = ", ".join(
            user.name for user in self.assigned_to
        ) or "Unassigned"

        return (
            f"Task ID: {self.task_id}, "
            f"Title: {self.title}, "
            f"Status: {self.status}, "
            f"Contributors: {contributors}"
        )
