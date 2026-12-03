from selenium.webdriver.common.by import By
import time

class Homepage:
    def __init__(self,driver):
        self.driver =driver
        self.add_to_cart =(By.ID,"add-to-cart-sauce-labs-backpack")

    def click_add_to_cart(self):
        self.driver.find_element(*self.add_to_cart).click()
        
