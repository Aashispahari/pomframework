from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
import time

class Cart:
    def __init__(self, driver):
        self.driver = driver
        # self.wait = WebDriverWait(driver, 10)
        self.cart = (By.XPATH,"//*[@id='shopping_cart_container']/a")

    def to_cart(self):
        self.driver.find_element(*self.cart).click()
        time.sleep(2)