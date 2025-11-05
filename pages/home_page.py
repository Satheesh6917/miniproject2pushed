from selenium.webdriver.common.by import By

class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.menu_items = ["Admin", "PIM", "Leave", "Time", "Recruitment", "My Info", "Performance", "Dashboard"]

    def validate_menu(self):
        for item in self.menu_items:
            assert self.driver.find_element(By.XPATH, f"//span[text()='{item}']").is_displayed()
