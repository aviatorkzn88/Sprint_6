import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import Urls, OrderData

class TestOrderPage:
    @allure.title("Позитивный сценарий заказа самоката")
    @pytest.mark.parametrize("entry_point, user_data", [
        ("верхняя кнопка", OrderData.USER_1),
        ("нижняя кнопка", OrderData.USER_2)
    ])
    def test_order_flow_success(self, driver, entry_point, user_data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        with allure.step(f"Открыть главную страницу и нажать на заказ ({entry_point})"):
            driver.get(Urls.MAIN_PAGE_URL)
            if entry_point == "верхняя кнопка":
                main_page.click_header_order_button()
            else:
                main_page.click_middle_order_button()

        order_page.fill_first_order_form(*user_data[:5])
        order_page.fill_second_order_form(*user_data[5:])
        
        with allure.step("Подтвердить заказ и проверить результат"):
            order_page.confirm_order()
            assert order_page.check_order_success_modal()
