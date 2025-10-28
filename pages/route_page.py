from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class RoutePage(BasePage):
    TAB_LOCATOR = (By.CSS_SELECTOR, ".route-tabs button, .tabs button")
    TRANSPORT_TYPE_BY_NAME = "//button[normalize-space()='{name}']"
    CALL_TAXI_BUTTON = (By.XPATH, "//button[contains(., 'Вызвать такси')]")
    BOOK_DRIVE_BUTTON = (By.XPATH, "//button[contains(., 'Забронировать')]")
    INFO_BLOCK = (By.CSS_SELECTOR, ".route-info, .info-block")

    def select_tab(self, name):
        locator = (By.XPATH, f"//button[normalize-space()='{name}']")
        self.click(locator)

    def select_transport_type(self, name):
        locator = (By.XPATH, self.TRANSPORT_TYPE_BY_NAME.format(name=name))
        self.click(locator)

    def is_taxi_button_active(self):
        return self.is_visible_quiet(self.CALL_TAXI_BUTTON)

    def is_book_drive_active(self):
        return self.is_visible_quiet(self.BOOK_DRIVE_BUTTON)

    def get_info_block_text(self):
        try:
            el = self.find(self.INFO_BLOCK)
            return el.text
        except Exception:
            return ""
