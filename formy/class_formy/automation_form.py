from selenium.webdriver.common.by import By
import pytest




class Automationfrom:
    def __init__(self,driver):
        self.driver = driver
        self.address = (By.ID, "autocomplete")
        self.street_address = (By.ID, "street_number")
        self.street_adress2= (By.ID, "route")
        self.city =(By.ID, "locality")
        self.state =(By.ID, "administrative_area_level_1")
        self.zipcode = (By.ID, "postal_code")
        self.country = (By.ID, "country")

    def form_info(self,address,street_address,street_address2,city,state,zipcode,country):
        self.driver.find_element(*self.address).send_keys(address)
        self.driver.find_element(*self.street_address).send_keys(street_address)
        self.driver.find_element(*self.street_adress2).send_keys(street_address2)
        self.driver.find_element(*self.city).send_keys(city)
        self.driver.find_element(*self.state).send_keys(state)
        self.driver.find_element(*self.zipcode).send_keys(zipcode)
        self.driver.find_element(*self.country).send_keys(country)


