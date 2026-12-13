
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

class PageScroll:
    def __init__(self,driver):
        self.driver = driver
        self.username =(By.ID,"name")

    def send_username (self,username):
        self.driver.find_element(*self.username).send_keys(username)

    def date(self, driver):
        action = ActionChains(driver)
        action.send_keys(Keys.TAB)
        action.send_keys("20/20/2001")
        action.perform()
        

    
        
        