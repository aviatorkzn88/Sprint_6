from selenium.webdriver.common.by import By

class OrderPageLocators:
    # Для кого самокат
    NAME_INPUT = [By.XPATH, './/input[@placeholder="* Имя"]']# Поле ввода Имя
    LAST_NAME_INPUT = [By.XPATH, './/input[@placeholder="* Фамилия"]']# Поле ввода Фамилия
    ADDRESS_INPUT = [By.XPATH, './/input[@placeholder="* Адрес: куда привезти заказ"]']# Поле ввода Адрес
    METRO_STATION_INPUT = [By.XPATH, './/input[@placeholder="* Станция метро"]']# Поле ввода Стания метро
    METRO_STATION_LIST_ITEM = [By.XPATH, ".//*[contains(@class, 'select-search__row')]//*[text()='{}']"]# Станции в выпадающем списке
    PHONE_NUMBER_INPUT = [By.XPATH, './/input[@placeholder="* Телефон: на него позвонит курьер"]']# Поле ввода Телефон
    CONTINUE_BUTTON = [By.XPATH, './/button[text()="Далее"]']# Кнопка Далее
    # Про аренду
    SELECT_DATE_INPUT = [By.XPATH, './/input[@placeholder="* Когда привезти самокат"]']# Поле ввода Когда привезти самокат
    RENTAL_PERIOD_DROPDOWN = [By.CLASS_NAME, 'Dropdown-control']# Поле Срок аренды
    RENTAL_PERIOD_OPTION = [By.XPATH, ".//div[@class='Dropdown-menu']//div[text()='{}']"]# Выбор элемента в Выпадающий список Срок аренды
    COLOR_BLACK_CHECKBOX = [By.ID, 'black']# Чек-бокс Цвет самоката Черный жемчуг
    COLOR_GREY_CHECKBOX = [By.ID, 'grey']# Чек-бокс Цвет самоката Серая безысходность
    ORDER_BUTTON = [By.XPATH, './/div[contains(@class, "Order_Buttons")]//button[text()="Заказать"]']# кнопка Заказать
    # Подтверждение и оформление заказа
    YES_BUTTON = [By.XPATH, './/button[text()="Да"]']# Кнопка Да
    ORDER_CONFIRMED_MODAL = [By.XPATH, './/div[contains(text(), "Заказ оформлен")]']# Окно Заказ оформлен
    ORDER_CONFIRMATION_MODAL = [By.XPATH, './/div[contains(., "Хотите оформить заказ?")]'] # Окно подтверждения заказа
    