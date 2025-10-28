import pytest
from data.test_data import PRESET_ADDRESS_1, PRESET_ADDRESS_2

class TestRouteSelectionBlock:
    def test_block_with_route_options_shown_for_different_addresses(self, home_page):
        home_page.enter_from_preset(PRESET_ADDRESS_1)
        home_page.enter_to_preset(PRESET_ADDRESS_2)
        block = home_page.is_route_selection_block_visible()
        assert block is not None

    @pytest.mark.xfail(reason="Баг: при одинаковых адресах блок показывает некорректную информацию")
    def test_block_shows_zero_time_for_same_addresses(self, home_page):
        home_page.enter_from_preset(PRESET_ADDRESS_1)
        home_page.enter_to_preset(PRESET_ADDRESS_1)
        block = home_page.is_route_selection_block_visible()
        assert "Авто Бесплатно В пути 0 мин." in block.text
