import pytest

def test_login_success(page):

    page.goto("https://the-internet.herokuapp.com/login")
    page.locator("#username").fill("tomsmith")
    page.locator("#password").fill("SuperSecretPassword!")
    page.locator("button[type='submit']").click()

    success_message = page.locator("#flash")
    assert success_message.is_visible()


    assert "You logged into a secure area!" in success_message.inner_text()
