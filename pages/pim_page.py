"""
pages/pim_page.py
-----------------
Page Object for the PIM (Personnel Information Management) module.
"""

from utils.base_page import BasePage
from playwright.sync_api import Page


class PIMPage(BasePage):

    # ── Selectors ─────────────────────────────────────────────────────────────
    PIM_NAV_LINK        = "//span[normalize-space()='PIM']"

    SEARCH_NAME_INPUT   = "(//input[@placeholder='Type for hints...'])[1]"
    SEARCH_BUTTON       = "//button[normalize-space()='Search']"

    # ✅ FIX: target actual data rows, not the always-present table body
    RESULT_ROWS         = ".oxd-table-body .oxd-table-row--with-border"
    NO_RECORDS_SPAN     = "//span[normalize-space()='No Records Found']"

    # Loading spinner — appears while results are being fetched
    LOADING_SPINNER     = ".oxd-loading-spinner"

    # Add Employee
    ADD_EMPLOYEE_BUTTON = "//button[normalize-space()='Add']"
    FIRST_NAME_INPUT    = "//input[@name='firstName']"
    LAST_NAME_INPUT     = "//input[@name='lastName']"
    SAVE_BUTTON         = "//button[normalize-space()='Save']"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    # ── Navigation ────────────────────────────────────────────────────────────
    def navigate_to_pim(self) -> None:
        self.click(f"xpath={self.PIM_NAV_LINK}")
        self.wait_for_url_contains("/pim/viewEmployeeList")

    # ── Search ────────────────────────────────────────────────────────────────
    def search_employee(self, name: str) -> None:
        self.fill(self.SEARCH_NAME_INPUT, name)
        self.page.wait_for_timeout(600)          # let typeahead settle
        self.click(f"xpath={self.SEARCH_BUTTON}")

        # ✅ FIX: wait for spinner to appear then disappear (robust sync point)
        try:
            self.page.locator(self.LOADING_SPINNER).wait_for(
                state="visible", timeout=3_000
            )
            self.page.locator(self.LOADING_SPINNER).wait_for(
                state="hidden", timeout=15_000
            )
        except Exception:
            # Spinner may be too fast to catch — that's fine, results are ready
            pass

        # Extra buffer for table re-render
        self.page.wait_for_timeout(800)

    def get_result_row_count(self) -> int:
        rows = self.page.locator(self.RESULT_ROWS)
        return rows.count()

    def are_results_visible(self) -> bool:
        """True when at least one data row is present in the results table."""
        try:
            locator = self.page.locator(self.RESULT_ROWS)
            locator.first.wait_for(state="visible", timeout=10_000)
            return locator.count() >= 1
        except Exception:
            return False

    def is_no_records_displayed(self) -> bool:
        return self.is_visible(f"xpath={self.NO_RECORDS_SPAN}", timeout=8_000)

    # ── Add Employee ──────────────────────────────────────────────────────────
    def click_add_employee(self) -> None:
        self.click(f"xpath={self.ADD_EMPLOYEE_BUTTON}")
        self.wait_for_url_contains("/pim/addEmployee")

    def fill_employee_details(self, first_name: str, last_name: str) -> None:
        self.fill(f"xpath={self.FIRST_NAME_INPUT}", first_name)
        self.fill(f"xpath={self.LAST_NAME_INPUT}", last_name)

    def save_employee(self) -> None:
        self.click(f"xpath={self.SAVE_BUTTON}")

    def is_save_successful(self) -> bool:
        try:
            self.wait_for_url_contains("/pim/viewPersonalDetails")
            return True
        except Exception:
            return False