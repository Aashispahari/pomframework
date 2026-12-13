from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

class CompleteForm:
    def __init__(self, driver):
        self.driver = driver
        self.firstname= (By.ID,"first-name")
        self.lastname= (By.ID,"last-name")
        self.jobtitle= (By.ID,"job-title")
        self.highschool= (By.ID,"radio-button-1")
        self.gender_male= (By.ID,"checkbox-1")
        self.dropdown= (By.ID,"select-menu")
        self.date_picker= (By.ID,"datepicker")
        self.summit_button =(By.XPATH,"/html/body/div/form/div/div[8]/a")

    def first_name(self, firstname):
        self.driver.find_element(*self.firstname).send_keys(firstname)

    def second_name(self, lastname):
        self.driver.find_element(*self.lastname).send_keys(lastname)

    def job_title(self, job):
        self.driver.find_element(*self.jobtitle).send_keys(job)

    def high_school(self):
        self.driver.find_element(*self.gender_male).click()

    def click_dropdown(self):
        dropdownmenu = self.driver.find_element(*self.dropdown)
        select  = Select (dropdownmenu)
        select.select_by_value("1")

    def date (self, date):
        self.driver.find_element(*self.date_picker).send_keys(date)

    def submit(self):
        self.driver.find_element(*self.summit_button).click()
