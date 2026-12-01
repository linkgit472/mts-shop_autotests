import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage


class MainPage(BasePage):
    # Локаторы геолокации
    CITY_BUTTON = (
        By.CSS_SELECTOR,
        ".current-region__text")

    # Локаторы поиска и выдачи
    SEARCH_INPUT = (
        By.CSS_SELECTOR,
        ".header-block__catalog-controls--tablet-up input[placeholder='Поиск']",
    )

    PRODUCT_TITLES = (
        By.CSS_SELECTOR,
        "a.product-card__name-link",
    )

    EMPTY_SEARCH_MESSAGE = (
        By.CSS_SELECTOR,
        ".search-no-results-block__title",
    )
    SEARCH_POPUP_SUGGESTS_TITLE = (
        By.CSS_SELECTOR,
        "div[class='search-popup-suggests__list'] h3[class='search-popup-suggests__title']",
    )
    SEARCH_POPUP_INPUT = (
        By.CSS_SELECTOR,
        "#search-popup-field",
    )

    # Локаторы покупки и счетчика корзины
    FIRST_BUY_BUTTON = (
        By.XPATH,
        "(//button[.//div[normalize-space()='Купить']])[1]",
    )
    CLOSE_BUNDLE_MODAL_BUTTON = (
        By.CSS_SELECTOR,
        "button[aria-label='Закрыть']",
    )

    CART_COUNTER = (
        By.CSS_SELECTOR,
        ".cart-button .mdsx-counter-button__quantity",
    )

    CART_BUTTON = (
        By.CSS_SELECTOR,
        ".cart-button",
    )

    @allure.step("Сменить город на: {city_name}")
    def select_city(self, city_name: str) -> None:
        city_btn = self.find_visible(self.CITY_BUTTON)
        self.driver.execute_script("arguments[0].click();", city_btn)
        city_option = (
            By.XPATH,
            f"//button[contains(text(), '{city_name}')]",
        )
        self.click(city_option)

    @allure.step("Получить отображаемый город в шапке")
    def get_current_city_name(self) -> str:
        return self.get_text(self.CITY_BUTTON)

    @allure.step("Выполнить поиск по запросу: {query}")
    def search_product(self, query: str) -> None:
        # 1. Кликаем в строку поиска в шапке, чтобы открыть попап
        self.click(self.SEARCH_INPUT)
        # 2. Ждем появления блока «Часто ищут» (маркер открытия окна поиска)
        self.find_visible(self.SEARCH_POPUP_SUGGESTS_TITLE)
        # 3. Вводим запрос в поле внутри попапа и нажимаем Enter
        popup_input = self.find_visible(self.SEARCH_POPUP_INPUT)
        popup_input.clear()
        popup_input.send_keys(query + Keys.ENTER)

    @allure.step("Получить название первого товара в выдаче")
    def get_first_product_title(self) -> str:
        self.wait.until(
            EC.invisibility_of_element_located(self.SEARCH_POPUP_SUGGESTS_TITLE)
        )
        elements = self.wait.until(
            EC.visibility_of_all_elements_located(self.PRODUCT_TITLES)
        )
        for el in elements:
            title: str = el.text.strip() or (el.get_attribute("aria-label") or "").strip()
            if title:
                return title
        return ""

    @allure.step("Проверить отображение сообщения о пустом поиске")
    def is_empty_search_displayed(self) -> bool:
        return self.find_visible(self.EMPTY_SEARCH_MESSAGE).is_displayed()

    @allure.step("Добавить первый товар в корзину и закрыть окно комплекта при появлении")
    def add_first_product_to_cart(self) -> None:
        self.click(self.FIRST_BUY_BUTTON)
        try:
            close_btn = WebDriverWait(self.driver, 3).until(
                EC.element_to_be_clickable(self.CLOSE_BUNDLE_MODAL_BUTTON)
            )
            close_btn.click()
        except TimeoutException:
            # Окно «Выгодный комплект» не появилось — продолжаем тест
            pass

    @allure.step("Получить количество товаров на иконке корзины в шапке")
    def get_cart_badge_count(self) -> int:
        self.wait.until(
            lambda d: self.extract_digits(self.get_text(self.CART_COUNTER)) > 0,
            message="Счетчик товаров в корзине не обновился (остался 0) после нажатия 'Купить'",
        )
        return self.extract_digits(self.get_text(self.CART_COUNTER))

    @allure.step("Перейти в корзину по клику на иконку в шапке")
    def go_to_cart(self) -> None:
        self.click(self.CART_BUTTON)
