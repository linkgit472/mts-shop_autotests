import allure
import pytest
from api_clients.shop_api import ShopAPIClient


@allure.feature("API Интернет-магазина МТС")
@allure.story("Поиск товаров")
class TestShopAPI:
    """Набор автотестов для проверки API поиска товаров."""

    # ПОЗИТИВНЫЕ ПРОВЕРКИ

    @pytest.mark.api
    @allure.story("Позитивные сценарии")
    @allure.title("Поиск доступных товаров по валидному запросу ({query})")
    @pytest.mark.parametrize("query", ["iPhone", "Samsung"])
    def test_search_available_products(self, api_client: ShopAPIClient, query: str) -> None:
        """Проверяет, что по валидному запросу возвращается статус 200 и непустой список товаров."""
        response = api_client.search_products(query=query)

        with allure.step("Проверить статус-код 200"):
            assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"

        with allure.step("Проверить наличие доступных товаров"):
            body = response.json()
            assert body["error_backend"] is None, f"Ошибка бэкенда: {body['error_backend']}"

            items = body["success_response"]["items"]
            assert len(items) > 0, f"По запросу '{query}' не найдено ни одного товара"

    @pytest.mark.api
    @allure.story("Позитивные сценарии")
    @allure.title("Поиск по несуществующему запросу ({invalid_query}) возвращает пустой результат")
    @pytest.mark.parametrize("invalid_query", ["абракадабра999xyz"])
    def test_search_non_existent_product(self, api_client: ShopAPIClient, invalid_query: str) -> None:
        """Проверяет обработку поиска по несуществующему товару: HTTP 200, пустой success_response
        и код 406 внутри error_backend."""
        response = api_client.search_products(query=invalid_query)

        with allure.step("Проверить статус-код 200"):
            assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"

        with allure.step("Проверить, что бэкенд сообщил об отсутствии товаров (406) и success_response пуст"):
            body = response.json()
            assert body["success_response"] is None, (
                f"Ожидался пустой success_response, получено: {body['success_response']}")
            assert body["error_backend"]["http_status_code"] == 406

    @pytest.mark.api
    @allure.story("Позитивные сценарии")
    @allure.title("Поиск товара с отображением недоступных позиций")
    def test_search_products_with_unavailable(self, api_client: ShopAPIClient) -> None:
        """Проверяет, что поиск с флагом showUnavailable=true корректно возвращает товары."""
        response = api_client.search_products(query="iPhone", unavailable=True)

        with allure.step("Проверить статус-код 200"):
            assert response.status_code == 200, f"Ожидался код 200, получен {response.status_code}"

        with allure.step("Проверить, что выдача содержит товары"):
            body = response.json()
            assert body["error_backend"] is None, f"Ошибка бэкенда: {body['error_backend']}"

            items = body["success_response"]["items"]
            assert len(items) > 0, "При showUnavailable=true вернулся пустой список товаров"

    # НЕГАТИВНЫЕ ПРОВЕРКИ

    @pytest.mark.api
    @allure.story("Негативные сценарии")
    @allure.title("Поиск товара неподдерживаемым HTTP-методом ({method})")
    @pytest.mark.parametrize("method", ["POST", "DELETE"])
    def test_search_unsupported_method(self, api_client: ShopAPIClient, method: str) -> None:
        """Проверяет отклонение запросов с неподдерживаемыми HTTP-методами (ожидается статус 405)."""
        response = api_client.search_products(query="iPhone", method=method)

        with allure.step("Проверить статус-код 405 Method Not Allowed"):
            assert response.status_code == 405, (
                f"Ожидался статус 405 для метода {method}, но получен {response.status_code}"
            )

    @pytest.mark.api
    @allure.story("Негативные сценарии")
    @allure.title("Поиск товара по несуществующему эндпоинту API")
    def test_search_non_existent_endpoint(self, api_client: ShopAPIClient) -> None:
        """Проверяет возврат ошибки 404 Not Found при обращении к несуществующему пути API."""
        response = api_client.request(
            method="GET",
            endpoint="/apigw/api/v2/search/unknown_endpoint",
            params={"st": "iphone", "regionId": "770000000000000000000000000"},
        )

        with allure.step("Проверить статус-код 404 Not Found"):
            assert response.status_code == 404, (
                f"Ожидался статус 404 для несуществующего эндпоинта, но получен {response.status_code}"
            )
