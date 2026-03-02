from textual.screen import Screen
from textual.widgets import Button, Header, Footer
from textual.containers import Vertical


class ProjectDashboard(Screen):

    def __init__(self, project_id: str):
        super().__init__()
        self.project_id = project_id

    def compose(self):
        yield Header()

        with Vertical():
            yield Button("📄 SRS", id="srs")
            yield Button("🏗 Architecture", id="architecture")
            yield Button("🗺 Roadmap", id="roadmap")
            yield Button("⬅ Back", id="back")

        yield Footer()

    def on_button_pressed(self, event):
        if event.button.id == "back":
            self.app.pop_screen()

        elif event.button.id == "srs":
            self.app.push_screen("srs_screen")

        elif event.button.id == "architecture":
            self.app.push_screen("architecture_screen")

        elif event.button.id == "roadmap":
            self.app.push_screen("roadmap_screen")