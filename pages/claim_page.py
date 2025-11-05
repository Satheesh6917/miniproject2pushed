from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ClaimPage:
    CLAIM_MENU = (By.XPATH, "//*[@id='app']/div[1]/div[1]/aside/nav/div[2]/ul/li[11]/a")
    CREATE_BTN = (By.XPATH, "//button[normalize-space()='Create']")
    AMOUNT_FIELD = (By.XPATH, "//input[@placeholder='Type here']")

    def __init__(self, driver):
        self.driver = driver

    def create_claim(self, amount):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.CLAIM_MENU)
        ).click()
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.CREATE_BTN)
        ).click()
        self.driver.find_element(*self.AMOUNT_FIELD).send_keys(amount)
