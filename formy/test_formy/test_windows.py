from class_formy.window_switch import SwitchWindow
import time
def test_switchwindow(driver):
    driver.get("https://formy-project.herokuapp.com/switch-window")
    window = SwitchWindow(driver)
    # window.click_alert()
    window.click_new_tab()
    time.sleep(2)

