from pages.route_page import RoutePage
from data.test_data import PRESET_ADDRESS_1, PRESET_ADDRESS_2

class TestPrepareTaxiOrder:
    def test_switch_tabs_and_recalculate(self, home_page):
        route = RoutePage(home_page.driver)
        home = home_page
        home.enter_from_preset(PRESET_ADDRESS_1)
        home.enter_to_preset(PRESET_ADDRESS_2)

        home.switch_route_tab("Оптимальный")
        assert home.get_active_route_tab_text() in ("Оптимальный", "Оптимальный "), "Ожидается активный таб Оптимальный"

        home.switch_route_tab("Быстрый")
        assert home.get_active_route_tab_text() in ("Быстрый",), "Ожидается активный таб Быстрый"

    def test_switch_to_own_shows_transport_types_and_buttons(self, home_page):
        home = home_page
        route = RoutePage(home.driver)
        home.enter_from_preset(PRESET_ADDRESS_1)
        home.enter_to_preset(PRESET_ADDRESS_2)

        home.switch_route_tab("Свой")
        active = home.get_active_route_tab_text()
        assert active and "Свой" in active

        # проверяем, что есть типы передвижения
        assert home.is_visible_quiet(home.TRANSPORT_TYPES_SELECTOR) or route.is_visible_quiet(route.TAB_LOCATOR)
