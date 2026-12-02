from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators


class OrderPage(BasePage):

    def fill_first_form(self, name, surname, address, metro, phone):
        self.fill(OrderPageLocators.NAME_INPUT, name)
        self.fill(OrderPageLocators.SURNAME_INPUT, surname)
        self.fill(OrderPageLocators.ADDRESS_INPUT, address)

        # Метро: вводим текст и ждём появление опции в выпадающем списке
        metro_input = self.wait.until(
            EC.element_to_be_clickable(OrderPageLocators.METRO_INPUT)
        )
        metro_input.click()
        metro_input.send_keys(metro)

        metro_option = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//div[contains(@class,'select-search__option')]")
            )
        )
        metro_option.click()

        # Телефон
        self.fill(OrderPageLocators.PHONE_INPUT, phone)

        self.click(OrderPageLocators.NEXT_BUTTON)

    def fill_second_form(self, date, rental_period, color, comment):
        # Дата: ввод в поле даты + Enter (react-datepicker так надёжнее,
        # чем поиск дня по тексту — день «15» может найтись в соседнем месяце)
        date_input = self.wait.until(
            EC.element_to_be_clickable(OrderPageLocators.DATE_INPUT)
        )
        date_input.send_keys(date)
        date_input.send_keys(Keys.ENTER)
        # Закрываем календарь, если он остался открытым и перекрывает другие поля
        date_input.send_keys(Keys.ESCAPE)

        # Срок аренды
        self.click(OrderPageLocators.RENTAL_PERIOD)
        self.click(
            (By.XPATH,
             f"//div[contains(@class,'Dropdown-option') and text()='{rental_period}']")
        )

        # Цвет: кликаем по чекбоксу через его label
        self.click(
            (By.XPATH, f"//input[@id='{color}']/parent::label")
        )

        if comment:
            self.fill(OrderPageLocators.COMMENT_INPUT, comment)

        self.click(OrderPageLocators.ORDER_BUTTON)

    def confirm_order(self):
        self.click(OrderPageLocators.YES_BUTTON)

    def get_success_message(self):
        return self.find(OrderPageLocators.SUCCESS_MESSAGE).text
