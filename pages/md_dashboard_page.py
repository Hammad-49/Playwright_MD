from playwright.sync_api import Page

class Dashboard:

    CREATE_EXPENSE_URL = "https://app.mealdynamics.com/expenses/new"
    CREATE_AP_URL= "https://uat.mealdynamics.com/accounts-payable/new"

    def __init__(self, page: Page):
        self.page = page

    def open_create_expense_request(self):
        self.page.goto(self.CREATE_EXPENSE_URL)

    def open_create_ap_request(self):
        self.page.goto(self.CREATE_AP_URL)