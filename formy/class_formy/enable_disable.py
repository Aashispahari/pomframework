from selenium.webdriver.common.by import By


class Enable_Disable:

    def __init__(self,driver):
        self.driver =driver
        self.first_input = (By.ID,"disabledInput")
        self.second_input = (By.ID,"input")

    def enter_disabled(self):
        try:
            self.driver.find_element(*self.first_input).send_keys("hello")

        except Exception as e:
            print(f"Failed to load element: {e}")

    def enter_enabled(self):
        try: 
            self.driver.find_element(*self.second_input).send_keys("hello")

        except Exception as e:
            print(f"failed to load element : {e}")

        
    