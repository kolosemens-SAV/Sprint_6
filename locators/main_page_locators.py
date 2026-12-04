from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопки заказа (верхняя и нижняя)
    ORDER_BUTTON_TOP = (
        By.XPATH,
        "//button[text()='Заказать' and ancestor::div[contains(@class,'Header')]]",
    )
    ORDER_BUTTON_BOTTOM = (By.XPATH, "(//button[text()='Заказать'])[last()]")

    # Логотипы
    SCOOTER_LOGO = (By.XPATH, "//img[@alt='Scooter']/parent::a")
    YANDEX_LOGO = (By.XPATH, "//a[contains(@href,'yandex')]")

    # Баннер куки — необязательный элемент, есть только если куки ещё не приняты
    COOKIE_ACCEPT_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='да все привыкли'] | "
        "//button[contains(@class,'CookieButton')]",
    )

    # Шаблоны для FAQ (Вопросы о важном): список вопросов и список ответов.
    # XPath-функция position() позволяет получить элемент по его порядковому номеру.
    FAQ_QUESTIONS_XPATH = "//div[contains(@class,'accordion__button')]"
    FAQ_ANSWERS_XPATH = "//div[contains(@class,'accordion__panel')]"

    @staticmethod
    def faq_question(index):
        """Локатор вопроса FAQ по индексу (0–7): возвращает конкретный вопрос."""
        return (
            By.XPATH,
            f"({MainPageLocators.FAQ_QUESTIONS_XPATH})[{index + 1}]",
        )

    @staticmethod
    def faq_answer(index):
        """Локатор ответа FAQ по индексу (0–7): возвращает конкретный ответ."""
        return (
            By.XPATH,
            f"({MainPageLocators.FAQ_ANSWERS_XPATH})[{index + 1}]",
        )
