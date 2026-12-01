import pytest
from class_sauce.login import loginpage

@pytest.mark.parametrize("username, password",[
    ("standard_user", "secret_sauce"),
    ("locked_out_user", "secret_sauce"),
    ("problem_user", "secret_sauce"),
    ("performance_glitch_user", "secret_sauce"),
    ("invalid_user", "invalid_password")
])

def test_login(driver, username, password):
    login=loginpage(driver)
    login.open_url("https://www.saucedemo.com/")
    login.enter_username(username)
    login.enter_password(password)
    login.click_login()







# from selenium import webdriver
# from class_login.login import loginpage
# import pytest
# import time
# @pytest.fixture()
# @pytest.mark.parametrize("username,password",[
#     ("standard_user","secret_sauce"),
#     ("lockedout_user","secret_sauce"),
#     ("","secret_sauce")
# ])

# def driver():
#     driver = webdriver.Chrome()
#     driver.maximize_window()
#     yield driver
#     driver.quit()

# def test_login(driver, username, password):
#     login = loginpage(driver)
#     login.open_url("https://www.saucedemo.com/")
#     login.enter_username(username)
#     login.enter_password(password)
#     login.click_login()
#     time.sleep(2)

# def test_invalid_login(driver):
#     login = loginpage(driver)
#     login.open_url("https://www.saucedemo.com/")
#     login.enter_username("invalid_username")
#     login.enter_password("secret_sauce")
#     login.click_login()



#to ren the code pytest test_login.py
#python -m pytest test_login.py