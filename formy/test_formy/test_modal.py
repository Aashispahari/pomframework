from class_formy.modal import Modal

def test_modal(driver):
    driver.get("https://formy-project.herokuapp.com/modal")
    modal =Modal(driver)
    modal.model()
    modal.ok_button()
