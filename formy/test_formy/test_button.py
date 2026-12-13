from class_formy.button import Button

def test_button(driver):
    driver.get("https://formy-project.herokuapp.com/buttons")
    click_button = Button(driver)
    click_button.click_primarybutton()
    click_button.click_dangerbutton()
    click_button.click_dropdownbutton()
    click_button.click_infobutton()
    click_button.click_leftbutton()
    click_button.click_linkbutton()
    click_button.click_middlebutton()
    click_button.click_onebutton()
    click_button.click_successbutton()
    click_button.click_rightbutton()
    click_button.click_twobutton()
    click_button.click_warningbutton()


