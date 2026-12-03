from class_sauce.add_removeitem import Addremove
from class_sauce.practice_class_login import Logintest
import time
from class_sauce.drop_down import Dropdown

def test_addremove(driver):
    login = Logintest(driver)
    login.login_detail("https://www.saucedemo.com/","standard_user","secret_sauce")
    
    assert "inventory" in driver.current_url,"Redirection failed"
    print("Redirection successful")
    time.sleep(2)
    dropdown = Dropdown(driver)
    dropdown.highlow()
    print("High to low filter applied")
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
   