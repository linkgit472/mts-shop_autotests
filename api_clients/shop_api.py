from typing import Any
import allure
import requests
from config.settings import Config


class ShopAPIClient:
    """API-клиент для взаимодействия с бэкендом интернет-магазина."""
    def __init__(self, base_url: str = Config.API_BASE_URL) -> None:
        """Инициализирует HTTP-сессию, устанавливает базовые заголовки и прогревает куки.

        Args:
            base_url: Базовый URL API. По умолчанию берется из Config.API_BASE_URL.
        """
        self.base_url: str = base_url
        self.session: requests.Session = requests.Session()
        self.session.headers.update(Config.API_HEADERS)
        self.session.get(self.base_url, timeout=Config.DEFAULT_TIMEOUT)

    @allure.step("{method} {endpoint} | params={params}")
    def request(self, method: str, endpoint: str, params: dict[str, Any] | None = None,
                payload: dict[str, Any] | None = None,) -> requests.Response:
        """Выполняет базовый HTTP-запрос к указанному эндпоинту.

        Args:
            method: HTTP-метод (GET, POST, PUT, DELETE и т.д.).
            endpoint: Относительный путь эндпоинта.
            params: Словарь query-параметров запроса.
            payload: Тело запроса в формате JSON.

        Returns:
            requests.Response: Объект ответа от сервера.
        """
        url: str = f"{self.base_url}{endpoint}"
        return self.session.request(
            method=method.upper(),
            url=url,
            params=params,
            json=payload,
            timeout=Config.DEFAULT_TIMEOUT,
        )

    @allure.step("Поиск товаров по запросу '{query}' (unavailable={unavailable})")
    def search_products(self, query: str, unavailable: bool = False, method: str = "GET") -> requests.Response:
        """Отправляет запрос на поиск товаров в каталоге.

        Args:
            query: Поисковая фраза (название бренда, модели или категории).
            unavailable: Флаг отображения товаров, которых нет в наличии.
            method: HTTP-метод запроса (по умолчанию 'GET', переопределяется для негативных тестов).

        Returns:
            requests.Response: Ответ API со списком найденных товаров или структурой ошибки.
        """
        params: dict[str, Any] = {
            "st": query,
            "project": "shop",
            "platform": "web",
            "regionId": "77000000000000000000000000",
            "showUnavailable": str(unavailable).lower(),
        }
        return self.request(method, "/apigw/api/v2/search/products", params=params)
