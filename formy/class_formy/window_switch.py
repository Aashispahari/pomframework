from selenium.webdriver.common.by import By

class SwitchWindow:
    def __init__(self,driver):
        self.driver = driver
        self.new_tab = (By.ID,"new-tab-button")
        self.open_alert = (By.ID,"alert-button")
        

    def click_new_tab(self):
        self.driver.find_element(*self.new_tab).click()
        window = self.driver.window_handles
        self.driver.switch_to.window(window[1])

    def click_alert(self):
        self.driver.find_element(*self.open_alert).click()
        self.driver.switch_to.alert.accept()

    
        