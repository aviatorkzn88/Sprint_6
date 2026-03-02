import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import Urls, OrderData

class TestOrderPage:
    @allure.title("Заказ через верхнюю кнопку (черный самокат)")
    def test_order_via_header_button(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        main_page.open_main_page()
        main_page.click_header_order_button()
        
        order_page.fill_personal_data(*OrderData.USER_1[:5])
        order_page.fill_rent_data(*OrderData.USER_1[5:7])
        order_page.select_black_color()
        order_page.finish_order()
        
        assert order_page.is_order_success()

    @allure.title("Заказ через нижнюю кнопку (серый самокат)")
    def test_order_via_middle_button(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        main_page.open_main_page()
        main_page.click_middle_order_button()
        
        order_page.fill_personal_data(*OrderData.USER_2[:5])
        order_page.fill_rent_data(*OrderData.USER_2[5:7])
        order_page.select_grey_color()
        order_page.finish_order()
        
        assert order_page.is_order_success()
