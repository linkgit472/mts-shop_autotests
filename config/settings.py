class Config:
    BASE_URL: str = "https://shop.mts.ru/"
    CART_URL: str = "https://shop.mts.ru/personal/basket"
    API_BASE_URL: str = "https://shop.mts.ru"
    DEFAULT_TIMEOUT: int = 15

    API_HEADERS: dict[str, str] = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
        ),
        "Accept": "application/json, text/plain, */*",
        "Referer": "https://shop.mts.ru/",
    }
