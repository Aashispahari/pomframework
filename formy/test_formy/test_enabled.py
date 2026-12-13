
from class_formy.enable_disable import Enable_Disable
import time

def test_inputFields(driver):
    driver.get("https://formy-project.herokuapp.com/enabled")
    click = Enable_Disable(driver)
    click.enter_disabled()
    time.sleep(2)
    click.enter_enabled()
    time.sleep(2)


