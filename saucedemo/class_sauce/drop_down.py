from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import Select

class Dropdown:
    def __init__(self,driver):
        self.driver = driver
        self.dropdown = (By.XPATH,"//*[@id='header_container']/div[2]/div/span/select")
        

    def highlow(self):
        dropdown_element = self.driver.find_element(*self.dropdown)
        select = Select(dropdown_element)
        select.select_by_value("hilo")
        time.sleep(2)