import os, pytest
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from core.config import HEADLESS, IMPLICIT_WAIT, SCREENSHOT_DIR
from core.logger import get_logger
from core.custom_waits import wait_until_page_load

@pytest.fixture(scope="function")
def logger():
    return get_logger("TestRun")

@pytest.fixture(scope="function")
def driver():
    options = Options()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(IMPLICIT_WAIT)
    yield driver
    driver.quit()

def pytest_configure(config):
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            path = os.path.join(SCREENSHOT_DIR, f"{item.name}_{datetime.now().strftime('%H%M%S')}.png")
            driver.save_screenshot(path)
            item.add_report_section("call", "screenshot", f"Saved: {path}")


@pytest.fixture(autouse=True)
def ensure_loaded(request):
    if "driver" in request.fixturenames:
        driver = request.getfixturevalue("driver")
        wait_until_page_load(driver, timeout=10)
