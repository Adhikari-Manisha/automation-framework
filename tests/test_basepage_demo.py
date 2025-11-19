import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from core.base_page import BasePage
from core.custom_waits import wait_until_page_load

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

def test_login_page(driver):
    driver.get("https://www.saucedemo.com/")
    wait_until_page_load(driver)

    page = BasePage(driver)
    page.type((By.ID, "user-name"), "standard_user")
    page.type((By.ID, "password"), "secret_sauce")
    page.click((By.ID, "login-button"))

    assert "inventory.html" in driver.current_url
