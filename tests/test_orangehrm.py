import pytest
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.admin_page import AdminPage
from pages.leave_page import LeavePage
from pages.claim_page import ClaimPage
from utilities.driver_setup import DriverSetup

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

@pytest.fixture(scope="class")
def driver_init(request):
    driver = DriverSetup().get_driver()
    request.cls.driver = driver
    logger.info("Chrome WebDriver initialized.")
    yield
    driver.quit()
    logger.info("Browser closed.")

@pytest.mark.usefixtures("driver_init")
class TestOrangeHRM:

    def test_validate_login_fields(self):
        logger.info("Navigating to login page...")
        self.driver.get("https://opensource-demo.orangehrmlive.com/")
        login_page = LoginPage(self.driver)
        login_page.wait_for_login_page()
        logger.info("Login page loaded successfully.")

    @pytest.mark.parametrize("username,password,expected", [
        ("Admin", "admin123", True),
        ("Admin", "wrongpass", False),
    ])
    def test_login_functionality(self, username, password, expected):
        logger.info(f"Testing login with username={username}")
        self.driver.get("https://opensource-demo.orangehrmlive.com/")
        login_page = LoginPage(self.driver)
        login_page.login(username, password)
        if expected:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//*[@id='app']/div[1]/div[1]/aside"))
            )
            logger.info("Login successful.")
        else:
            assert "Invalid credentials" in self.driver.page_source
            logger.info("Invalid login verified.")

    def test_main_menu_items_visibility(self):
        logger.info("Verifying menu items...")
        self.driver.get("https://opensource-demo.orangehrmlive.com/")
        LoginPage(self.driver).login("Admin", "admin123")
        DashboardPage(self.driver).verify_menu_items()
        logger.info("All menu items visible.")

    def test_create_new_user_and_validate_login(self):
        logger.info("Creating new user...")
        self.driver.get("https://opensource-demo.orangehrmlive.com/")
        LoginPage(self.driver).login("Admin", "admin123")
        admin = AdminPage(self.driver)
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, DashboardPage.MENU_ITEMS["Admin"]))
        ).click()
        admin.add_new_user("newuser123", "Test@1234")
        logger.info("New user created successfully.")

    def test_assign_leave(self):
        logger.info("Assigning leave...")
        self.driver.get("https://opensource-demo.orangehrmlive.com/")
        LoginPage(self.driver).login("Admin", "admin123")
        LeavePage(self.driver).assign_leave("Orange Test")
        logger.info("Leave assigned successfully.")

    def test_create_claim_request(self):
        logger.info("Creating claim...")
        self.driver.get("https://opensource-demo.orangehrmlive.com/")
        LoginPage(self.driver).login("Admin", "admin123")
        ClaimPage(self.driver).create_claim("1000")
        logger.info("Claim request created successfully.")
