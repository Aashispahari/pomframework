from selenium.webdriver.common.by import By

class Menubar:
    def __init__(self, driver):
        self.driver = driver
        self.menubar = (By.ID,"react-burger-menu-btn")
        self.allitems = (By.ID,"inventory_sidebar_link")
        self.dynamiccatalog = (By.ID,"dynamic_catalog_sidebar_link")
        self.logout = (By.ID,"logout_sidebar_link")
        self.slider = (By.ID,"dynamic_catalog_slider_link")
        self.spinner = (By.ID,"dynamic_catalog_spinner_link")

    def menu_bar(self):
        self.driver.find_element(*self.menubar).click()

    def all_item(self):
        self.driver.find_element(*self.allitems).click()

    def catalog(self):
        self.driver.find_element(*self.dynamiccatalog).click()

    def catalog_spinner(self):
        self.driver.find_element(*self.spinner).click()

    def catalog_slider(self):
        self.driver.find_element(*self.slider).click()

    def log_out(self):
        self.driver.find_element(*self.logout).click()