import allure
import pytest

from data import BASE_URL, ORDER_DATA, ORDER_CONFIRM_TEXT
from pages.main_page import MainPage
from pages.order_page import OrderPage


@allure.feature("Оформление заказа")
class TestOrderFlow:

    @allure.title("Оформление заказа: вход через кнопку «{button_key}»")
    @pytest.mark.parametrize("button_key", ["top", "bottom"])
    def test_order_success(self, driver, button_key):
        main = MainPage(driver)
        order = OrderPage(driver)

        main.open(BASE_URL)
        main.click_order_button(button_key)

        data = ORDER_DATA
        order.fill_first_form(
            data["name"],
            data["surname"],
            data["address"],
            data["metro_station"],
            data["phone"],
        )
        order.fill_second_form(
            data["delivery_date"],
            data["rental_period"],
            data["color"],
            data["comment"],
        )
        order.submit_order_form()

        order.wait_for_confirm_popup()
        popup_text = order.get_confirm_popup_text()
        assert ORDER_CONFIRM_TEXT in popup_text, (
            f"Ожидали попап «{ORDER_CONFIRM_TEXT}», получили: {popup_text}"
        )
