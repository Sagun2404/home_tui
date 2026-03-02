from textual.screen import Screen
from textual.widgets import Input, Button, Static
from textual.containers import Vertical


class LoginScreen(Screen):

    def compose(self):
        yield Vertical(
            Static("Login"),
            Input(placeholder="Email", id="email"),
            Input(placeholder="Password", password=True, id="password"),
            Button("Login", id="login_btn"),
            Static("", id="msg"),
        )

    async def on_button_pressed(self, event: Button.Pressed):
        if event.button.id != "login_btn":
            return

        email = self.query_one("#email", Input).value
        password = self.query_one("#password", Input).value
        msg = self.query_one("#msg", Static)

        success = await self.app.auth.login(email, password)

        if success:
            msg.update("Login successful!")
            self.app.push_screen("home")
        else:
            msg.update("Invalid credentials")