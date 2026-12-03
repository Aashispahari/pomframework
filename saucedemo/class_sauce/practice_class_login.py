from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pytest

class Logintest:
    def __init__(self,driver):
        self.driver =driver
        self.username = (By.ID,"user-name")
        self.password = (By.ID,"password")
        self.loginbutton =(By.ID,"login-button")
        

    def login_detail(self,url,username,password):
        self.driver.get(url)
        self.driver.find_element(*self.username).send_keys(username)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.loginbutton).click()

    # def open_url(self,url):
    #     self.driver.get(url)

    # def enter_username(self,username):
    #     self.driver.find_element(*self.username).send_keys(username)

    # def enter_password(self,password):
    #     self.driver.find_element(*self.password).send_keys(password)

    # def login_button(self):
    #     self.driver.find_element(*self.loginbutton).click()