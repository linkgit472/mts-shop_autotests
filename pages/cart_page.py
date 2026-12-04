import allure
from selenium.webdriver.common.by import By
from config.settings import Config
from pages.base_page import BasePage


class CartPage(BasePage):
    PLUS_BUTTON = (
        By.CSS_SELECTOR,
        "button[class='input-quantity__btn input-quantity__btn--plus'] svg",
    )

    TOTAL_PRICE = (
        By.CSS_SELECTOR,
        ".purchase-info__total-sum",
    )

    @allure.step("Открыть страницу корзины")
    def open_cart(self) -> None:
        """Выполняет прямой переход на страницу корзины по URL из конфигурации."""
        self.open(Config.CART_URL)

    @allure.step("Получить итоговую стоимость заказа в рублях")
    def get_total_price(self) -> int:
        """Считывает итоговую сумму заказа со страницы и возвращает ее в виде числа.

        Returns:
            int: Итоговая стоимость товаров в корзине в рублях.
        """
        price_text: str = self.get_text(self.TOTAL_PRICE)
        return self.extract_digits(price_text)

    @allure.step("Увеличить количество товара на 1 единицу")
    def increase_quantity_and_wait_recalc(self, previous_price: int) -> None:
        """Нажимает кнопку '+' для увеличения количества товара и ждет пересчета суммы.

        Args:
            previous_price: Итоговая стоимость заказа до увеличения количества товара.
        """
        self.click(self.PLUS_BUTTON)
        # Явно ждем, пока итоговая сумма изменится после пересчета бэкендом
        self.wait.until(lambda d: self.get_total_price() > previous_price,
                        message="Итоговая сумма в корзине не увеличилась после нажатия кнопки '+'",
                        )
