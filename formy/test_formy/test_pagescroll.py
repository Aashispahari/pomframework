
from class_formy.pagescroll import PageScroll
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import time

def test_pagescroll(driver):
    driver.get("https://formy-project.herokuapp.com/scroll")
    page = PageScroll(driver)
    driver.execute_script("window.scrollTo(0,0);")
    time.sleep(2)
    page.send_username("Aakash")
    # action = ActionChains(driver)
    # action.send_keys(Keys.TAB)
    # action.send_keys("20/20/2001")
    # action.perform()
    time.sleep(2)
    page.date(driver)
    time.sleep(2)
    
