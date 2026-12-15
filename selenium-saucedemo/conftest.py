import os

import pytest
from selenium import webdriver

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

VALID_USER = "standard_user"
VALID_PASSWORD = "secret_sauce"


@pytest.fixture
def driver():
    # Microsoft Edge by default; run with BROWSER=chrome to use Google Chrome
    browser = os.getenv("BROWSER", "edge").lower()
    options = webdriver.ChromeOptions() if browser == "chrome" else webdriver.EdgeOptions()

    # Stop the browser's "change your password" popup from blocking the tests
    options.add_experimental_option(
        "prefs",
        {"credentials_enable_service": False, "profile.password_manager_enabled": False,
         "profile.password_manager_leak_detection": False},
    )
    options.add_argument("--window-size=1366,768")
    if os.getenv("HEADLESS", "false").lower() == "true":
        options.add_argument("--headless=new")

    # Selenium 4.6+ downloads the right browser driver automatically
    driver = webdriver.Chrome(options=options) if browser == "chrome" else webdriver.Edge(options=options)
    yield driver
    driver.quit()


@pytest.fixture
def logged_in(driver):
    """Opens the site and logs in as the standard user."""
    LoginPage(driver).open().login(VALID_USER, VALID_PASSWORD)
    return InventoryPage(driver)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save a screenshot whenever a test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            os.makedirs("screenshots", exist_ok=True)
            driver.save_screenshot(f"screenshots/{item.name}.png")
