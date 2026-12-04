from class_sauce.practice_class_login import Logintest
from class_sauce.add_removeitem import Addremove
from class_sauce.drop_down import Dropdown
from class_sauce.cart import Cart
from class_sauce.checkout import Checkout
from class_sauce.checkout_details import Details
from class_sauce.checkout_overview import Overview
from class_sauce.back_home import Backhome
import time
import os
USERNAME = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")

def test_finish(driver):
    login = Logintest(driver)
    login.login_detail("https://www.saucedemo.com/", USERNAME, PASSWORD)
    dropdown = Dropdown(driver)
    dropdown.highlow()
    item = Addremove(driver)
    item.back_pack()
    item.bike_light()
    item.onsie_item()
    item.jakcet()
    item.remove_light()
    cart = Cart(driver)
    cart.to_cart()
    checkout = Checkout(driver)
    checkout.to_checkout()
    details =Details(driver)
    details.valid_checkout_details("Aashish","Pahari","4001")
    details.to_checkout()
    time.sleep(3)
    overview = Overview(driver)
    overview.to_checkout()
    time.sleep(2)
    finishpage = Backhome(driver)
    finishpage.to_backhome()
    time.sleep(2)


    