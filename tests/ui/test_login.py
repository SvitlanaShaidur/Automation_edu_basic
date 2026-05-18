from playwright.sync_api import expect
import pytest


def test_login_success(page, ui_base_url):
    page.goto(f"{ui_base_url}/login")
    page.locator("#username").fill("tomsmith")
    page.locator("#password").fill("SuperSecretPassword!")
    page.locator("button[type='submit']").click()

    success_message = page.locator("#flash")

    expect(success_message).to_be_visible()
    expect(success_message).to_contain_text("You logged into a secure area!")
