import re
import allure
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from config.settings import Config


class BasePage:
    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует базовую страницу и объект явных ожиданий.

        Args:
            driver: Экземпляр Selenium WebDriver.
        """
        self.driver: WebDriver = driver
        self.wait: WebDriverWait = WebDriverWait(driver, Config.DEFAULT_TIMEOUT)

    @allure.step("Открыть страницу: {url}")
    def open(self, url: str = Config.BASE_URL) -> None:
        """Переходит по указанному URL.

        Args:
            url: Целевой адрес страницы. По умолчанию используется Config.BASE_URL.
        """
        self.driver.get(url)

    @allure.step("Дождаться видимости элемента: {locator}")
    def find_visible(self, locator: tuple[str, str]) -> WebElement:
        """Ожидает появления элемента в DOM и его видимости на странице.

        Args:
            locator: Кортеж вида (By.<STRATEGY>, 'selector').

        Returns:
            WebElement: Найденный видимый веб-элемент.
        """
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Дождаться кликабельности и нажать на элемент: {locator}")
    def click(self, locator: tuple[str, str]) -> None:
        """Ожидает кликабельности элемента и выполняет клик по нему.

        Args:
            locator: Кортеж вида (By.<STRATEGY>, 'selector').
        """
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("Ввести текст '{text}' в поле: {locator}")
    def fill(self, locator: tuple[str, str], text: str) -> None:
        """Очищает текстовое поле и вводит в него переданную строку.

        Args:
            locator: Кортеж вида (By.<STRATEGY>, 'selector').
            text: Текст для ввода в поле.
        """
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Получить текст элемента: {locator}")
    def get_text(self, locator: tuple[str, str]) -> str:
        """Извлекает видимый текст элемента без крайних пробелов.

        Args:
            locator: Кортеж вида (By.<STRATEGY>, 'selector').

        Returns:
            str: Очищенный текст элемента.
        """
        return self.find_visible(locator).text.strip()

    @staticmethod
    def extract_digits(text: str) -> int:
        """Извлекает все цифры из строки и преобразует их в целое число.

        Используется для парсинга цен и счетчиков (например, '12 990 ₽' -> 12990).

        Args:
            text: Исходная строка с цифрами и посторонними символами.

        Returns:
            int: Извлеченное число или 0, если цифры в строке отсутствуют.
        """
        digits: str = re.sub(r"\D", "", text)
        return int(digits) if digits else 0
