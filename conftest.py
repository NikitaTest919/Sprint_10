import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from pages.main_page import MainPage

@pytest.fixture(scope="session")
def chrome_options():
    opts = Options()
    # Рекомендуется запускать без headless для корректного рендера SPA при отладке.
    # Для CI можно раскомментировать headless:
    # opts.add_argument("--headless=new")
    opts.add_argument("--start-maximized")
    opts.add_argument("--disable-gpu")
    return opts

@pytest.fixture(scope="function")
def driver(chrome_options):
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    # НЕ используем implicit wait в тестах, но допускаем небольшой запас для драйвера
    driver.set_window_size(1366, 900)
    try:
        yield driver
    finally:
        driver.quit()

@pytest.fixture(scope="function")
def home_page(driver):
    page = MainPage(driver, base_url="https://ez-route.stand.praktikum-services.ru/")
    page.open()
    # дождёмся, что страница SPA загрузится: метод внутри проверяет несколько вариантов
    page.wait_for_page_ready()
    return page
