import time
from typing import Tuple
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import StaleElementReferenceException, ElementClickInterceptedException
from core.custom_waits import wait_visible, wait_clickable
from core.config import EXPLICIT_WAIT, RETRY_ATTEMPTS, RETRY_SLEEP
from core.logger import get_logger

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.logger = get_logger(self.__class__.__name__)

    def wait_for_visible(self, locator: Tuple, timeout: int = EXPLICIT_WAIT):
        self.logger.info(f"Wait visible: {locator}")
        return wait_visible(self.driver, locator, timeout)

    def wait_for_clickable(self, locator: Tuple, timeout: int = EXPLICIT_WAIT):
        self.logger.info(f"Wait clickable: {locator}")
        return wait_clickable(self.driver, locator, timeout)

    def click(self, locator: Tuple, timeout: int = EXPLICIT_WAIT):
        self.logger.info(f"Click: {locator}")
        attempts = 0
        while attempts < RETRY_ATTEMPTS:
            try:
                el = self.wait_for_clickable(locator, timeout)
                el.click()
                return
            except (StaleElementReferenceException, ElementClickInterceptedException) as e:
                self.logger.warning(f"Retry click due to {e.__class__.__name__}, attempt {attempts+1}")
                time.sleep(RETRY_SLEEP)
                attempts += 1
     
        self.wait_for_clickable(locator, timeout).click()

    def type(self, locator: Tuple, text: str, timeout: int = EXPLICIT_WAIT, clear: bool = True):
        self.logger.info(f"Type into {locator}: '{text}'")
        el = self.wait_for_visible(locator, timeout)
        if clear:
            el.clear()
        el.send_keys(text)

    def get_text(self, locator: Tuple, timeout: int = EXPLICIT_WAIT) -> str:
        txt = self.wait_for_visible(locator, timeout).text
        self.logger.info(f"Get text from {locator}: '{txt}'")
        return txt

    def scroll_to(self, locator: Tuple, timeout: int = EXPLICIT_WAIT):
        self.logger.info(f"Scroll to: {locator}")
        el = self.wait_for_visible(locator, timeout)
        ActionChains(self.driver).move_to_element(el).perform()
