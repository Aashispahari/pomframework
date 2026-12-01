from class_sauce.drop_down import Dropdown
from class_sauce.practice_class_login import Logintest
import time

def test_dropdown(driver):
    login =Logintest(driver)
    dropdown = Dropdown(driver)
    login.login_detail("https://www.saucedemo.com/","standard_user","secret_sauce")
    time.sleep(2)
    dropdown.highlow()
    time.sleep(2)
