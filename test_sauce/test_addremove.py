from class_sauce.add_removeitem import Addremove
from class_sauce.practice_class_login import Logintest
import time


def test_addremove(driver):
    login = Logintest(driver)
    login.login_detail("https://www.saucedemo.com/","standard_user","secret_sauce")
    # assert "inventory" in driver.current_url,"Redirection failed"
    # print("Redirection failed")
    items = Addremove(driver)
    items.back_pack()
    time.sleep(2)
    items.onsie_item()
    time.sleep(2)
    items.jakcet()
    time.sleep(2)
    items.remove_bag()
    time.sleep(2)
    # items.remove_light()
    time.sleep(2)
    