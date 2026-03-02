from textual.screen import Screen
from textual.widgets import Input, TextArea, Button, Header, Footer
from textual.containers import Vertical
from project_store import ProjectStore
from project_dashboard import ProjectDashboard


class AddProjectScreen(Screen):

    def __init__(self):
        super().__init__()
        self.store = ProjectStore()

    def compose(self):
        yield Header()

        with Vertical():
            self.name_input = Input(placeholder="Project Name")
            yield self.name_input

            self.desc_input = TextArea(placeholder="Project Description")
            yield self.desc_input

            yield Button("Save", id="save_project")

        yield Footer()

    def on_button_pressed(self, event):
        if event.button.id == "save_project":

            name = self.name_input.value.strip()
            description = self.desc_input.text.strip()

            # Basic validation
            if not name:
                return

            # ✅ Save project
            new_project = self.store.add_project(name, description)

            # ✅ Refresh Home screen list
            home = self.app.get_screen("home")
            home.load_projects()

            # ✅ Close Add screen
            self.app.pop_screen()

            # ✅ Redirect to new project's dashboard
            self.app.push_screen(
                ProjectDashboard(new_project["id"])
            )