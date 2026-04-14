"""
tests/test_logout.py
---------------------
Scenario 4 – Logout
"""

import pytest
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage


class TestLogout:

    def test_logout_redirects_to_login_page(self, auth_page):
        """
        GIVEN the user is on the Dashboard (already logged in)
        WHEN  they click the profile icon and choose Logout
        THEN  they should be redirected to the Login page
        """
        dashboard = DashboardPage(auth_page)
        assert dashboard.is_dashboard_visible(), (
            "Pre-condition failed: Dashboard not visible before logout."
        )

        dashboard.logout()

        # After logout the URL should contain /auth/login
        current_url = dashboard.get_current_url()
        assert "/auth/login" in current_url, (
            f"Expected redirect to login page, but current URL is: {current_url}"
        )

        # The login form should also be rendered
        login_page = LoginPage(auth_page)
        assert login_page.is_visible(LoginPage.USERNAME_INPUT), (
            "Username input not visible after logout — login page may not have loaded."
        )
