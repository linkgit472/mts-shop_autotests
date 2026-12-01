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
        """Открывает выбор региона через JS-клик и выбирает указанный город.

        Args:
            city_name: Название целевого города (например, 'Санкт-Петербург').
        """
        city_btn = self.find_visible(self.CITY_BUTTON)
        self.driver.execute_script("arguments[0].click();", city_btn)
        city_option = (
            By.XPATH,
            f"//button[contains(text(), '{city_name}')]",
        )
        self.click(city_option)

    @allure.step("Получить отображаемый город в шапке")
    def get_current_city_name(self) -> str:
        """Возвращает название текущего выбранного города из шапки сайта.

        Returns:
            str: Название города.
        """
        return self.get_text(self.CITY_BUTTON)

    @allure.step("Выполнить поиск по запросу: {query}")
    def search_product(self, query: str) -> None:
        """Открывает поисковый попап, вводит запрос и запускает поиск нажатием Enter.

        Args:
            query: Поисковый запрос (название товара или бренда).
        """
        self.click(self.SEARCH_INPUT)
        self.find_visible(self.SEARCH_POPUP_SUGGESTS_TITLE)
        popup_input = self.find_visible(self.SEARCH_POPUP_INPUT)
        popup_input.clear()
        popup_input.send_keys(query + Keys.ENTER)

    @allure.step("Получить название первого товара в выдаче")
    def get_first_product_title(self) -> str:
        """Дожидается закрытия поискового попапа и возвращает название первой карточки товара.

        Если видимый текст ссылки пуст, берет значение из атрибута 'aria-label'.

        Returns:
            str: Название первого товара или пустая строка, если заголовки не найдены.
        """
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
        """Проверяет видимость заглушки об отсутствии результатов по поисковому запросу.

        Returns:
            bool: True, если сообщение об отсутствии товаров отображается на экране.
        """
        return self.find_visible(self.EMPTY_SEARCH_MESSAGE).is_displayed()

    @allure.step("Добавить первый товар в корзину и закрыть окно комплекта при появлении")
    def add_first_product_to_cart(self) -> None:
        """Нажимает кнопку 'Купить' у первого товара и закрывает всплывающее окно комплекта, если оно появилось."""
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
        """Ожидает обновления счётчика корзины (> 0) и возвращает текущее количество товаров.

        Returns:
            int: Количество единиц товара на иконке корзины.
        """
        self.wait.until(
            lambda d: self.extract_digits(self.get_text(self.CART_COUNTER)) > 0,
            message="Счетчик товаров в корзине не обновился (остался 0) после нажатия 'Купить'",
        )
        return self.extract_digits(self.get_text(self.CART_COUNTER))

    @allure.step("Перейти в корзину по клику на иконку в шапке")
    def go_to_cart(self) -> None:
        """Выполняет клик по кнопке корзины в шапке сайта."""
        self.click(self.CART_BUTTON)
