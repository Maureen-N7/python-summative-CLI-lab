

from models.person import Person


class User(Person):

    user_count = 0

    def __init__(self, name, email, user_id=None):

        super().__init__(name, email)

        if user_id is None:
            User.user_count += 1
            self.user_id = User.user_count
        else:
            self.user_id = user_id
            User.user_count = max(User.user_count, user_id)

        self.projects = []

    def add_project(self, project):
        if project not in self.projects:
            self.projects.append(project)

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
            "email": self.email,
            "project_ids": [
                project.project_id for project in self.projects
            ]
        }

    def __str__(self):
        return (
            f"User ID: {self.user_id}, "
            f"Name: {self.name}, "
            f"Email: {self.email}, "
            f"Projects: {len(self.projects)}"
        )

