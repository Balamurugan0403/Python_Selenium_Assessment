from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

class SearchResultsPage:
    product_names=(By.CSS_SELECTOR,"div.product-thumb h4 a")

    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(driver, 10)

    def get_product_names(self):
        elements=self.wait.until(ec.presence_of_all_elements_located(self.product_names))
        return [e.text for e in elements]