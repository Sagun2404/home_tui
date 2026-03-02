import json
import os
import uuid

FILE = "projects.json"


class ProjectStore:

    def __init__(self):
        if not os.path.exists(FILE):
            with open(FILE, "w") as f:
                json.dump([], f)

    def load(self):
        with open(FILE, "r") as f:
            return json.load(f)

    def save(self, projects):
        with open(FILE, "w") as f:
            json.dump(projects, f, indent=2)

    def add_project(self, name, description):
        projects = self.load()

        new_project = {
            "id": str(uuid.uuid4()),
            "name": name,
            "description": description
        }

        projects.append(new_project)
        self.save(projects)

        return new_project