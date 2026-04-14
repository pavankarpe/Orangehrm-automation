"""
utils/base_page.py
------------------
Base class with reusable low-level helpers shared by all Page Objects.
Every Page Object inherits from this class so common actions (click, fill,
wait-for-element, etc.) are written once and reused everywhere.
"""

from playwright.sync_api import Page, Locator


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    # ── Navigation ────────────────────────────────────────────────────────────
    def navigate(self, url: str) -> None:
        self.page.goto(url)

    def get_current_url(self) -> str:
        return self.page.url

    # ── Element helpers ───────────────────────────────────────────────────────
    def get_element(self, selector: str) -> Locator:
        return self.page.locator(selector)

    def click(self, selector: str) -> None:
        """Wait for element to be visible, then click."""
        locator = self.page.locator(selector)
        locator.wait_for(state="visible", timeout=10_000)
        locator.click()

    def fill(self, selector: str, text: str) -> None:
        """Clear field and type text."""
        locator = self.page.locator(selector)
        locator.wait_for(state="visible", timeout=10_000)
        locator.clear()
        locator.fill(text)

    def get_text(self, selector: str) -> str:
        locator = self.page.locator(selector)
        locator.wait_for(state="visible", timeout=10_000)
        return locator.inner_text()

    def is_visible(self, selector: str, timeout: int = 10_000) -> bool:
        try:
            self.page.locator(selector).wait_for(state="visible", timeout=timeout)
            return True
        except Exception:
            return False

    def wait_for_url_contains(self, fragment: str, timeout: int = 15_000) -> None:
        self.page.wait_for_url(f"**{fragment}**", timeout=timeout)
