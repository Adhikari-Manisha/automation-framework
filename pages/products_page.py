# pages/products_page.py
from selenium.webdriver.common.by import By
from core.base_page import BasePage
import random

class ProductsPage(BasePage):
    INVENTORY_ITEM = (By.CSS_SELECTOR, ".inventory_item")
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, ".inventory_item .pricebar button")
    CART_LINK = (By.ID, "shopping_cart_container")
    ITEM_NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    ITEM_PRICE = (By.CSS_SELECTOR, ".inventory_item_price")

    def add_random_products(self, count=3):
        self.logger.info(f"Add {count} random products")
        items = self.driver.find_elements(*self.INVENTORY_ITEM)
        selected = random.sample(items, count)
        for item in selected:
            btn = item.find_element(*self.ADD_TO_CART_BTN)
            name = item.find_element(*self.ITEM_NAME).text
            price = item.find_element(*self.ITEM_PRICE).text
            self.logger.info(f"Adding '{name}' priced {price}")
            btn.click()

    def open_cart(self):
        self.click(self.CART_LINK)
