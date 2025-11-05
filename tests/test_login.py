import pytest
from utilities.driver_setup import DriverSetup
from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.usefixtures("setup")
class TestLogin:
    @pytest.fixture(scope="class")
    def setup(self, request):
        driver = DriverSetup().get_driver()
        driver.get("https://opensource-demo.orangehrmlive.com/")
        request.cls.driver = driver
        yield
        driver.quit()

    def test_validate_login_fields(self):
        login_page = LoginPage(self.driver)
        login_page.wait_for_login_page()
        assert self.driver.find_element(*login_page.username).is_displayed()
        assert self.driver.find_element(*login_page.password).is_displayed()

    @pytest.mark.parametrize("username,password,expected", [
        ("Admin", "admin123", True),
        ("Admin", "wrongpass", False),
    ])
    def test_login_functionality(self, username, password, expected):
        login_page = LoginPage(self.driver)
        self.driver.get("https://opensource-demo.orangehrmlive.com/")
        login_page.login(username, password)

        if expected:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//span[text()='Dashboard']"))
            )
            assert "dashboard" in self.driver.current_url.lower()
        else:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located((By.XPATH, "//p[contains(@class,'alert-content-text')]"))
            )
            assert "Invalid credentials" in self.driver.page_source
