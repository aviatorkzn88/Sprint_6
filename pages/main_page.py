import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.base_page_locators import BasePageLocators
from data import Urls

class MainPage(BasePage):
    @allure.step("Открыть главную страницу Самоката")
    def open_main_page(self):
        self.open_url(Urls.MAIN_PAGE_URL)

    @allure.step("Кликнуть на вопрос в FAQ")
    def click_to_faq_question(self, question_locator):
        self.scroll_to_element(question_locator)
        self.click_to_element(question_locator)

    @allure.step("Получить текст ответа в FAQ")
    def get_faq_answer_text(self, answer_locator):
        return self.get_text_from_element(answer_locator)

    @allure.step("Нажать верхнюю кнопку 'Заказать'")
    def click_header_order_button(self):
        self.click_to_element(BasePageLocators.ORDER_BUTTON_HEADER)

    @allure.step("Нажать нижнюю кнопку 'Заказать'")
    def click_middle_order_button(self):
        self.scroll_to_element(MainPageLocators.ORDER_BUTTON_MIDDLE)
        self.click_to_element(MainPageLocators.ORDER_BUTTON_MIDDLE)

    @allure.step("Нажать на логотип 'Самокат'")
    def click_scooter_logo(self):
        self.click_to_element(BasePageLocators.SAMOKAT_LOGO)

    @allure.step("Нажать на логотип 'Яндекс'")
    def click_yandex_logo(self):
        self.click_to_element(BasePageLocators.YA_LOGO)
