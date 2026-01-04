import pytest
from playwright.sync_api import sync_playwright
from pathlib import Path

STORAGE_STATE = Path("storage_state.json")

@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p

@pytest.fixture(scope="session")
def browser(playwright_instance):
    browser = playwright_instance.chromium.launch(headless=False)
    yield browser
    browser.close()

@pytest.fixture
def page(browser):
    # Use stored login ONLY if it exists
    if STORAGE_STATE.exists():
        context = browser.new_context(storage_state=STORAGE_STATE)
    else:
        context = browser.new_context()

    page = context.new_page()
    yield page

    # ❌ DO NOT save storage_state here
    context.close()
