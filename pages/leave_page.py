from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LeavePage:
    LEAVE_MENU = (By.XPATH, "//*[@id='app']/div[1]/div[1]/aside/nav/div[2]/ul/li[3]/a/span")
    EMPLOYEE_INPUT = (By.XPATH, "//*[@id='app']/div[1]/div[2]/div[2]/div/div[1]/div[2]/form/div[2]/div/div[1]/div/div[2]/div/div/input")
    LEAVE_TYPE = (By.XPATH, "//*[@id='app']/div[1]/div[2]/div[2]/div/div[1]/div[2]/form/div[1]/div/div[4]/div/div[2]/div/div/div[1]")
    FROM_DATE = (By.XPATH, "(//input[@placeholder='yyyy-mm-dd'])[1]")
    TO_DATE = (By.XPATH, "(//input[@placeholder='yyyy-mm-dd'])[2]")
    ASSIGN_BTN = (By.XPATH, "//button[normalize-space()='Assign']")

    def __init__(self, driver):
        self.driver = driver

    def assign_leave(self, employee_name):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.LEAVE_MENU)
        ).click()
        self.driver.find_element(*self.EMPLOYEE_INPUT).send_keys(employee_name)
        self.driver.find_element(*self.LEAVE_TYPE).click()
        self.driver.find_element(*self.FROM_DATE).send_keys("2024-10-14")
        self.driver.find_element(*self.TO_DATE).send_keys("2024-10-14")
        self.driver.find_element(*self.ASSIGN_BTN).click()
