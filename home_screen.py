from textual.screen import Screen
from textual.widgets import Header, Footer, Button, ListView, ListItem, Static
from textual.containers import Vertical
from project_store import ProjectStore
from project_dashboard import ProjectDashboard


class HomeScreen(Screen):

    def __init__(self):
        super().__init__()
        self.store = ProjectStore()

    def compose(self):
        yield Header()

        with Vertical():
            yield Button("➕ Add Project", id="add_project")
            self.project_list = ListView()
            yield self.project_list

        yield Footer()

    def on_mount(self):
        self.load_projects()

    def load_projects(self):
        projects = self.store.load()

        self.project_list.clear()

        for p in projects:
            item = ListItem(Static(p["name"]))
            item.project_id = p["id"]   # attach project id to item
            self.project_list.append(item)

    def on_list_view_selected(self, event):
        project_id = event.item.id

        # Direct redirect to dashboard
        self.app.push_screen(
            ProjectDashboard(project_id)
        )

    def on_button_pressed(self, event):
        if event.button.id == "add_project":
            self.app.push_screen("add_project")