from selenium.webdriver.common.by import By
import time


class Details:

    def __init__(self,driver):
        self.driver = driver
        self.firstname = (By.ID,"first-name")
        self.lastname = (By.ID,"last-name")
        self.postcode = (By.ID,"postal-code")
        self.checkout = (By.ID,"continue")
        self.cancel = (By.ID,"cancel")

    def valid_checkout_details(self,firstname,lastname,postcode):
        self.driver.find_element(*self.firstname).send_keys(firstname)
        time.sleep(2)
        self.driver.find_element(*self.lastname).send_keys(lastname)
        time.sleep(2)
        self.driver.find_element(*self.postcode).send_keys(postcode)
        time.sleep(2)

    def to_checkout(self):
        self.driver.find_element(*self.checkout).click()

    def to_cancel(self):
        self.driver.find_element(*self.cancel).click()
       
        