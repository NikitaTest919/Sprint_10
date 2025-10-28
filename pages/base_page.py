from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class BasePage:
    def __init__(self, driver, base_url=None, timeout=12):
        self.driver = driver
        self.base_url = base_url
        self.timeout = timeout
        self.wait = WebDriverWait(self.driver, timeout)

    def open(self, path=""):
        url = (self.base_url or "") + path
        self.driver.get(url)

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def finds(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        el = self.wait.until(EC.element_to_be_clickable(locator))
        el.click()

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def is_visible_quiet(self, locator):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def execute_js(self, script, *args):
        return self.driver.execute_script(script, *args)

    def debug_pause_in_browser(self, ms=5000):
        # вставляет setTimeout с debugger для паузы в DevTools
        script = f"setTimeout(function(){{ debugger; }},{ms});"
        self.execute_js(script)
