from selenium.webdriver.common.by import By
import time

class Addremove:
    def __init__(self,driver):
        self.driver = driver
        self.backpack = (By.ID,"add-to-cart-sauce-labs-backpack")
        self.bikelight= (By.ID,"add-to-cart-sauce-labs-bike-light")
        self.tshirt =(By.ID,"add-to-cart-sauce-labs-bolt-t-shirt")
        self.jacket= (By.ID,"add-to-cart-sauce-labs-fleece-jacket")
        self.onsie =(By.ID,"add-to-cart-sauce-labs-onesie")
        self.removebag = (By.ID,"remove-sauce-labs-backpack")
        self.removelight =(By.ID,"remove-sauce-labs-bike-light")

    def back_pack(self):
        self.driver.find_element(*self.backpack).click()
        # time.sleep(2)

    def bike_light(self):
        self.driver.find_element(*self.bikelight).click()
        # time.sleep(2)

    def t_shirt(self):
        self.driver.find_element(*self.tshirt).click()
        # time.sleep(2)

    def jakcet(self):
        self.driver.find_element(*self.jacket).click()
        # time.sleep(2)

    def onsie_item(self):
        self.driver.find_element(*self.onsie).click()
        # time.sleep(2)

    def remove_bag(self):
        self.driver.find_element(*self.removebag).click()
        # time.sleep(2)

    def remove_light(self):
        self.driver.find_element(*self.removelight).click()
        time.sleep(2)
