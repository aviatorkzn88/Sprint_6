import pytest
import allure
from pages.main_page import MainPage
from data import Urls, FAQData

class TestMainPage:
    @allure.title("Проверка выпадающего списка в разделе «Вопросы о важном»")
    @allure.description("Проверяем, что при клике на стрелочку открывается соответствующий текст ответа для каждого из 8 вопросов.")
    @pytest.mark.parametrize("question_locator, answer_locator, expected_answer", FAQData.FAQ_TEST_DATA)
    def test_faq_answers(self, driver, question_locator, answer_locator, expected_answer):
        main_page = MainPage(driver)
        driver.get(Urls.MAIN_PAGE_URL)
        main_page.click_to_faq_question(question_locator)
        actual_answer = main_page.get_faq_answer_text(answer_locator)
        assert actual_answer == expected_answer

    @allure.title("Проверка перехода на главную страницу при клике на логотип «Самоката»")
    @allure.description("Проверяем, что если нажать на логотип «Самоката», находясь на странице заказа, попадешь на главную страницу.")
    def test_scooter_logo_redirect(self, driver):
        main_page = MainPage(driver)
        driver.get(Urls.MAIN_PAGE_URL)
        main_page.click_header_order_button()
        main_page.click_scooter_logo()
        assert driver.current_url == Urls.MAIN_PAGE_URL

    @allure.title("Проверка редиректа на Дзен при клике на логотип Яндекса")
    @allure.description("Проверяем, что при клике на логотип Яндекса в новом окне через редирект откроется главная страница Дзена.")
    def test_yandex_logo_redirect(self, driver):
        main_page = MainPage(driver)
        driver.get(Urls.MAIN_PAGE_URL)
        main_page.click_yandex_logo()
        main_page.switch_to_next_window()
        main_page.wait_url_until_not_about_blank()
        assert "dzen.ru" in driver.current_url
