import allure
import pytest
from selenium.webdriver.support.ui import WebDriverWait

from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import ORDER_DATA


@allure.feature("Order Flow")
class TestOrderFlow:

    @pytest.mark.xfail(reason="Баг UI: кнопка 'Да' в попапе подтверждения не реагирует на клики (форма не отправляется)", strict=False)
    @pytest.mark.parametrize("entry_point", ["top", "bottom"])
    @pytest.mark.parametrize("data", ORDER_DATA)
    @allure.title("Позитивный сценарий заказа через {entry_point}")
    def test_order_success(self, driver, entry_point, data):
        main = MainPage(driver)
        if entry_point == "top":
            main.click_order_top()
        else:
            main.click_order_bottom()

        order = OrderPage(driver)
        order.fill_first_form(
            data["name"], data["surname"], data["address"],
            data["metro"], data["phone"]
        )
        order.fill_second_form(
            data["date"], data["rental_period"],
            data["color"], data["comment"]
        )
        order.confirm_order()

        success = order.get_success_message()
        assert "Заказ оформлен" in success

    @allure.title("Переход на главную по логотипу Самоката")
    def test_scooter_logo_redirect(self, driver):
        main = MainPage(driver)
        main.click_scooter_logo()
        assert driver.current_url == "https://qa-scooter.praktikum-services.ru/"

    @allure.title("Переход на Дзен по логотипу Яндекса")
    def test_yandex_logo_redirect(self, driver):
        driver.get("https://qa-scooter.praktikum-services.ru/")
        main = MainPage(driver)
        original_window = driver.current_window_handle
        main.click_yandex_logo()

        WebDriverWait(driver, 10).until(
            lambda d: len(d.window_handles) > 1
        )
        for handle in driver.window_handles:
            if handle != original_window:
                driver.switch_to.window(handle)
                break

        assert "dzen.ru" in driver.current_url