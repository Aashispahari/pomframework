from class_sauce.checkout import Checkout
from class_sauce.practice_class_login import Logintest
from class_sauce.add_removeitem import Addremove
from class_sauce.cart import Cart
import time
from class_sauce.checkout_details import Details


def test_cart(driver):
    login = Logintest(driver)
    login.login_detail("https://www.saucedemo.com/","standard_user","secret_sauce")
    item = Addremove(driver)
    item.bike_light()
    time.sleep(2)
    item.jakcet()
    time.sleep(2)
    cart = Cart(driver)
    cart.to_cart()
    time.sleep(2)
    item.remove_light()
    time.sleep(2)
    checkout =Checkout(driver)
    checkout.to_checkout()
    time.sleep(2)
    detail =Details(driver)
    detail.valid_checkout_details("Aashish","Pahari","4001")
    time.sleep(2)
    detail.to_checkout()

    
    


