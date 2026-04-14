"""
pages/login_page.py
-------------------
Page Object for the OrangeHRM login screen.
Encapsulates all selectors and actions related to login so tests stay
clean and maintainable.
"""

from utils.base_page import BasePage
from playwright.sync_api import Page


class LoginPage(BasePage):
    # ── Selectors ─────────────────────────────────────────────────────────────
    USERNAME_INPUT = "input[name='username']"
    PASSWORD_INPUT = "input[name='password']"
    LOGIN_BUTTON   = "button[type='submit']"
    ERROR_MESSAGE  = ".oxd-alert-content-text"   # shown on invalid credentials

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # ── Actions ───────────────────────────────────────────────────────────────
    def enter_username(self, username: str) -> None:
        self.fill(self.USERNAME_INPUT, username)

    def enter_password(self, password: str) -> None:
        self.fill(self.PASSWORD_INPUT, password)

    def click_login(self) -> None:
        self.click(self.LOGIN_BUTTON)

    def login(self, username: str, password: str) -> None:
        """One-shot convenience method: fill credentials and submit."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    # ── Assertions / state queries ────────────────────────────────────────────
    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_visible(self) -> bool:
        return self.is_visible(self.ERROR_MESSAGE)
