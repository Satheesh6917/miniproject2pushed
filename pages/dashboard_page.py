from selenium.webdriver.common.by import By

class DashboardPage:
    MENU_ITEMS = {
        "Admin": "//*[@id='app']/div[1]/div[1]/aside/nav/div[2]/ul/li[1]/a/span",
        "PIM": "//*[@id='app']/div[1]/div[1]/aside/nav/div[2]/ul/li[2]/a/span",
        "Leave": "//*[@id='app']/div[1]/div[1]/aside/nav/div[2]/ul/li[3]/a/span",
        "Time": "//*[@id='app']/div[1]/div[1]/aside/nav/div[2]/ul/li[4]/a/span",
        "My Info": "//*[@id='app']/div[1]/div[1]/aside/nav/div[2]/ul/li[6]/a/span",
        "Claim": "//*[@id='app']/div[1]/div[1]/aside/nav/div[2]/ul/li[11]/a"
    }

    def __init__(self, driver):
        self.driver = driver

    def verify_menu_items(self):
        for name, xpath in self.MENU_ITEMS.items():
            element = self.driver.find_element(By.XPATH, xpath)
            assert element.is_displayed(), f"{name} menu not visible"
