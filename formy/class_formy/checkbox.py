from selenium.webdriver.common.by import By

class Checkbox:
    def __init__(self,driver):
        self.driver = driver
        self.checkbox1 = (By.ID,"checkbox-1")
        self.checkbox2 = (By.ID,"checkbox-2")
        self.checkbox3 = (By.ID,"checkbox-3")

    def click_checkbox1(self):
        self.driver.find_element(*self.checkbox1).click()

    def click_checkbox2(self):
        self.driver.find_element(*self.checkbox2).click()

    def click_checkbox3(self):
        self.driver.find_element(*self.checkbox3).click()