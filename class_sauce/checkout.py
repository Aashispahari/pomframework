from selenium.webdriver.common.by import By


class Checkout:

    def __init__(self,driver):
        self.driver = driver
        self.checkout = (By.ID,"checkout")
        self.continueshopping = (By.ID,"continue-shopping")

    def to_checkout(self):
        self.driver.find_element(*self.checkout).click()

    def continue_shopping(self):
        self.driver.find_element(*self.continueshopping).click()