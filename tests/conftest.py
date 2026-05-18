import os
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def api_session():
    print("\n[SETUP] Preparing API session")

    headers = {"x-api-key": "reqres_942285658c5b47a7a356a67c28dbec8b"}

    yield headers

    print("\n[TEARDOWN] Cleaning up API session")


@pytest.fixture(scope="session")
def base_url():
    return "https://reqres.in/api"


@pytest.fixture(scope="session")
def browser():

    print("\n[SETUP] Launching browser")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser

        print("\n[TEARDOWN] Closing browser")
        browser.close()


@pytest.fixture
def page(browser):
    context = browser.new_context()
    page = context.new_page()

    yield page

    context.close()


@pytest.fixture(scope="session")
def ui_base_url():
    return "https://the-internet.herokuapp.com"
