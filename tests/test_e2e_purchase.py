# tests/test_e2e_purchase.py
import os
import csv
from core.config import BASE_URL, SCREENSHOT_DIR
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkoyt_page import CheckoutPage

def test_e2e_purchase(driver, logger):
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)

    login = LoginPage(driver)
    login.open(BASE_URL)
    login.login("standard_user", "secret_sauce")

    products = ProductsPage(driver)
    products.add_random_products(count=3)
    products.open_cart()

    cart = CartPage(driver)
    prices = cart.get_item_prices()
    expected_sum = round(sum(prices), 2)

    cart.checkout()

    # read checkout data (first row)
    with open("automation_framework/data/checkout_data.csv", newline="") as f:
        reader = csv.DictReader(f)
        data = next(reader)

    checkout = CheckoutPage(driver)
    checkout.fill_info(data["first_name"], data["last_name"], data["postal_code"])
    total = checkout.get_total()
    assert round(total, 2) >= expected_sum  # total includes tax; validate logical bound

    checkout.finish()
    assert checkout.is_finished()

    driver.save_screenshot(os.path.join(SCREENSHOT_DIR, "e2e_success.png"))
