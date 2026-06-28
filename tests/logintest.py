import pytest
from selenium import webdriver

from pages.home_page import HomePage
from pages.loginpage import LoginPage

login_data = [
    ("bala@example.com", "Bala@1234", "My Account"),
    ("bala123", "Bala@1234", "Warning"),
    ("bala@example.com", "Wrong@123", "Warning"),
]


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.mark.regression
@pytest.mark.parametrize("email,password,expected", login_data)
def test_login_with_multiple_datasets(driver, email, password, expected):

    home = HomePage(driver)
    home.open()
    home.go_to_login()

    login = LoginPage(driver)
    login.enter_email(email)
    login.enter_password(password)
    login.click_login()

    print(f"\nTesting Login for: {email}")

    assert (
        expected in driver.page_source
    ), f"Expected '{expected}' not found for {email}"

    print(f"Login Test Passed for: {email}")
