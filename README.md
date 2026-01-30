# API Tests (Pytest + Requests)

This project contains automated API and UI tests written in Python using Pytest.

API tests are implemented with the Requests library.
UI test is implemented with Playwright in synchronous mode.

---

## Technologies
- Python
- Pytest
- Requests
- Playwright (sync_api)

---

## Project Structure

MyPythonProject2/
tests/
api/
test_get_user_api.py
test_post_user_api.py
test_put_user_api.py
test_delete_user_api.py
ui/
test_login.py
conftest.py
requirements.txt
README.md


## API Tests

API tests cover the following HTTP methods for the Reqres test API:

- GET
- POST
- PUT
- DELETE

Base endpoint: https://reqres.in/api/users/2
An API key is required for POST, PUT and DELETE requests.
For training purposes, a default API key is defined in `conftest.py`.

## UI Test

The UI test covers a basic login scenario on the following page:
https://the-internet.herokuapp.com/login

Test scenario:
- Open login page
- Enter username and password
- Click Login button
- Verify that a success message is displayed

Clear and robust locators are used (based on element IDs).

Run Tests
Run API tests:
 pytest -s -v api_tests

Run UI tests:
pytest -s -v tests/ui

## Review
This project is submitted for code review.











