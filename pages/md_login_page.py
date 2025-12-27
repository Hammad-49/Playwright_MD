from playwright.sync_api import Page

class LoginPage:
    URL = "https://uat.mealdynamics.com/login"

    def __init__(self, page:Page):
        self.page = page
        self.email_input = page.get_by_role("textbox", name="Enter email address")
        self.password_input = page.get_by_role("textbox", name="Enter password")
        self.login_button = page.get_by_role("button", name="Login")
        
        # Role buttons (store centrally)
        self.role_buttons = {
            "SDO": page.get_by_role("button", name="Sr. Director Operations"),
            "DO": page.get_by_role("button", name="Director Operations"),
            "VP": page.get_by_role("button", name="Vice President"),
            "Emp": page.get_by_role("button", name="Employee"),
            "Exp Initiator": page.get_by_role("button", name="Expense Initiator"),
            "C Admin": page.get_by_role("button", name="Company Admin"),
            "AP Creator": page.get_by_role("button", name="AP Creator"),
            "AP1": page.get_by_role("button", name="AP Manager1"),
            "AP2": page.get_by_role("button", name="AP Manager2"),
            "Sys Admin": page.get_by_role("button", name="System Admin"),
            "Auditor1": page.get_by_role("button", name="Auditor1"),
            "Auditor2": page.get_by_role("button", name="Auditor2"),
        }
    def url(self):
            self.page.goto(self.URL)

    def login(self, email:str, password:str):
            self.email_input.fill(email)
            self.password_input.fill(password)
            self.login_button.click()
        
    def select_role(self, role:str):
            self.role_buttons[role].click()