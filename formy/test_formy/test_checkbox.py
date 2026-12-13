from class_formy.checkbox import Checkbox

def test_checkbox(driver):
    driver.get("https://formy-project.herokuapp.com/checkbox")
    checkbox = Checkbox(driver)
    checkbox.click_checkbox1()
    checkbox.click_checkbox2()
    checkbox.click_checkbox3()

