import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.webdriver import WebDriver
from api_clients.shop_api import ShopAPIClient


@pytest.fixture(scope="function")
def driver():
    """Инициализирует и настраивает экземпляр браузера Chrome для каждого теста.

    Задает разрешение 1920x1080, отключает признаки автоматизации WebDriver
    и подменяет User-Agent. После завершения теста закрывает браузер.

    Yields:
        WebDriver: Настроенный экземпляр Chrome WebDriver.
    """
    options = Options()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
    )

    browser: WebDriver = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.fixture(scope="session")
def api_client() -> ShopAPIClient:
    """Создает единый экземпляр API-клиента интернет-магазина на всю тестовую сессию.

    Returns:
        ShopAPIClient: Инициализированный клиент с прогретой HTTP-сессией.
    """
    return ShopAPIClient()
