from selenium.webdriver.common.by import By
class Button:
    def __init__(self,driver):
        self.driver = driver
        self.primary_button = (By.XPATH,"/html/body/div/form/div[1]/div/div/button[1]")
        self.sucess_button = (By.XPATH,"/html/body/div/form/div[1]/div/div/button[2]")
        self.warning_button = (By.XPATH,"/html/body/div/form/div[1]/div/div/button[3]")
        self.danger_button = (By.XPATH,"/html/body/div/form/div[1]/div/div/button[4]")
        self.info_button = (By.XPATH,"/html/body/div/form/div[1]/div/div/button[5]")
        self.link_button = (By.XPATH,"/html/body/div/form/div[1]/div/div/button[6]")
        self.left_button = (By.XPATH,"/html/body/div/form/div[2]/div/div/div/button[1]")
        self.middle_button = (By.XPATH,"/html/body/div/form/div[2]/div/div/div/button[2]")
        self.right_button = (By.XPATH,"/html/body/div/form/div[2]/div/div/div/button[3]")
        self.one_button = (By.XPATH,"/html/body/div/form/div[3]/div/div/div/button[1]")
        self.two_button = (By.XPATH,"/html/body/div/form/div[3]/div/div/div/button[2]")
        self.dropdown_button = (By.XPATH,"btnGroupDrop1")

    def click_primarybutton(self):
        try:
            self.driver.find_element(*self.primary_button).click()
            print(f"Primary button Clicked Sucessfully")

        except Exception as e:
            print(f"Primary Button not Clicked {e}")

    def click_successbutton(self):
        try:
            self.driver.find_element(*self.sucess_button).click()
            print("Success button clicked successfully")
        except Exception as e:
            print(f"Success button click failed: {e}")

    def click_warningbutton(self):
        try:
            self.driver.find_element(*self.warning_button).click()
            print("Warning button clicked successfully")
        except Exception as e:
            print(f"Warning button click failed: {e}")

    def click_dangerbutton(self):
        try:
            self.driver.find_element(*self.danger_button).click()
            print("Danger button clicked successfully")
        except Exception as e:
            print(f"Danger button click failed: {e}")

    def click_infobutton(self):
        try:
            self.driver.find_element(*self.info_button).click()
            print("Info button clicked successfully")
        except Exception as e:
            print(f"Info button click failed: {e}")

    def click_linkbutton(self):
        try:
            self.driver.find_element(*self.link_button).click()
            print("Link button clicked successfully")
        except Exception as e:
            print(f"Link button click failed: {e}")

    def click_leftbutton(self):
        try:
            self.driver.find_element(*self.left_button).click()
            print("Left button clicked successfully")
        except Exception as e:
            print(f"Left button click failed: {e}")

    def click_middlebutton(self):
        try:
            self.driver.find_element(*self.middle_button).click()
            print("Middle button clicked successfully")
        except Exception as e:
            print(f"Middle button click failed: {e}")

    def click_rightbutton(self):
        try:
            self.driver.find_element(*self.right_button).click()
            print("Right button clicked successfully")
        except Exception as e:
            print(f"Right button click failed: {e}")

    def click_onebutton(self):
        try:
            self.driver.find_element(*self.one_button).click()
            print("One button clicked successfully")
        except Exception as e:
            print(f"One button click failed: {e}")

    def click_twobutton(self):
        try:
            self.driver.find_element(*self.two_button).click()
            print("Two button clicked successfully")
        except Exception as e:
            print(f"Two button click failed: {e}")

    def click_dropdownbutton(self):
        try:
            self.driver.find_element(*self.dropdown_button).click()
            print("Dropdown button clicked successfully")
        except Exception as e:
            print(f"Dropdown button click failed: {e}")


        