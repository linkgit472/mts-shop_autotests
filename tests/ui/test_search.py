import allure
import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from pages.main_page import MainPage


@allure.feature("UI Поиск по каталогу")
@pytest.mark.ui
class TestSearchUI:
    """Набор UI-тестов для проверки поиска товаров через строку в шапке сайта."""

    @allure.story("Позитивный поиск товаров")
    @allure.title("Поиск существующего товара по бренду ({brand})")
    @pytest.mark.parametrize("brand", ["iPhone", "Samsung"])
    def test_search_existing_product(self, driver: WebDriver, brand: str) -> None:
        """Проверяет, что поиск по названию бренда возвращает релевантный товар первым в выдаче."""
        main_page = MainPage(driver)
        main_page.open()
        main_page.search_product(brand)

        first_title: str = main_page.get_first_product_title()
        assert brand.lower() in first_title.lower(), (
            f"Ожидалось найти '{brand}', но первый товар в выдаче: '{first_title}'"
        )

    @allure.story("Негативный поиск товаров")
    @allure.title("Поиск несуществующего товара ({invalid_query})")
    @pytest.mark.parametrize("invalid_query", ["абракадабра999xyz"])
    def test_search_non_existent_product(self, driver: WebDriver, invalid_query: str) -> None:
        """Проверяет отображение заглушки об отсутствии результатов при вводе некорректного поискового запроса."""
        main_page = MainPage(driver)
        main_page.open()
        main_page.search_product(invalid_query)

        assert main_page.is_empty_search_displayed(), (
            f"Не появилось сообщение об отсутствии товаров для запроса '{invalid_query}'"
        )
