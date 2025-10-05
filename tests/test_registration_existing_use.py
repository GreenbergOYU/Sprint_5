from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from locators.registration_locators import RegistrationLocators
from selenium.webdriver.support import expected_conditions as EC
class TestExisting:
    def test_registraition_existing_use(self, driver):
        ##Тест кейс "Регистрация уже существующего пользователя"##

        # Шаг 1 переход на главную страницу
        driver.get(RegistrationLocators.main_page)  

        # Шаг 2 клик по кнопке "Вход и регистрация"    
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.button_entrance_registration)).click()

        # Шаг 3 клик по кнопке "Нет аккаунта"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.button_no_account)).click()

        # Шаг 4 заполнение поля "Email"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.email)).send_keys("tomlesson1@pzejw.com")

        # Шаг 5 заполнение поля "Пароль"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.password)).send_keys("some_password00161")

        # Шаг 6 заполнение поля "Повторите пароль"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.submit_password)).send_keys("some_password00161")
        # Шаг 6 клик по кнопке "Создать аккаунт"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.button_create_account)).click()

        # Проверяем, что под полем Email отображается сообщение «Ошибка»
        find_text=WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.error_message)).text
        assert find_text == 'Ошибка'

        # Проверяем, что поля Email, «Пароль», «Повторите пароль» выделены красным
        email_error = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.email_error))
        password_error = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.password_error))
        submit_password_error = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.submit_password_error))
        assert 'rgb(255, 105, 114)' in email_error.value_of_css_property("border")
        assert 'rgb(255, 105, 114)' in password_error.value_of_css_property("border")
        assert 'rgb(255, 105, 114)' in submit_password_error.value_of_css_property("border") 
        
        