import allure
import pytest

from data import FAQ_DATA
from pages.main_page import MainPage


@allure.feature("FAQ")
class TestFAQ:

    @pytest.mark.parametrize("index", range(len(FAQ_DATA)))
    @allure.title("Проверка полного текста ответа на вопрос FAQ №{index}")
    def test_faq_answer_text(self, driver, index):
        """При клике на вопрос раскрывается ответ с точным текстом из эталона."""
        page = MainPage(driver)

        # Кликаем по вопросу и получаем текст ответа одним методом страницы:
        # get_faq_answer_text сам раскрывает аккордеон и ждёт непустой текст
        actual_answer = page.get_faq_answer_text(index)
        expected_answer = FAQ_DATA[index]["answer"]

        assert actual_answer == expected_answer, (
            f"Текст ответа не совпадает для вопроса №{index} "
            f"«{FAQ_DATA[index]['question']}».\n"
            f"Ожидали: {expected_answer!r}\n"
            f"Получили: {actual_answer!r}"
        )
