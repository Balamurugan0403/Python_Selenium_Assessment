from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

class HomePage:
    my_account=(By.XPATH, "//span[text()='My Account']")
    register=(By.XPATH, "//a[text()='Register']")
    login =(By.XPATH, "//a[text()='Login']")

    def __init__(self, driver):
        self.driver=driver
        self.wait=WebDriverWait(driver, 10)

    def open(self):
        self.driver.get("https://tutorialsninja.com/demo")

    def go_to_register(self):
        self.wait.until(ec.element_to_be_clickable(self.my_account)).click()
        self.wait.until(ec.element_to_be_clickable(self.register)).click()

    def go_to_login(self):
        self.wait.until(ec.element_to_be_clickable(self.my_account)).click()
        self.wait.until(ec.element_to_be_clickable(self.login)).click()