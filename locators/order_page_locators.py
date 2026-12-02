from selenium.webdriver.common.by import By


class OrderPageLocators:
    # Шаг 1: Для кого самокат
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

    # Шаг 2: Про аренду
    DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD = (By.XPATH, "//div[contains(@class,'Dropdown-placeholder')]")
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (
        By.XPATH,
        "//button[text()='Заказать' and contains(@class,'Button_Button')]"
    )

    # Попап подтверждения
    YES_BUTTON = (By.XPATH, "//button[text()='Да']")

    # Попап успеха
    SUCCESS_MESSAGE = (
        By.XPATH,
        "//div[contains(@class,'Order_ModalHeader') and contains(text(),'Заказ оформлен')]"
    )