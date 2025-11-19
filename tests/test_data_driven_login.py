# tests/test_data_driven_login.py
import json
from core.config import BASE_URL
from pages.login_page import LoginPage

def load_login_data():
    with open("automation_framework/data/login_test_data.json", "r") as f:
        return json.load(f)

def test_login_data_driven(driver):
    data = load_login_data()
    lp = LoginPage(driver)
    lp.open(BASE_URL)

    for tc in data:
        lp.login(tc["username"], tc["password"])
        if tc["valid"]:
            # successful login lands on products page
            assert "inventory.html" in driver.current_url
        else:
            msg = lp.get_error()
            assert tc["error_contains"] in msg
        driver.get(BASE_URL)
