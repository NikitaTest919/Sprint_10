from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class TaxiModal(BasePage):
    MODAL = (By.CSS_SELECTOR, ".taxi-modal, .order-modal, .modal-taxi")
    TARIFF_ITEMS = (By.CSS_SELECTOR, ".tariff, .tariff-card, .tariff-item")
    INFO_ICON = (By.CSS_SELECTOR, ".tariff .info, .tariff .i, .info-icon")
    TOOLTIP = (By.CSS_SELECTOR, ".tooltip, .hint, .popover, .popover-content")

    PHONE_FIELD = (By.CSS_SELECTOR, "input[name='phone'], input[type='tel']")
    PAYMENT_SELECT = (By.CSS_SELECTOR, "select[name='payment'], select[data-test='payment']")
    COMMENT_FIELD = (By.CSS_SELECTOR, "textarea[name='comment']")
    REQUIREMENTS_FIELD = (By.CSS_SELECTOR, "input[name='requirements'], textarea[name='requirements']")

    ENTER_NUMBER_BTN = (By.XPATH, "//button[contains(., 'Ввести номер') or contains(., 'Ввести номер и заказать') or contains(., 'Заказать')]")
    TARIFF_BY_NAME = "//div[contains(@class,'tariff')][.//text()[contains(.,'{name}')]]"

    def wait_until_open(self):
        self.wait.until(EC.visibility_of_element_located(self.MODAL))

    def get_tariff_names(self):
        els = self.wait.until(EC.presence_of_all_elements_located(self.TARIFF_ITEMS))
        names = []
        for el in els:
            text = el.text.strip()
            if text:
                first = text.splitlines()[0]
                names.append(first)
        return names

    def hover_info_icon_of_tariff(self, index=0):
        icons = self.wait.until(EC.presence_of_all_elements_located(self.INFO_ICON))
        icon = icons[index]
        ActionChains(self.driver).move_to_element(icon).perform()
        tip = self.wait.until(EC.visibility_of_element_located(self.TOOLTIP))
        return tip.text

    def select_tariff(self, name):
        locator = (By.XPATH, self.TARIFF_BY_NAME.format(name=name))
        self.click(locator)

    def fill_phone(self, phone):
        el = self.wait.until(EC.element_to_be_clickable(self.PHONE_FIELD))
        el.clear()
        el.send_keys(phone)

    def fill_payment(self, payment_text):
        try:
            sel = self.wait.until(EC.element_to_be_clickable(self.PAYMENT_SELECT))
            sel.click()
            option = (By.XPATH, f"//option[normalize-space()='{payment_text}']")
            self.click(option)
        except Exception:
            # если нет select, игнорируем (интерфейс может быть другим)
            pass

    def click_enter_number_and_order(self):
        self.click(self.ENTER_NUMBER_BTN)
