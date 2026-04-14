"""
tests/test_login.py
-------------------
Scenario 1 – Valid Login
Scenario 2 – Invalid Login
"""

import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


class TestLogin:

    # ── Scenario 1: Valid Login ───────────────────────────────────────────────
    def test_valid_login_shows_dashboard(self, page):
        """
        GIVEN the OrangeHRM login page
        WHEN  valid credentials (Admin / admin123) are entered
        THEN  the Dashboard page should be visible
        """
        login_page = LoginPage(page)
        login_page.login("Admin", "admin123")

        page.wait_for_url("**/dashboard/index", timeout=15_000)

        dashboard = DashboardPage(page)
        assert dashboard.is_dashboard_visible(), (
            "Dashboard heading not found after valid login."
        )

    # ── Scenario 2: Invalid Login ─────────────────────────────────────────────
    def test_invalid_login_shows_error(self, page):
        """
        GIVEN the OrangeHRM login page
        WHEN  incorrect credentials are entered
        THEN  an error alert should appear with appropriate message
        """
        login_page = LoginPage(page)
        login_page.login("Admin", "wrong_password_123")

        assert login_page.is_error_visible(), (
            "No error message shown after invalid login attempt."
        )

        error_text = login_page.get_error_message()
        assert "Invalid credentials" in error_text, (
            f"Unexpected error text: '{error_text}'"
        )

    def test_empty_credentials_shows_required_error(self, page):
        """
        GIVEN the OrangeHRM login page
        WHEN  the login button is clicked with empty fields
        THEN  'Required' validation messages should appear
        """
        login_page = LoginPage(page)
        login_page.click_login()

        required_messages = page.locator(".oxd-input-field-error-message")
        required_messages.first.wait_for(state="visible", timeout=5_000)

        assert required_messages.count() >= 2, (
            "Expected at least 2 'Required' messages for empty username and password."
        )
