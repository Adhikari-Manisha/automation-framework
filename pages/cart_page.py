# pages/cart_page.py
from selenium.webdriver.common.by import By
from core.base_page import BasePage

class CartPage(BasePage):
    CART_ITEM = (By.CSS_SELECTOR, ".cart_item")
    CHECKOUT_BTN = (By.ID, "checkout")

    def get_item_prices(self):
        prices = []
        for row in self.driver.find_elements(*self.CART_ITEM):
            price = row.find_element(By.CSS_SELECTOR, ".inventory_item_price").text
            prices.append(float(price.replace("$", "")))
        self.logger.info(f"Cart prices: {prices}")
        return prices

    def checkout(self):
        self.click(self.CHECKOUT_BTN)
