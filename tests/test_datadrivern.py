import re
from playwright.sync_api import Page, expect
import pytest
def get_csv_data():
    import csv  
    data = []
    with open("./test_data/data.csv", newline='') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            data.append(row)
        return data

@pytest.mark.parametrize(
    "email,password",get_csv_data())
    # [
    #     ("user1084@mealdynamics.com", "123456"),
    #     ("user1081@mealdynamics.com", "123457"),
    # ],


def test_example(page: Page, email: str, password: str) -> None:
    page.goto("https://uat.mealdynamics.com/login")
    page.get_by_role("textbox", name="Enter email address").click()
    page.get_by_role("textbox", name="Enter email address").fill(email)
    page.get_by_role("textbox", name="Enter password").click()
    page.get_by_role("textbox", name="Enter password").fill(password)
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="Employee").click()
    expect(page.locator("a").filter(has_text="Dashboards")).to_be_visible()

