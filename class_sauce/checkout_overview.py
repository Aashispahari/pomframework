
from selenium import webdriver
from selenium.webdriver.common.by import By

class Overview:
    def __init__(self,driver):
        self.driver = driver 
        self.finish = (By.ID,"finish")
        self.cancel =  (By.ID,"cancel")
        self.deatilspic = (By.XPATH,"//*[@id='checkout_summary_container']/div/div[2]")
        

    def to_checkout (self):
        self.driver.find_element(*self.deatilspic).screenshot("product_details.png")
        self.driver.find_element(*self.finish).click()
        


    def to_cancel(self):
        self.driver.find_element(*self.cancel).click()

    
