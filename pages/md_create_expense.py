# pages/md_expense_page.py
from pathlib import Path
from playwright.sync_api import Page
import time

class ExpensePage:

    def __init__(self, page: Page):
        self.page = page

    def create_expense_request(self, title: str):
        self.page.get_by_role("textbox", name="Enter request title").fill(title)
        self.page.get_by_placeholder("Select date").first.click()
        self.page.get_by_text("May").click()
        self.page.get_by_role("button", name="Yes").click()

        self.page.get_by_role("textbox", name="e.g. INV76523").fill("inv343")
        self.page.locator(".custom-flex > .input-group > .input-group-append > .input-group-text > .ri-calendar-line").click()
        self.page.get_by_text("25", exact=True).click()

        self.page.locator(".ng-arrow-wrapper").first.click()
        self.page.get_by_role("option", name="Regression Store").get_by_role("checkbox").check()
        self.page.wait_for_timeout(1000)

        self.page.locator(".custom-placeholder-align.custom-scroll-ng-select.ng-select-multiple.ng-select-searchable.ng-select-clearable.ng-select.ng-untouched.ng-pristine > .ng-select-container > .ng-arrow-wrapper").click()
        self.page.wait_for_timeout(1000)
        self.page.get_by_role("option", name="1261").get_by_role("checkbox").check()
        

        self.page.locator(".truncate-select > .ng-select-container > .ng-arrow-wrapper").click()
        self.page.get_by_role("option", name="Freezer").click()

        self.page.get_by_placeholder("$").fill("100")
        self.page.get_by_role("button", name="Unpaid").click()
    

        self.page.locator(".form-control.cursor-pointer").click()
        self.page.locator("input[type='file']").set_input_files(
            Path(r"C:\Users\hp\Downloads\auto.png")
        )
        self.page.wait_for_timeout(2000)

        self.page.get_by_role("button", name="Add Item").click()
        self.page.wait_for_timeout(1000)
        self.page.get_by_role("button", name="Create").scroll_into_view_if_needed()
        with self.page.expect_navigation(url="**/expenses/list**"):
            self.page.get_by_role("button", name="Create").click()
