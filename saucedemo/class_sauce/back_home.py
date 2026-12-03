from selenium import webdriver
from selenium.webdriver.common.by import By


class Backhome:
    def __init__(self, driver):
        self.driver = driver
        self.backhome = (By.ID,"back-to-products")
        self.generatepdf = (By.ID, "generate-pdf-order")


    def to_backhome(self):
        self.driver.find_element(*self.backhome).click()


    def generate_pdf(self):
        self.driver.find_element(*self.generatepdf).click()




        