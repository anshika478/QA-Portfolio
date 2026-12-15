from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    @staticmethod
    def _add_button(product_id):
        return (By.ID, f"add-to-cart-{product_id}")

    @staticmethod
    def _remove_button(product_id):
        return (By.ID, f"remove-{product_id}")

    def get_title(self):
        return self.get_text(self.TITLE)

    def add_to_cart(self, product_id):
        self.click(self._add_button(product_id))

    def remove_from_cart(self, product_id):
        self.click(self._remove_button(product_id))

    def get_cart_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def sort_by(self, value):
        """value: 'az', 'za', 'lohi' or 'hilo'"""
        Select(self.find(self.SORT_DROPDOWN)).select_by_value(value)

    def get_prices(self):
        return [float(p.text.replace("$", "")) for p in self.find_all(self.ITEM_PRICES)]

    def open_cart(self):
        self.click(self.CART_LINK)

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
