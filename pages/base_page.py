from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Базовая страница: все обращения к driver и WebDriverWait — только здесь.
    Страницы наследуются от неё и переиспользуют эти методы."""

    TIMEOUT = 10  # единый таймаут ожиданий для всего проекта

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.TIMEOUT)

    # --- Навигация ---

    def open(self, url):
        """Открывает страницу по указанному URL."""
        self.driver.get(url)

    def get_current_url(self):
        """Возвращает URL текущей страницы (замена driver.current_url в тестах)."""
        return self.driver.current_url

    # --- Ожидания и поиск ---

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def wait_for_visibility(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_for_non_empty_text(self, locator):
        """Ждёт, пока у элемента появится непустой текст, и возвращает элемент.
        visibility_of_element_located недостаточно: во время анимации
        элемент может считаться видимым с ещё пустым текстом."""
        self.wait_for_visibility(locator)
        self.wait.until(lambda d: d.find_element(*locator).text.strip() != "")
        return self.find(locator)

    def click_if_appears(self, locator, timeout=3):
        """Кликает по элементу, если он появился за timeout секунд; иначе тихо
        пропускает. Нужен для необязательных элементов вроде куки-баннера."""
        short_wait = WebDriverWait(self.driver, timeout)
        try:
            short_wait.until(EC.element_to_be_clickable(locator)).click()
        except TimeoutException:
            pass

    # --- Действия с элементами ---

    def scroll_to(self, locator):
        """Прокручивает страницу к элементу — без клика.
        Нужна для элементов за пределами экрана (баннер, FAQ, дропдауны)."""
        element = self.wait_for_visibility(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

    def click(self, locator):
        """Кликает по элементу: ждёт кликабельности и скроллит к нему."""
        element = self.wait_for_clickable(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        element.click()

    def click_after_scroll(self, locator):
        """Сначала прокрутка к элементу, затем ожидание кликабельности и клик.
        Отличие от click(): прокрутка выполняется до ожидания — важно для
        опций дропдаунов, которые появляются за пределами видимой области."""
        self.scroll_to(locator)
        self.wait_for_clickable(locator).click()

    def fill(self, locator, text):
        element = self.wait_for_visibility(locator)
        element.clear()
        element.send_keys(text)

    def type_in(self, locator, text):
        """Кликает по полю и вводит текст — для полей, реагирующих на фокус
        и ввод (дропдаун станции метро, календарь)."""
        element = self.wait_for_clickable(locator)
        element.click()
        element.send_keys(text)

    def type_in_and_confirm(self, locator, text, key):
        """Вводит текст и подтверждает клавишей (например, Enter — для календаря)."""
        element = self.wait_for_clickable(locator)
        element.send_keys(text)
        element.send_keys(key)

    def press_key(self, locator, key):
        """Нажимает служебную клавишу в поле (Escape, Enter и т.п.)."""
        self.wait_for_clickable(locator).send_keys(key)

    def get_text(self, locator):
        """Возвращает видимый текст элемента (замена element.text в тестах)."""
        return self.wait_for_visibility(locator).text

    # --- Работа с окнами браузера ---

    def get_current_window_handle(self):
        """Возвращает дескриптор текущего окна."""
        return self.driver.current_window_handle

    def switch_to_new_window(self, original_handle):
        """Дожидается открытия нового окна и переключается на него."""
        self.wait.until(lambda d: len(d.window_handles) > 1)
        for handle in self.driver.window_handles:
            if handle != original_handle:
                self.driver.switch_to.window(handle)
                break
