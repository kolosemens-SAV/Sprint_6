import allure

from data import BASE_URL, DZEN_URL
from pages.main_page import MainPage


@allure.feature("Логотипы")
class TestLogos:

    @allure.title("Клик по логотипу «Самокат» ведёт на главную страницу")
    def test_scooter_logo_opens_main_page(self, driver):
        main = MainPage(driver)
        main.open(BASE_URL)
        main.click_scooter_logo()
        assert main.get_current_url() == BASE_URL

    @allure.title("Клик по логотипу Яндекса открывает Дзен в новом окне")
    def test_yandex_logo_opens_dzen(self, driver):
        main = MainPage(driver)
        main.open(BASE_URL)
        original = main.get_current_window_handle()
        main.click_yandex_logo()
        main.switch_to_new_window(original)
        assert DZEN_URL in main.get_current_url(), (
            f"Ожидали переход на {DZEN_URL}, получили {main.get_current_url()}"
        )
