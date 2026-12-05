from selenium.webdriver.common.by import By


class OrderPageLocators:
    # Шаг 1: «Для кого самокат». contains() вместо точного совпадения:
    # не зависим от деталей плейсхолдера вроде «?» в конце.
    NAME_INPUT = (By.XPATH, "//input[contains(@placeholder,'* Имя')]")
    SURNAME_INPUT = (By.XPATH, "//input[contains(@placeholder,'* Фамилия')]")
    ADDRESS_INPUT = (By.XPATH, "//input[contains(@placeholder,'Адрес')]")
    METRO_INPUT = (By.XPATH, "//input[contains(@placeholder,'Станция метро')]")
    PHONE_INPUT = (By.XPATH, "//input[contains(@placeholder,'Телефон')]")
    NEXT_BUTTON = (By.XPATH, "//button[normalize-space()='Далее']")

    # Опция станции метро в дропдауне. ВАЖНО: скобка contains() закрыта до and —
    # иначе условие попадает внутрь аргумента и XPath становится невалидным.
    METRO_OPTION_XPATH = (
        "//*[contains(@class,'select-search__option') "
        "and normalize-space(.)='{station}']"
    )

    # Шаг 2: «Про аренду»
    DATE_INPUT = (By.XPATH, "//input[contains(@placeholder,'Когда привезти')]")
    RENTAL_PERIOD = (
        By.XPATH,
        "//div[contains(@class,'Dropdown-placeholder')] "
        "| //div[contains(@class,'Dropdown-root')]",
    )
    COMMENT_INPUT = (By.XPATH, "//input[contains(@placeholder,'Комментарий')]")

    # Кнопка отправки: шапочную «Заказать» отсекаем через not(ancestor::Header).
    # Порядок закрытия скобок: 'Header') — закрывает contains, ] — предикат div,
    # ) — not(), ] — предикат button.
    ORDER_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Заказать' "
        "and not(ancestor::div[contains(@class,'Header')])]",
    )

    # Опция срока аренды в выпадающем списке
    RENTAL_PERIOD_OPTION_XPATH = (
        "//div[contains(@class,'Dropdown-option') "
        "and normalize-space(text())='{}']"
    )

    # Чекбокс цвета: кликаем по родительскому label
    COLOR_LABEL_XPATH = "//input[@id='{}']/parent::label"

    # Попап подтверждения — по тексту: классы между рендерами меняются
    CONFIRM_POPUP = (By.XPATH, "//div[contains(text(),'Хотите оформить заказ?')]")

    @staticmethod
    def metro_option(station):
        """Локатор конкретной станции метро в дропдауне."""
        return (
            By.XPATH,
            OrderPageLocators.METRO_OPTION_XPATH.format(station=station),
        )

    @staticmethod
    def rental_period_option(period):
        """Локатор конкретного срока аренды в выпадающем списке."""
        return (
            By.XPATH,
            OrderPageLocators.RENTAL_PERIOD_OPTION_XPATH.format(period),
        )

    @staticmethod
    def color_label(color):
        """Локатор чекбокса цвета ('black'/'grey') через его label."""
        return (By.XPATH, OrderPageLocators.COLOR_LABEL_XPATH.format(color))
