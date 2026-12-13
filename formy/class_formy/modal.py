from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Modal:
    def __init__(self,driver):
        self.driver = driver
        self.model_button = (By.ID,"modal-button")
        self.ok = (By.ID,"ok-button")

    def model(self):
        self.driver.find_element(*self.model_button).click()
        # self.driver.find_element(*self.ok).click()


    # def ok_button(self):
    #     self.driver.find_element(*self.ok).click()

    def ok_button(self):
        wait = WebDriverWait(self.driver, 10)
        button = wait.until(EC.element_to_be_clickable(self.ok))
        button.click()
    
        