import httpx
import json
import os
from jose import jwt
from datetime import datetime, timezone

TOKEN_FILE = "token_store.json"


class AuthClient:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.access_token = None
        self.refresh_token = None

        self._load_tokens()

    # -----------------------
    # FILE STORAGE
    # -----------------------
    def _save_tokens(self):
        with open(TOKEN_FILE, "w") as f:
            json.dump({
                "access_token": self.access_token,
                "refresh_token": self.refresh_token
            }, f)

    def _load_tokens(self):
        if not os.path.exists(TOKEN_FILE):
            return

        with open(TOKEN_FILE, "r") as f:
            data = json.load(f)
            self.access_token = data.get("access_token")
            self.refresh_token = data.get("refresh_token")

    def _clear_tokens(self):
        if os.path.exists(TOKEN_FILE):
            os.remove(TOKEN_FILE)

    # -----------------------
    # LOGIN
    # -----------------------
    async def login(self, email: str, password: str):
        async with httpx.AsyncClient() as client:
            res = await client.post(
                f"{self.base_url}/login",
                json={"username": email, "password": password},
            )

            if res.status_code != 200:
                return False

            data = res.json()
            self.access_token = data["access_token"]
            self.refresh_token = data["refresh_token"]

            self._save_tokens()
            return True

    # -----------------------
    # IS LOGGED IN
    # -----------------------
    def is_logged_in(self):
        return self.refresh_token is not None

    # -----------------------
    # CHECK EXPIRY
    # -----------------------
    def _is_access_expired(self):
        if not self.access_token:
            return True

        payload = jwt.get_unverified_claims(self.access_token)
        exp = payload["exp"]
        exp_time = datetime.fromtimestamp(exp, tz=timezone.utc)

        return exp_time < datetime.now(timezone.utc)

    # -----------------------
    # REFRESH
    # -----------------------
    async def refresh(self):
        if not self.refresh_token:
            return False

        async with httpx.AsyncClient() as client:
            res = await client.post(
                f"{self.base_url}/refresh",
                json={"refresh_token": self.refresh_token},
            )

            if res.status_code != 200:
                self.logout()
                return False

            self.access_token = res.json()["access_token"]
            self._save_tokens()
            return True

    # -----------------------
    # AUTO ENSURE VALID TOKEN
    # -----------------------
    async def ensure_valid_token(self):
        if self._is_access_expired():
            return await self.refresh()
        return True

    # -----------------------
    # PROTECTED REQUEST
    # -----------------------
    async def get_protected(self):
        valid = await self.ensure_valid_token()
        if not valid:
            raise Exception("Session expired")

        async with httpx.AsyncClient() as client:
            res = await client.get(
                f"{self.base_url}/protected",
                headers={"Authorization": f"Bearer {self.access_token}"},
            )

            if res.status_code == 401:
                self.logout()
                raise Exception("Session expired")

            return res.json()

    # -----------------------
    # LOGOUT
    # -----------------------
    def logout(self):
        self.access_token = None
        self.refresh_token = None
        self._clear_tokens()