import pytest
import allure
from selenium import webdriver


@pytest.fixture()
def driver():
    """Фикстура браузера: открывает стенд Самоката и закрывает браузер после теста."""
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.get("https://qa-scooter.praktikum-services.ru")
    yield browser
    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """После каждого теста прикрепляет скриншот к Allure-отчёту."""
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        web_driver = item.funcargs.get("driver")
        if web_driver is not None:
            try:
                allure.attach(
                    web_driver.get_screenshot_as_png(),
                    name="screenshot",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception as e:
                print(f"[Allure] Не удалось сделать скриншот: {e}")
