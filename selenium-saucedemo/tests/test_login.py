import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_valid_login_opens_products_page(driver):
    LoginPage(driver).open().login("standard_user", "secret_sauce")
    assert InventoryPage(driver).get_title() == "Products"


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("locked_out_user", "secret_sauce", "Epic sadface: Sorry, this user has been locked out."),
        ("standard_user", "wrong_password",
         "Epic sadface: Username and password do not match any user in this service"),
        ("", "secret_sauce", "Epic sadface: Username is required"),
        ("standard_user", "", "Epic sadface: Password is required"),
    ],
    ids=["locked_out_user", "wrong_password", "empty_username", "empty_password"],
)
def test_invalid_login_shows_error(driver, username, password, expected_error):
    login_page = LoginPage(driver).open()
    login_page.login(username, password)
    assert login_page.get_error_message() == expected_error


def test_logout_returns_to_login_page(logged_in, driver):
    logged_in.logout()
    assert driver.current_url == LoginPage.URL
