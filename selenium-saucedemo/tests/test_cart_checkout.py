from pages.checkout_page import CartPage, CheckoutPage

BACKPACK = "sauce-labs-backpack"
BIKE_LIGHT = "sauce-labs-bike-light"


def test_add_items_updates_cart_badge(logged_in):
    logged_in.add_to_cart(BACKPACK)
    logged_in.add_to_cart(BIKE_LIGHT)
    assert logged_in.get_cart_count() == 2


def test_remove_item_updates_cart_badge(logged_in):
    logged_in.add_to_cart(BACKPACK)
    logged_in.add_to_cart(BIKE_LIGHT)
    logged_in.remove_from_cart(BACKPACK)
    assert logged_in.get_cart_count() == 1


def test_sort_price_low_to_high(logged_in):
    logged_in.sort_by("lohi")
    prices = logged_in.get_prices()
    assert prices == sorted(prices)


def test_cart_shows_added_items(logged_in, driver):
    logged_in.add_to_cart(BACKPACK)
    logged_in.open_cart()
    assert CartPage(driver).get_item_names() == ["Sauce Labs Backpack"]


def test_complete_checkout(logged_in, driver):
    logged_in.add_to_cart(BACKPACK)
    logged_in.open_cart()
    CartPage(driver).checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_details("Anshika", "Gangwar", "110001")
    checkout.finish()
    assert checkout.get_complete_message() == "Thank you for your order!"


def test_checkout_without_first_name_shows_error(logged_in, driver):
    logged_in.add_to_cart(BACKPACK)
    logged_in.open_cart()
    CartPage(driver).checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_details("", "Gangwar", "110001")
    assert checkout.get_error_message() == "Error: First Name is required"
