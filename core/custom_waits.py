
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def wait_until_page_load(driver, timeout=10):
    WebDriverWait(driver, timeout).until(
        lambda d: d.execute_script("return document.readyState") == "complete"
    )

def wait_until_ajax_complete(driver, timeout=10):
    def ajax_done(d):
        try:
            return d.execute_script("return (window.jQuery && jQuery.active === 0) || !window.jQuery")
        except Exception:
            return True
    WebDriverWait(driver, timeout).until(ajax_done)

def wait_visible(driver, locator, timeout=10):
    return WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))

def wait_clickable(driver, locator, timeout=10):
    return WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator))
