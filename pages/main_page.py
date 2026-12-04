from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    def accept_cookies(self):
        """Закрывает баннер куки, если он показан; иначе ничего не делает."""
        self.click_if_appears(MainPageLocators.COOKIE_ACCEPT_BUTTON)

    def click_order_top(self):
        self.click(MainPageLocators.ORDER_BUTTON_TOP)

    def click_order_bottom(self):
        self.click(MainPageLocators.ORDER_BUTTON_BOTTOM)

    def click_order_button(self, key):
        """Кликает по кнопке «Заказать»: 'top' — в шапке, 'bottom' — ниже.
        Условие живёт в пейдже, а не в тесте — тест остаётся однозначным."""
        actions = {
            "top": self.click_order_top,
            "bottom": self.click_order_bottom,
        }
        actions[key]()

    def click_faq_question(self, index):
        """Кликает строго по вопросу с нужным индексом — не по первому попавшемуся."""
        self.click_after_scroll(MainPageLocators.faq_question(index))

    def get_faq_answer_text(self, index):
        """Возвращает полный текст ответа после раскрытия вопроса."""
        self.click_faq_question(index)
        self.wait_for_non_empty_text(MainPageLocators.faq_answer(index))
        return self.get_text(MainPageLocators.faq_answer(index))

    def click_scooter_logo(self):
        self.click(MainPageLocators.SCOOTER_LOGO)

    def click_yandex_logo(self):
        self.click(MainPageLocators.YANDEX_LOGO)
