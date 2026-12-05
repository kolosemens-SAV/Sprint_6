import allure
import pytest

from selenium import webdriver

from data import BASE_URL
from pages.main_page import MainPage


@pytest.fixture
def driver():
    """Фикстура: открывает главную, принимает куки, закрывает браузер после теста."""
    browser = webdriver.Chrome()
    main = MainPage(browser)

    main.open(BASE_URL)
    # Баннер про куки перекрывает нижнюю часть страницы — закрываем сразу.
    # Если баннера нет (куки уже приняты), accept_cookies тихо идёт дальше.
    main.accept_cookies()

    yield browser
    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """При падении теста прикрепляет скриншот и HTML страницы к отчёту Allure."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            allure.attach(
                driver.get_screenshot_as_png(),
                name="failure_screenshot",
                attachment_type=allure.attachment_type.PNG,
            )
            allure.attach(
                driver.page_source,
                name="failure_page_source",
                attachment_type=allure.attachment_type.HTML,
            )
