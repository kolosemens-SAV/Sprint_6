from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопки заказа (верхняя и нижняя)
    ORDER_BUTTON_TOP = (
        By.XPATH,
        "//button[text()='Заказать' and ancestor::div[contains(@class,'Header')]]"
    )
    ORDER_BUTTON_BOTTOM = (By.XPATH, "(//button[text()='Заказать'])[last()]")

    # Логотипы
    SCOOTER_LOGO = (By.XPATH, "//img[@alt='Scooter']/parent::a")
    YANDEX_LOGO = (By.XPATH, "//a[contains(@href,'yandex')]")

    # FAQ (Вопросы о важном)
    FAQ_QUESTIONS = (By.XPATH, "//div[contains(@class,'accordion__button')]")
    FAQ_ANSWERS = (By.XPATH, "//div[contains(@class,'accordion__panel')]")