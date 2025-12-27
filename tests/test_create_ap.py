import pytest
from pages.md_create_ap import APCreatePage
from pages.md_dashboard_page import Dashboard

# Generate dynamic titles & invoices
requests_data = [(f"Request {i}", f"Invoice {i}") for i in range(70, 72)]  # Example: 5 parallel runs

@pytest.mark.parametrize("title,invoice", requests_data)
def test_create_ap_request(page, title, invoice):
    dashboard = Dashboard(page)
    AP_page = APCreatePage(page)

    dashboard.open_create_ap_request()
    AP_page.create_ap_request(title, invoice)
