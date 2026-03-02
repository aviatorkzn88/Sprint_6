from selenium.webdriver.common.by import By

class BasePageLocators:
    YA_LOGO = [By.XPATH, './/img[@alt="Yandex"]']# логотип Яндекс
    SAMOKAT_LOGO = [By.XPATH, './/img[@alt="Scooter"]']# логотип Самокат
    ORDER_BUTTON_HEADER = [By.XPATH, './/div[contains(@class, "Header_Nav")]//button[text()="Заказать"]']# кнопка Заказать сверху
    ORDER_STATUS_LINK = [By.XPATH, './/button[text()="Статус заказа"]']# Кнопка Статус Заказа
