import allure
from selenium.webdriver.chrome.webdriver import WebDriver
from pages.main_page import MainPage


@allure.feature("UI Геолокация")
class TestRegionUI:

    @allure.title("Смена города в шапке сайта")
    def test_change_city(self, driver: WebDriver) -> None:
        target_city: str = "Санкт-Петербург"
        main_page = MainPage(driver)

        main_page.open()
        main_page.select_city(target_city)

        displayed_city: str = main_page.get_current_city_name()
        assert target_city in displayed_city, (
            f"Ожидался город '{target_city}', но в шапке отображается '{displayed_city}'"
        )
