from textual.app import App
from auth_client import AuthClient
from login_screen import LoginScreen
from home_screen import HomeScreen
from add_project import AddProjectScreen


class MyApp(App):

    def __init__(self):
        super().__init__()
        self.auth = AuthClient("http://127.0.0.1:8000")

    async def on_mount(self):
        # Install reusable screens
        self.install_screen(HomeScreen(), name="home")
        self.install_screen(AddProjectScreen(), name="add_project")

        # Login check
        if self.auth.is_logged_in():
            refreshed = await self.auth.ensure_valid_token()
            if refreshed:
                self.push_screen("home")
                return

        self.push_screen(LoginScreen())


if __name__ == "__main__":
    MyApp().run()