from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

class LoginPage:
    email_field =(By.ID,"input-email")
    password_field=(By.ID,"input-password")
    login_btn =(By.CSS_SELECTOR,"input[value='Login']")

    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(driver, 10)

    def enter_email(self,email):
        self.wait.until(ec.presence_of_element_located(self.email_field)).send_keys(email)

    def enter_password(self,password):
        self.driver.find_element(self.password_field[0], self.password_field[1]).send_keys(password)

    def click_login(self):
        self.driver.find_element(self.login_btn[0], self.login_btn[1]).click()