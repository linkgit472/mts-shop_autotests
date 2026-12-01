from typing import Any
import allure
import requests
from config.settings import Config


class ShopAPIClient:
    def __init__(self, base_url: str = Config.API_BASE_URL) -> None:
        self.base_url: str = base_url
        self.session: requests.Session = requests.Session()
        self.session.headers.update(Config.API_HEADERS)
        self.session.get(self.base_url, timeout=Config.DEFAULT_TIMEOUT)

    @allure.step("{method} {endpoint} | params={params}")
    def request(self, method: str, endpoint: str, params: dict[str, Any] | None = None,
                payload: dict[str, Any] | None = None,) -> requests.Response:
        url: str = f"{self.base_url}{endpoint}"
        return self.session.request(
            method=method.upper(),
            url=url,
            params=params,
            json=payload,
            timeout=Config.DEFAULT_TIMEOUT,
        )

    def search_products(self, query: str, unavailable: bool = False, method: str = "GET") -> requests.Response:
        params: dict[str, Any] = {
            "st": query,
            "project": "shop",
            "platform": "web",
            "regionId": "770000000000000000000000000",
            "showUnavailable": str(unavailable).lower(),
        }
        return self.request(method, "/apigw/api/v2/search/products", params=params)
