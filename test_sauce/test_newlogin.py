from class_sauce.practice_class_login import Logintest
import time

def test_newlogin(driver):
    login = Logintest(driver)
    login.login_detail("https://www.saucedemo.com/","standard_user","secret_sauce")
    time.sleep(2)
    # login.open_url("https://www.saucedemo.com/")
    # login.enter_username("standard_user")
    # login.enter_password("secret_sauce")
    # login.login_button()