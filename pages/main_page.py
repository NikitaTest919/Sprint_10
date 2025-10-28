from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class MainPage(BasePage):
    # несколько альтернативных локаторов — если один не сработает, используются другие в методах
    FROM_INPUT_OPTIONS = [
        (By.XPATH, "//input[@placeholder='Откуда']"),
        (By.XPATH, "//input[contains(@aria-label,'Откуда')]"),
        (By.CSS_SELECTOR, "input[name*='from']"),
        (By.CSS_SELECTOR, "input[data-test='from']")
    ]

    TO_INPUT_OPTIONS = [
        (By.XPATH, "//input[@placeholder='Куда']"),
        (By.XPATH, "//input[contains(@aria-label,'Куда')]"),
        (By.CSS_SELECTOR, "input[name*='to']"),
        (By.CSS_SELECTOR, "input[data-test='to']")
    ]

    PRESET_ITEM_TEMPLATE = "//li[contains(normalize-space(.), '{address}')]"

    MAP_POINT_OPTIONS = [
        (By.CSS_SELECTOR, ".map .marker"),
        (By.CSS_SELECTOR, ".leaflet-marker-icon"),
        (By.CSS_SELECTOR, "[data-test='map-point']"),
    ]

    ROUTE_SELECTION_OPTIONS = [
        (By.CSS_SELECTOR, ".route-selection"),
        (By.CSS_SELECTOR, ".routes"),
        (By.CSS_SELECTOR, "[data-test='route-block']"),
        (By.CSS_SELECTOR, ".route-panel")
    ]

    # табы и кнопки
    ROUTE_TAB_BY_NAME = "//button[normalize-space()='{name}']"
    CALL_TAXI_BUTTON = (By.XPATH, "//button[contains(., 'Вызвать такси')]")
    BOOK_DRIVE_BUTTON = (By.XPATH, "//button[contains(., 'Забронировать')]")
    TRANSPORT_TYPES_SELECTOR = (By.CSS_SELECTOR, ".transport-types, .transport-type-list")

    def _first_available(self, locators):
        """Возвращает первый локатор, подходящий для find; не вызывает исключение, а возвращает элемент."""
        for loc in locators:
            try:
                el = self.wait.until(EC.presence_of_element_located(loc))
                if el:
                    return el
            except Exception:
                continue
        raise Exception("Элемент не найден ни по одному из локаторов: %s" % locators)

    def wait_for_page_ready(self):
        # ждём появления хотя бы одного видимого инпута
        self._first_available(self.FROM_INPUT_OPTIONS)
        self._first_available(self.TO_INPUT_OPTIONS)
        # и карты/контейнера маршрутов (один из)
        for loc in self.ROUTE_SELECTION_OPTIONS + self.MAP_POINT_OPTIONS:
            try:
                self.wait.until(EC.presence_of_element_located(loc))
            except Exception:
                pass
        return True

    def enter_from_preset(self, address_text):
        # клик по полю From и выбор пресета
        el = self._first_available(self.FROM_INPUT_OPTIONS)
        el.click()
        preset_xpath = (By.XPATH, self.PRESET_ITEM_TEMPLATE.format(address=address_text))
        self.click(preset_xpath)

    def enter_to_preset(self, address_text):
        el = self._first_available(self.TO_INPUT_OPTIONS)
        el.click()
        preset_xpath = (By.XPATH, self.PRESET_ITEM_TEMPLATE.format(address=address_text))
        self.click(preset_xpath)

    def are_map_points_displayed(self, expected_count=2):
        # пробуем найти по множеству селекторов
        for loc in self.MAP_POINT_OPTIONS:
            try:
                elements = self.wait.until(EC.presence_of_all_elements_located(loc))
                if len(elements) >= expected_count:
                    return True
            except Exception:
                continue
        return False

    def is_route_selection_block_visible(self):
        for loc in self.ROUTE_SELECTION_OPTIONS:
            if self.is_visible_quiet(loc):
                return self.find(loc)
        raise AssertionError("Блок выбора маршрута не найден")

    def switch_route_tab(self, tab_name):
        tab_locator = (By.XPATH, self.ROUTE_TAB_BY_NAME.format(name=tab_name))
        self.click(tab_locator)

    def get_active_route_tab_text(self):
        # ищем активный таб по распространённым классам
        possible_active = [
            (By.CSS_SELECTOR, ".route-tab.active"),
            (By.CSS_SELECTOR, ".route-tab.is-active"),
            (By.CSS_SELECTOR, ".tabs button[aria-pressed='true']"),
            (By.CSS_SELECTOR, ".tabs .active")
        ]
        for loc in possible_active:
            try:
                el = self.find(loc)
                return el.text.strip()
            except Exception:
                continue
        # fallback: пробуем все табы и ищем класс active
        all_tabs = self.driver.find_elements("xpath", "//button")
        for t in all_tabs:
            try:
                cls = t.get_attribute("class") or ""
                if "active" in cls or "is-active" in cls or t.get_attribute("aria-pressed") == "true":
                    return t.text.strip()
            except Exception:
                continue
        return None

    def hover(self, element):
        from selenium.webdriver import ActionChains
        ActionChains(self.driver).move_to_element(element).perform()

    def click_call_taxi(self):
        self.click(self.CALL_TAXI_BUTTON)

    def click_book_drive(self):
        self.click(self.BOOK_DRIVE_BUTTON)
