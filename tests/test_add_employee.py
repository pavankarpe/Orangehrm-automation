"""
tests/test_add_employee.py
---------------------------
Optional Scenario – Add Employee
Skipped automatically when marked with @pytest.mark.optional
Run explicitly with:  pytest tests/test_add_employee.py -v
"""

import pytest
from pages.pim_page import PIMPage


@pytest.mark.optional
class TestAddEmployee:

    def test_add_new_employee(self, auth_page):
        """
        GIVEN the user is logged in
        WHEN  they go to PIM → Add Employee, fill in basic details, and save
        THEN  the browser should redirect to the employee's personal details page
              (indicating the record was created successfully)
        """
        pim = PIMPage(auth_page)
        pim.navigate_to_pim()
        pim.click_add_employee()

        # Fill only mandatory fields (First Name + Last Name)
        pim.fill_employee_details(
            first_name="Test",
            last_name="Playwright"
        )
        pim.save_employee()

        assert pim.is_save_successful(), (
            "After saving a new employee, expected redirect to personal details page."
        )
