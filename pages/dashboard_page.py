"""
pages/dashboard_page.py
-----------------------
Page Object for the OrangeHRM Dashboard (post-login landing page).
"""

from utils.base_page import BasePage
from playwright.sync_api import Page


class DashboardPage(BasePage):
    # ── Selectors ─────────────────────────────────────────────────────────────
    DASHBOARD_HEADER    = "h6.oxd-text--h6"               # "Dashboard" breadcrumb
    USER_DROPDOWN       = "li.oxd-userdropdown"            # profile icon in top-right
    LOGOUT_LINK         = "//a[normalize-space()='Logout']"  # inside dropdown

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # ── State queries ─────────────────────────────────────────────────────────
    def is_dashboard_visible(self) -> bool:
        """Return True when the Dashboard heading is present."""
        return self.is_visible(self.DASHBOARD_HEADER)

    # ── Actions ───────────────────────────────────────────────────────────────
    def logout(self) -> None:
        """Click the profile dropdown, then click Logout."""
        self.click(self.USER_DROPDOWN)
        self.click(f"xpath={self.LOGOUT_LINK}")
        self.wait_for_url_contains("/auth/login")
