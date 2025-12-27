import re
from pages.md_login_page import LoginPage
from pages.md_dashboard_page import Dashboard


def test_login(page):
    login_page=LoginPage(page)
    dashboard=Dashboard(page)
    
    login_page.url()
    login_page.login("cheeziousapcreator2@mealdynamics.com","123456")
    login_page.select_role("AP Creator")
    page.wait_for_timeout(1000)
    #dashboard.verify_dashboard_links()
    page.context.storage_state(path="storage_state.json")