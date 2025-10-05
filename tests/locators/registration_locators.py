from selenium.webdriver.common.by import By
#Cтраница регистрации
class RegistrationLocators:
    #Главная страница
    main_page = "https://qa-desk.stand.praktikum-services.ru/"
    
    #Кнопка 'Вход и регистрация'
    button_entrance_registration = By.XPATH, ".//button[text()= 'Вход и регистрация']"

    #Кнопка 'Нет аккаунта'
    button_no_account = By.XPATH, ".//button[text()= 'Нет аккаунта']"

    #Поле 'Email'
    email = By.NAME, "email"
    
    #Поле 'Пароль'
    password = By.NAME, "password"
    
    #Поле 'Повторите пароль'
    submit_password = By.NAME, "submitPassword"
    
    #Кнопка 'Создать аккаунт'
    button_create_account = By.XPATH, ".//button[text()= 'Создать аккаунт']"

    # Аватар зарегистрированного пользователя
    user_avatar = By.XPATH, '//button[@class="circleSmall"]'
    
    # Имя пользователя
    user_name = By.XPATH, ".//div/h3[text()= 'User.']"
    
    #Сообщение об ошибке 
    error_message = By.XPATH, ".//div[1]/span"
    
    # Поле "Email" подсвечено красной рамкой
    email_error = By.XPATH, "(.//div[contains(@class,'input_inputError')])[1]"
    
    # Поле "Пароль" подсвечено красной рамкой
    password_error = By.XPATH, "(.//div[contains(@class,'input_inputError')])[2]"
    
    # Поле "Повторите пароль" подсвечено красной рамкой
    submit_password_error = By.XPATH, "(.//div[contains(@class,'input_inputError')])[3]"
    
    # Кнопка "Войти"
    button_entrance = By.XPATH,"//button[text()='Войти']"
    
    # Кнопка "Выйти"
    button_exit = By.XPATH, ".//button[@class='spanGlobal btnSmall']"
    
    # Кнопка "Разместить объявление"
    button_put_ad = By.XPATH, "//*[text()='Разместить объявление']"
    
    # Модальное окно 
    modal_window = By.XPATH, ".//div[5]/form"
    
    # Заголовок в модальном окне "Чтобы разместить объявление, авторизуйтесь"
    heading = By.XPATH, ".//div[1]/h1"
    
    # Поле "Название" при создании объявления
    name_product = By.XPATH, ".//input[@placeholder='Название']"

    # Поле "Описание товара" при создании объявления
    description_product = By.XPATH, ".//textarea[@name='description']"

    # Поле "Стоимость" при создании объявления
    description_price = By.XPATH, ".//input[@name='price']"
    
    # Клик на список "Категория"  
    dropdown_category = By.XPATH,"(//button[contains(@class, 'dropDownMenu_arrowDown')])[1]"
    
    # Выбор из списка "Категория"
    select_category = By.XPATH, ".//span[text()= 'Книги']"
    
    # Клик на список "Город"
    dropdown_city = By.XPATH, "(//button[contains(@class, 'dropDownMenu_arrowDown')])[2]"
                            
    # Выбор из списка "Город"
    select_city = By.XPATH, ".//span[text()= 'Новосибирск']"
    
    # Выбор состояния товара Б/У
    button_condition_product = By.XPATH, "//div[contains(@class, 'radioUnput_inputRegular')]"
    
    # Клик по кнопке "Опубликовать"
    button_publish = By.XPATH, "//button[text()='Опубликовать']"
    
    # Прогрузка профиля
    home_page = By.XPATH, "//*[contains(@class, 'homePage_homepage')]"

    # Проверка отображения опубликованного объявления
    new_advertisement = By.XPATH, ".//div[@class='profilePage_gridAndPaginaton__togPs']"