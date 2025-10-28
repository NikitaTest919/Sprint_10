import pytest
from data.test_data import PRESET_ADDRESS_1, PRESET_ADDRESS_2

class TestRouteRendering:
    def test_two_presets_draw_points_on_map(self, home_page):
        # Вводим два разных предустановленных адреса
        home_page.enter_from_preset(PRESET_ADDRESS_1)
        home_page.enter_to_preset(PRESET_ADDRESS_2)

        assert home_page.are_map_points_displayed(expected_count=2), "Ожидается 2 точки начала/конца на карте"
