# pages/checkout_page.py
from selenium.webdriver.common.by import By
from core.base_page import BasePage

class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BTN = (By.ID, "continue")
    FINISH_BTN = (By.ID, "finish")
    TOTAL_LABEL = (By.CSS_SELECTOR, ".summary_total_label")
    COMPLETE_HEADER = (By.CSS_SELECTOR, ".complete-header")

    def fill_info(self, first: str, last: str, postal: str):
        self.type(self.FIRST_NAME, first)
        self.type(self.LAST_NAME, last)
        self.type(self.POSTAL_CODE, postal)
        self.click(self.CONTINUE_BTN)

    def get_total(self) -> float:
        text = self.get_text(self.TOTAL_LABEL)  # e.g., "Total: $58.29"
        return float(text.split("$")[-1])

    def finish(self):
        self.click(self.FINISH_BTN)

    def is_finished(self) -> bool:
        return "Thank you for your order!" in self.get_text(self.COMPLETE_HEADER)
