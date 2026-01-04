import pytest
from pages.md_dashboard_page import Dashboard
from pages.md_create_expense import ExpensePage

@pytest.mark.parametrize("title", ["Request 1", "Request 2"])
def test_create_expense_request(page, title):
    dashboard = Dashboard(page)
    expense_page = ExpensePage(page)

    dashboard.open_create_expense_request()
    expense_page.create_expense_request(title)
