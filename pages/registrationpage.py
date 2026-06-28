from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

class RegistrationPage:
    first_name=(By.ID,"input-firstname")
    last_name=(By.ID,"input-lastname")
    email=(By.ID,"input-email")
    telephone=(By.ID,"input-telephone")
    password=(By.ID,"input-password")
    confirm_pass=(By.ID,"input-confirm")
    agree=(By.NAME,"agree")
    submit=(By.CSS_SELECTOR,"input[value='Continue']")
    success_msg=(By.CSS_SELECTOR,"div#content h1")

    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(driver,10)

    def fill_form(self,first,last,email,phone,password):
        self.wait.until(ec.presence_of_element_located(self.first_name)).send_keys(first)
        self.driver.find_element(self.last_name[0],self.last_name[1]).send_keys(last)
        self.driver.find_element(self.email[0],self.email[1]).send_keys(email)
        self.driver.find_element(self.telephone[0],self.telephone[1]).send_keys(phone)
        self.driver.find_element(self.password[0],self.password[1]).send_keys(password)
        self.driver.find_element(self.confirm_pass[0],self.confirm_pass[1]).send_keys(password)

    def agree_and_submit(self):
        self.driver.find_element(self.agree[0],self.agree[1]).click()
        self.driver.find_element(self.submit[0],self.submit[1]).click()

    def get_success_message(self):
        return self.wait.until(ec.presence_of_element_located(self.success_msg)).text