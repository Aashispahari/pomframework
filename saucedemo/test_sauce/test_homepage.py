from class_sauce.homepage import Homepage
from class_sauce.login import loginpage
import time
# @pytest.fixture()

# def driver():
#     driver =webdriver.Chrome()
#     driver.maximize_window()
#     yield driver
#     driver.quit()

def test_homepage(driver):
    obj = loginpage(driver)
    obj.open_url("https://www.saucedemo.com/")
    obj.enter_username("standard_user")
    obj.enter_password("secret_sauce")
    obj.click_login()
    home =Homepage(driver)
    home.click_add_to_cart()
    time.sleep(2)
    