import time
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from locators.registration_locators import RegistrationLocators
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome()
class TestCreate:
    def test_create_ad_authorizaition(self, driver):
        ## Тест кейс "Создание объявления авторизованным пользователем"##

        # Шаг 1 переход на главную страницу
        driver.get(RegistrationLocators.main_page)

        # Шаг 2 клик по кнопке "Вход и регистрация"    
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationLocators.button_entrance_registration)).click()

        # Шаг 3 заполнение поля "Email"
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationLocators.email)).send_keys("user12@mail.ru")

        # Шаг 4 заполнение поля "Пароль"
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationLocators.password)).send_keys("Wlbcm@")

        # Шаг 5 клик по кнопке "Войти"
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationLocators.button_entrance)).click()
        # Шаг 6 клик на кнопку "Разместить объявление"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.user_avatar))
        WebDriverWait(driver, 15).until(EC.element_to_be_clickable(RegistrationLocators.button_put_ad)).click()

        # Шаг 7 заполнение поля "Название"
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationLocators.name_product)).send_keys("Сказать жизни «ДА!»")

        # Шаг 8 заполнение поля "Описание товара"
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationLocators.description_product)).send_keys("Франкл описывает, как мучительная лагерная повседневность отражалась на душевном состоянии людей")

        # Шаг 9 заполнение поля "Стоимость"
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationLocators.description_price)).send_keys("760")

        # Шаг 10 выбрать из Dropdown «Категорию»
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationLocators.dropdown_category)).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationLocators.select_category)).click()


        # Шаг 11 выбрать из Dropdown «Город»
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationLocators.dropdown_city)).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationLocators.select_city)).click()


        # Шаг 12 выбрать радиобаттон "Состояние товара Б/У"
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationLocators.button_condition_product)).click()


        # Шаг 13 клик по кнопке "Опубликовать"
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationLocators.button_publish)).click()

        # Шаг 14 скролл до профиля пользователя
        scroll_user_avatar = driver.find_element(*RegistrationLocators.user_avatar)
        driver.execute_script("arguments[0].scrollIntoView();", scroll_user_avatar) 

        # Шаг 15 переход в профиль пользователя
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.home_page))
        WebDriverWait(driver, 15).until(EC.element_to_be_clickable(RegistrationLocators.user_avatar)).click()

        # Проверяем, что в блоке "Мои объявления" отображается созданное объявление
        assert "Сказать жизни «ДА!»" in WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.new_advertisement)).text
        
