import re
from pages.md_login_page import LoginPage
from pages.md_dashboard_page import Dashboard
from pathlib import Path


def test_login(page):
    login_page=LoginPage(page)
    dashboard=Dashboard(page)
    
    login_page.url()
    login_page.login("user1084@mealdynamics.com","123456")
    login_page.select_role("SDO")
    page.locator("span", has_text="Expenses").click()
    page.locator("text=Create Expense Request").click(force=True)

    page.get_by_role("textbox", name="Enter request title").click()

    page.get_by_role("textbox", name="Enter request title").fill("Request 1")

    page.locator("form").filter(has_text="Request Details Enter Request").get_by_placeholder("Select date").click()

    page.get_by_text("May").click()

    page.get_by_role("button", name="Yes").click()

    page.get_by_role("textbox", name="e.g. INV76523").fill("inv343")

    page.locator(".custom-flex > .input-group > .input-group-append > .input-group-text > .ri-calendar-line").click()

    page.get_by_text("25", exact=True).click()

    page.locator(".ng-arrow-wrapper").first.click()

    page.get_by_role("option", name="Regression Store").get_by_role("checkbox").check()
    page.wait_for_timeout(1000)

    page.locator(".custom-placeholder-align.custom-scroll-ng-select.ng-select-multiple.ng-select-searchable.ng-select-clearable.ng-select.ng-untouched.ng-pristine > .ng-select-container > .ng-arrow-wrapper").click()
    page.wait_for_timeout(1000)

    page.get_by_role("option", name="1261").get_by_role("checkbox").check()
    page.locator(".truncate-select > .ng-select-container > .ng-arrow-wrapper").click()

    page.get_by_role("option", name="Freezer").click()

    page.get_by_placeholder("$").fill("100")

    page.get_by_role("button", name="Unpaid").click()

    page.locator(".form-control.cursor-pointer").click()
    page.wait_for_timeout(1000)

    page.locator("input[type='file']").set_input_files(
    Path(r"C:\Users\hp\Downloads\auto.png"))

    page.get_by_role("button", name="Add Item").click()

    page.get_by_role("button", name="Create").click()
    page.sleep(3000)
