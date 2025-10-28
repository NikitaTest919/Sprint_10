from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class DriveModal(BasePage):
    MODAL = (By.CSS_SELECTOR, ".drive-modal, .modal-drive, .drive-order")
    TARIFF_ITEMS = (By.CSS_SELECTOR, ".drive-tariff, .tariff-drive")
    ADD_LICENSE_BUTTON = (By.XPATH, "//button[contains(., 'Добавить права') or contains(., 'Ввести права')]")
    BOOK_BUTTON = (By.XPATH, "//button[contains(., 'Ввести права') or contains(., 'Забронировать')]")

    def wait_until_open(self):
        self.find(self.MODAL)

    def select_drive_tariff(self, name):
        locator = (By.XPATH, f"//div[contains(@class,'drive-tariff')][.//text()[contains(.,'{name}')]]")
        self.click(locator)

    def click_add_license(self):
        self.click(self.ADD_LICENSE_BUTTON)

    def click_book(self):
        self.click(self.BOOK_BUTTON)
