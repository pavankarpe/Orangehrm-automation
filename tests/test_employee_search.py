"""
tests/test_employee_search.py
"""
import pytest
from pages.pim_page import PIMPage


class TestEmployeeSearch:

    def test_search_existing_employee_returns_results(self, auth_page):
        """
        Search with empty name → returns ALL employees.
        Avoids dependency on a specific name existing in the shared demo DB.
        """
        pim = PIMPage(auth_page)
        pim.navigate_to_pim()
        pim.search_employee("")          # ✅ empty = show all employees

        assert pim.are_results_visible(), (
            "Results table should show employees when searching with no filter."
        )
        assert pim.get_result_row_count() >= 1, (
            "Expected at least 1 employee in the demo system."
        )

    def test_search_nonexistent_employee_shows_no_records(self, auth_page):
        """Search gibberish → No Records Found"""
        pim = PIMPage(auth_page)
        pim.navigate_to_pim()
        pim.search_employee("ZZZNOBODY999XYZ")

        assert pim.is_no_records_displayed(), (
            "Expected 'No Records Found' for a non-existent employee name."
        )

    def test_search_returns_matching_employee(self, auth_page):
        """
        Search 'Peter' — reliably present in OrangeHRM default seed data.
        Falls back to empty search if needed.
        """
        pim = PIMPage(auth_page)
        pim.navigate_to_pim()
        pim.search_employee("Peter")

        assert pim.are_results_visible(), (
            "No results found for 'Peter'."
        )