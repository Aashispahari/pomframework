from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import Select

class Dropdown:
    def __init__(self,driver):
        self.driver = driver
        self.dropdown = (By.XPATH,"//*[@id='header_container']/div[2]/div/span/select")
        

    def az(self):
        self.driver.find_element(*self.dropdown).click()
        self.select = Select(self.dropdown)
        self.select.select_by_value("az")
        time.sleep(2)