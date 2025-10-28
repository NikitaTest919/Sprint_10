import pytest
from pages.taxi_modal import TaxiModal
from data.test_data import PRESET_ADDRESS_1, PRESET_ADDRESS_2, TARIFFS_TAXI, TEST_PHONE, PAYMENT_METHOD

class TestTaxiTariffOrder:
    def test_open_taxi_modal_and_tariffs_present(self, home_page):
        home = home_page
        home.enter_from_preset(PRESET_ADDRESS_1)
        home.enter_to_preset(PRESET_ADDRESS_2)
        home.switch_route_tab("Быстрый")
        home.click_call_taxi()

        modal = TaxiModal(home.driver)
        modal.wait_until_open()
        names = modal.get_tariff_names()
        for t in TARIFFS_TAXI:
            assert any(t in name for name in names), f"Тариф {t} должен присутствовать в модальном окне"

    def test_hover_info_shows_tooltip(self, home_page):
        home = home_page
        home.enter_from_preset(PRESET_ADDRESS_1)
        home.enter_to_preset(PRESET_ADDRESS_2)
        home.switch_route_tab("Быстрый")
        home.click_call_taxi()

        modal = TaxiModal(home.driver)
        modal.wait_until_open()

        # Hover по иконке информационного поля первого тарифа
        tip = modal.hover_info_icon_of_tariff(index=0)
        assert tip and len(tip) > 0

    @pytest.mark.xfail(reason="Баг AAA-001: полный флоу заказа такси нестабилен/не отображается окно завершения")
    def test_full_taxi_order_flow_select_worker(self, home_page):
        home = home_page
        home.enter_from_preset(PRESET_ADDRESS_1)
        home.enter_to_preset(PRESET_ADDRESS_2)
        home.switch_route_tab("Быстрый")
        home.click_call_taxi()

        modal = TaxiModal(home.driver)
        modal.wait_until_open()
        modal.select_tariff("Рабочий")
        modal.fill_phone(TEST_PHONE)
        modal.fill_payment(PAYMENT_METHOD)
        modal.click_enter_number_and_order()
