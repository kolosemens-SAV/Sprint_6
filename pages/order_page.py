from selenium.webdriver.common.keys import Keys

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):
    """Оформление заказа: две формы и попап подтверждения."""

    # Шаг 1: «Для кого самокат»
    def fill_first_form(self, first_name, last_name, address, metro, phone):
        """Заполняет форму «Для кого самокат» и переходит к «Про аренду»."""
        self.fill(OrderPageLocators.NAME_INPUT, first_name)
        self.fill(OrderPageLocators.SURNAME_INPUT, last_name)
        self.fill(OrderPageLocators.ADDRESS_INPUT, address)

        # Клик по полю открывает дропдаун, ждём опцию и выбираем станцию
        self.type_in(OrderPageLocators.METRO_INPUT, metro)
        self.wait_for_visibility(OrderPageLocators.metro_option(metro))
        self.click_after_scroll(OrderPageLocators.metro_option(metro))

        self.fill(OrderPageLocators.PHONE_INPUT, phone)
        self.click(OrderPageLocators.NEXT_BUTTON)

    # Шаг 2: «Про аренду»
    def fill_second_form(self, date, period, color, comment):
        """Заполняет форму «Про аренду». Отправку делает submit_order_form()."""
        self.type_in_and_confirm(OrderPageLocators.DATE_INPUT, date, Keys.ENTER)

        self.click(OrderPageLocators.RENTAL_PERIOD)
        self.wait_for_visibility(OrderPageLocators.rental_period_option(period))
        self.click_after_scroll(OrderPageLocators.rental_period_option(period))

        self.click(OrderPageLocators.color_label(color))
        self.fill(OrderPageLocators.COMMENT_INPUT, comment)

    def submit_order_form(self):
        """Нажимает «Заказать» — открывается попап подтверждения."""
        self.click(OrderPageLocators.ORDER_BUTTON)

    def wait_for_confirm_popup(self):
        """Ждёт появления попапа подтверждения заказа."""
        self.wait_for_visibility(OrderPageLocators.CONFIRM_POPUP)

    def get_confirm_popup_text(self):
        """Возвращает текст попапа подтверждения заказа."""
        return self.get_text(OrderPageLocators.CONFIRM_POPUP)
