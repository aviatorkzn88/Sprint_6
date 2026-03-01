from selenium.webdriver.common.by import By


# локаторы элементов на главной странице
class MainPageLocators: 

    ORDER_BUTTON_MIDDLE = [By.XPATH, './/div[contains(@class, "Home_FinishButton")]//button[text()="Заказать"]']
    
    FAQ_QUESTION_0 = [By.ID, "accordion__heading-0"]# Вопросы: Сколько это стоит? И как оплатить?
    FAQ_ANSWER_0 = [By.ID, "accordion__panel-0"]# Ответ: Сутки — 400 рублей. Оплата курьеру — наличными или картой.
    
    FAQ_QUESTION_1 = [By.ID, "accordion__heading-1"]# Вопросы: Хочу сразу несколько самокатов! Так можно?
    FAQ_ANSWER_1 = [By.ID, "accordion__panel-1"]# Ответ: Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.
    
    FAQ_QUESTION_2 = [By.ID, "accordion__heading-2"]# Вопросы:Как рассчитывается время аренды?
    FAQ_ANSWER_2 = [By.ID, "accordion__panel-2"]# Ответ: Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.
    
    FAQ_QUESTION_3 = [By.ID, "accordion__heading-3"]# Вопросы: Можно ли заказать самокат прямо на сегодня?
    FAQ_ANSWER_3 = [By.ID, "accordion__panel-3"]# Ответ: Только начиная с завтрашнего дня. Но скоро станем расторопнее.
    
    FAQ_QUESTION_4 = [By.ID, "accordion__heading-4"]# Вопросы: Можно ли продлить заказ или вернуть самокат раньше?
    FAQ_ANSWER_4 = [By.ID, "accordion__panel-4"]# Ответ: Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.
    
    FAQ_QUESTION_5 = [By.ID, "accordion__heading-5"]# Вопросы: Вы привозите зарядку вместе с самокатом?
    FAQ_ANSWER_5 = [By.ID, "accordion__panel-5"]# Ответ: Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.
    
    FAQ_QUESTION_6 = [By.ID, "accordion__heading-6"]# Вопросы: Можно ли отменить заказ?
    FAQ_ANSWER_6 = [By.ID, "accordion__panel-6"]# Ответ: Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.
    
    FAQ_QUESTION_7 = [By.ID, "accordion__heading-7"]# Вопросы: Я жизу за МКАДом, привезёте?
    FAQ_ANSWER_7 = [By.ID, "accordion__panel-7"]# Ответ: Да, обязательно. Всем самокатов! И Москве, и Московской области.


    order_button_middle = [By.XPATH, './/div[contains(., "Home_FinishButton")]//button[text()="Заказать"]'] # Кнопка Заказать внизу
    FAQ_cost_accordion = [By.XPATH, './/div[contains(@class, "accordion__button") and contains(., "Сколько это стоит? И как оплатить?")]'] # Вопросы: Сколько это стоит? И как оплатить?
    answer_cost_accordion_panel =  [By.XPATH, './/div[contains(@class, "accordion__item") and contains(., "Сколько это стоит? И как оплатить?")]//div[@class="accordion__panel"]//p'] # Ответ: Сутки — 400 рублей. Оплата курьеру — наличными или картой.
    FAQ_multiple_scooters_accordion = [By.XPATH, './/div[contains(@class, "accordion__button") and contains(., "Хочу сразу несколько самокатов! Так можно?")]'] # Вопросы: Хочу сразу несколько самокатов! Так можно?
    answer_multiple_scooters_accordion_panel = [By.XPATH, './/div[contains(@class, "accordion__item") and contains(., "Хочу сразу несколько самокатов! Так можно?")]//div[@class="accordion__panel"]//p'] # Ответ: Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.
    FAQ_rental_time_accordion = [By.XPATH, './/div[contains(@class, "accordion__button") and contains(., "Как рассчитывается время аренды?")]'] # Вопросы:Как рассчитывается время аренды?
    answer_rental_time_accordion_panel =  [By.XPATH, './/div[contains(@class, "accordion__item") and contains(., "Как рассчитывается время аренды?")]//div[@class="accordion__panel"]//p'] # Ответ: Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.
    FAQ_order_today_accordion = [By.XPATH, './/div[contains(@class, "accordion__button") and contains(., "Можно ли заказать самокат прямо на сегодня?")]'] # Вопросы: Можно ли заказать самокат прямо на сегодня?
    answer_order_today_accordion_panel = [By.XPATH, './/div[contains(@class, "accordion__item") and contains(., "Можно ли заказать самокат прямо на сегодня?")]//div[@class="accordion__panel"]//p'] # Ответ: Только начиная с завтрашнего дня. Но скоро станем расторопнее.
    FAQ_prolong_return_accordion = [By.XPATH, './/div[contains(@class, "accordion__button") and contains(., "Можно ли продлить заказ или вернуть самокат раньше?")]'] # Вопросы: Можно ли продлить заказ или вернуть самокат раньше?
    answer_prolong_return_accordion_panel = [By.XPATH, './/div[contains(@class, "accordion__item") and contains(., "Можно ли продлить заказ или вернуть самокат раньше?")]//div[@class="accordion__panel"]//p'] # Ответ: Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.
    FAQ_charger_accordion = [By.XPATH, './/div[contains(@class, "accordion__button") and contains(., "Вы привозите зарядку вместе с самокатом?")]'] # Вопросы: Вы привозите зарядку вместе с самокатом?
    answer_charger_accordion_panel = [By.XPATH, './/div[contains(@class, "accordion__item") and contains(., "Вы привозите зарядку вместе с самокатом?")]//div[@class="accordion__panel"]//p'] # Ответ: Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.
    FAQ_cancel_order_accordion = [By.XPATH, './/div[contains(@class, "accordion__button") and contains(., "Можно ли отменить заказ?")]'] # Вопросы: Можно ли отменить заказ?
    answer_cancel_order_accordion_panel = [By.XPATH, './/div[contains(@class, "accordion__item") and contains(., "Можно ли отменить заказ?")]//div[@class="accordion__panel"]//p'] # Ответ: Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.
    FAQ_mkad_delivery_accordion = [By.XPATH, './/div[contains(@class, "accordion__button") and contains(., "Я жизу за МКАДом, привезёте?")]'] # Вопросы: Я жизу за МКАДом, привезёте?
    answer_mkad_delivery_accordion_panel = [By.XPATH, './/div[contains(@class, "accordion__item") and contains(., "Я жизу за МКАДом, привезёте?")]//div[@class="accordion__panel"]//p'] # Ответ: Да, обязательно. Всем самокатов! И Москве, и Московской области.
