from class_sauce.practice_class_login import Logintest
from class_sauce.add_removeitem import Addremove
from class_sauce.drop_down import Dropdown
from class_sauce.cart import Cart
from class_sauce.checkout import Checkout
from class_sauce.checkout_details import Details
from class_sauce.checkout_overview import Overview
from class_sauce.back_home import Backhome
import time
from class_sauce.menu_bar import Menubar
from dotenv import dotenv_values

config =dotenv_values()
USERNAME = config["USERNAME"]
PASSWORD = config["PASSWORD"]
URL = config["URL"]


def test_finish(driver):
    login = Logintest(driver)
    login.login_detail(URL, USERNAME, PASSWORD)
    assert "inventory" in driver.current_url, "Redirection failed"
    print (" \n Redirection Sucessfull")
    dropdown = Dropdown(driver)
    dropdown.highlow()
    item = Addremove(driver)
    item.back_pack()
    item.bike_light()
    item.onsie_item()
    item.jakcet()
    # item.remove_light()
    cart = Cart(driver)
    cart.to_cart()
    assert "cart.html" in driver.current_url,"Redirection failed"
    print ("\n Redirected to cart")

    checkout = Checkout(driver)
    checkout.to_checkout()
    assert "step-one" in driver.current_url, "Redirection failed"
    print("\n Redirected to user details section")
    details =Details(driver)

    details.valid_checkout_details("Aashish","Pahari","4001")
    details.to_checkout()
    time.sleep(3)
    assert "step-two" in driver.current_url,"Redirection failed"
    print("Details sucessfully added \n Finish to Confirm ")

    overview = Overview(driver)
    overview.to_checkout()
    time.sleep(2)
    assert "checkout-complete" in driver.current_url,"Checkout failed"
    print("Thankyou for your purchase.. \n Visit Again !!!")


    finishpage = Backhome(driver)
    finishpage.to_backhome()
    assert "inventory" in driver.current_url, "Redirection failed"
    print("Back to home page")


    menubar =Menubar(driver)
    menubar.menu_bar()
    time.sleep(2)
    menubar.catalog()
    time.sleep(2)
    menubar.catalog_slider()
    assert "dynamic-catalog-slider" in driver.current_url,"Redirection failed"
    print("Slider opened")
    time.sleep(2)

    menubar.menu_bar()
    time.sleep(2)
    menubar.catalog()
    menubar.catalog_spinner()
    assert "dynamic-catalog-spinner" in driver.current_url, "Redirection failed"
    print("Spinner opened")

    time.sleep(2)
    menubar.menu_bar()
    # menubar.all_item()
    # menubar.menu_bar()
    time.sleep(2)
    menubar.log_out()

    

    time.sleep(2)


    