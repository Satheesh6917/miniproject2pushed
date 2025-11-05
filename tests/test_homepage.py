from pages.login_page import LoginPage
from pages.home_page import HomePage
from utilities.driver_setup import DriverSetup

def test_home_url_accessible():
    driver = DriverSetup().get_driver()
    driver.get("https://opensource-demo.orangehrmlive.com")
    assert "orangehrmlive" in driver.current_url
    driver.quit()

def test_main_menu_visibility():
    driver = DriverSetup().get_driver()
    driver.get("https://opensource-demo.orangehrmlive.com")
    LoginPage(driver).login("Admin", "admin123")
    HomePage(driver).validate_menu()
    driver.quit()
