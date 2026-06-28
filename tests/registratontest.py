import pytest
import random
import string
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from pages.home_page import HomePage
from pages.registrationpage import RegistrationPage

url="https://tutorialsninja.com/demo"

@pytest.fixture()
def driver():
    driver=webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def generate_email():
    random_part=''.join(random.choices(string.ascii_lowercase,k=6))
    return f"bala_{random_part}@example.com"

@pytest.mark.smoke
def test_new_user_registration(driver):
    home=HomePage(driver)
    home.open()
    home.go_to_register()
    reg=RegistrationPage(driver)
    reg.fill_form("Bala","Kumar",generate_email(),"9876543210","Bala@1234")
    reg.agree_and_submit()
    heading=reg.get_success_message()
    print("\nRegistration heading:",heading)
    assert "Your Account Has Been Created!" in heading,f"Registration failed:{heading}"