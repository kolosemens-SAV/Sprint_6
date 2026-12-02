from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    def click_order_top(self):
        self.click(MainPageLocators.ORDER_BUTTON_TOP)

    def click_order_bottom(self):
        self.click(MainPageLocators.ORDER_BUTTON_BOTTOM)

    def click_faq_question(self, index):
        # Кликаем строго по вопросу с нужным id — не по первому попавшемуся
        question = self.wait.until(
            EC.element_to_be_clickable((By.ID, f"accordion__heading-{index}"))
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", question
        )
        question.click()

    def get_faq_answer_text(self, index):
        panel_id = f"accordion__panel-{index}"
        # Ждём, пока у панели появится непустой текст —
        # это покрывает и раскрытие, и завершение анимации.
        # visibility_of_element_located недостаточно: во время анимации
        # панель может считаться видимой с ещё пустым текстом.
        WebDriverWait(self.driver, 10).until(
            lambda d: d.find_element(By.ID, panel_id).text.strip() != ""
        )
        return self.driver.find_element(By.ID, panel_id).text.strip()

    def click_scooter_logo(self):
        self.click(MainPageLocators.SCOOTER_LOGO)

    def click_yandex_logo(self):
        self.click(MainPageLocators.YANDEX_LOGO)