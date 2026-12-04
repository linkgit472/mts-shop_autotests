import allure
import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from pages.cart_page import CartPage
from pages.main_page import MainPage


@allure.feature("UI Корзина")
@pytest.mark.ui
class TestCartUI:
    """Набор UI-тестов для проверки функциональности корзины интернет-магазина."""

    @allure.story("Добавление товара в корзину")
    @allure.title("Добавление товара в корзину и обновление счетчика в шапке")
    def test_add_product_to_cart(self, driver: WebDriver) -> None:
        """Проверяет добавление первого товара с главной страницы и увеличение бейджа корзины до 1."""
        main_page = MainPage(driver)
        main_page.open()
        main_page.add_first_product_to_cart()

        badge_count: int = main_page.get_cart_badge_count()
        assert badge_count == 1, f"Ожидался счетчик корзины '1', но получено '{badge_count}'"

    @allure.story("Управление количеством товаров в корзине")
    @allure.title("Увеличение количества товара в корзине и пересчет итоговой цены")
    def test_increase_product_quantity_in_cart(self, driver: WebDriver) -> None:
        """Проверяет, что увеличение количества товара на 1 единицу в корзине корректно удваивает итоговую стоимость."""
        main_page = MainPage(driver)
        cart_page = CartPage(driver)

        main_page.open()
        main_page.add_first_product_to_cart()
        main_page.get_cart_badge_count()

        main_page.go_to_cart()
        initial_price: int = cart_page.get_total_price()
        assert initial_price > 0, "Начальная цена товара в корзине должна быть больше 0"

        cart_page.increase_quantity_and_wait_recalc(initial_price)
        updated_price: int = cart_page.get_total_price()

        assert updated_price == initial_price * 2, (
            f"Ожидалась удвоенная сумма {initial_price * 2} ₽, но получено {updated_price} ₽"
        )
