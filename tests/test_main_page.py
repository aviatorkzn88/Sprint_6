import pytest
import allure
from pages.main_page import MainPage
from data import Urls, FAQData

class TestMainPage:
    @allure.title("Проверка FAQ")
    @pytest.mark.parametrize("question_locator, answer_locator, expected_answer", FAQData.FAQ_TEST_DATA)
    def test_faq_answers(self, driver, question_locator, answer_locator, expected_answer):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_to_faq_question(question_locator)
        actual_answer = main_page.get_faq_answer_text(answer_locator)
        assert actual_answer == expected_answer

    @allure.title("Проверка логотипа Самоката")
    def test_scooter_logo_redirect(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_header_order_button()
        main_page.click_scooter_logo()
        assert main_page.get_current_url() == Urls.MAIN_PAGE_URL

    @allure.title("Проверка логотипа Яндекса")
    def test_yandex_logo_redirect(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_yandex_logo()
        main_page.switch_to_next_window()
        main_page.wait_url_until_not_about_blank()
        assert "dzen.ru" in main_page.get_current_url()
