import allure
import pytest

from pages.main_page import MainPage


@allure.feature("FAQ")
class TestFAQ:

    @pytest.mark.parametrize("index", [0, 1, 2, 3, 4, 5, 6, 7])
    @allure.title("Проверка раскрытия вопроса FAQ №{index}")
    def test_faq_item_expand(self, driver, index):
        page = MainPage(driver)
        page.click_faq_question(index)
        answer = page.get_faq_answer_text(index)
        assert len(answer) > 10, (
            f"Ответ для вопроса {index} пуст или слишком короткий: '{answer}'"
        )
