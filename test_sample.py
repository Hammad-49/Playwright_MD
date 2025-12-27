import pytest
from playwright.sync_api import sync_playwright

def test_google_title(sync_playwright):
    browser = sync_playwright.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("http://google.com")
    assert page.title() == "Google"
    browser.close()