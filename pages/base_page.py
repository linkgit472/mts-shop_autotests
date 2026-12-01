import re
import allure
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from config.settings import Config


class BasePage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.wait: WebDriverWait = WebDriverWait(driver, Config.DEFAULT_TIMEOUT)

    @allure.step("Открыть страницу: {url}")
    def open(self, url: str = Config.BASE_URL) -> None:
        self.driver.get(url)

    @allure.step("Дождаться видимости элемента: {locator}")
    def find_visible(self, locator: tuple[str, str]) -> WebElement:
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Дождаться кликабельности и нажать на элемент: {locator}")
    def click(self, locator: tuple[str, str]) -> None:
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("Ввести текст '{text}' в поле: {locator}")
    def fill(self, locator: tuple[str, str], text: str) -> None:
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Получить текст элемента: {locator}")
    def get_text(self, locator: tuple[str, str]) -> str:
        return self.find_visible(locator).text.strip()

    @staticmethod
    def extract_digits(text: str) -> int:
        digits: str = re.sub(r"\D", "", text)
        return int(digits) if digits else 0
