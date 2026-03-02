import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators
from selenium.webdriver.common.keys import Keys

class OrderPage(BasePage):
    @allure.step("Заполнить персональные данные")
    def fill_personal_data(self, name, last_name, address, metro_name, phone):
        self.add_text_to_element(OrderPageLocators.NAME_INPUT, name)
        self.add_text_to_element(OrderPageLocators.LAST_NAME_INPUT, last_name)
        self.add_text_to_element(OrderPageLocators.ADDRESS_INPUT, address)
        self.click_to_element(OrderPageLocators.METRO_STATION_INPUT)
        method, locator_template = OrderPageLocators.METRO_STATION_LIST_ITEM
        specific_metro = (method, locator_template.format(metro_name))
        self.scroll_to_element(specific_metro)
        self.click_to_element(specific_metro)
        self.add_text_to_element(OrderPageLocators.PHONE_NUMBER_INPUT, phone)
        self.click_to_element(OrderPageLocators.CONTINUE_BUTTON)

    @allure.step("Заполнить данные аренды")
    def fill_rent_data(self, date, period):
        self.add_text_to_element(OrderPageLocators.SELECT_DATE_INPUT, date)
        self.find_element_with_wait(OrderPageLocators.SELECT_DATE_INPUT).send_keys(Keys.ENTER)
        self.click_to_element(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
        method, locator_template = OrderPageLocators.RENTAL_PERIOD_OPTION
        specific_period = (method, locator_template.format(period))
        self.click_to_element(specific_period)

    @allure.step("Выбрать черный цвет")
    def select_black_color(self):
        self.click_to_element(OrderPageLocators.COLOR_BLACK_CHECKBOX)

    @allure.step("Выбрать серый цвет")
    def select_grey_color(self):
        self.click_to_element(OrderPageLocators.COLOR_GREY_CHECKBOX)

    @allure.step("Завершить оформление заказа")
    def finish_order(self):
        self.click_to_element(OrderPageLocators.ORDER_BUTTON)
        self.click_to_element(OrderPageLocators.YES_BUTTON)

    @allure.step("Проверить появление окна успеха")
    def is_order_success(self):
        return self.find_element_with_wait(OrderPageLocators.ORDER_CONFIRMED_MODAL).is_displayed()
