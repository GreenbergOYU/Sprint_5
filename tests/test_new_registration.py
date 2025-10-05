from selenium.webdriver.support.wait import WebDriverWait
from locators.registration_locators import RegistrationLocators
from selenium.webdriver.support import expected_conditions as EC
import random
class TestRegistraition:
    def test_new_registraition(self, driver):
        email_address = "user" + str(random.randint(10000, 99999)) + "@yandex.ru"

        ## Тест кейс "Регистрация пользователя"##

        # Шаг 1 переход на главную страницу
        driver.get(RegistrationLocators.main_page)

        # Шаг 2 клик по кнопке "Вход и регистрация"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.button_entrance_registration)).click()

        # Шаг 3 клик по кнопке "Нет аккаунта"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.button_no_account)).click()

        # Шаг 3 заполнение поля "Email"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.email)).send_keys(email_address)

        # Шаг 4 заполнение поля "Пароль"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.password)).send_keys("some_password00161")

        # Шаг 5 заполнение поля "Повторите пароль"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.submit_password)).send_keys("some_password00161")

        # Шаг 6 клик по кнопке "Создать аккаунт"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.button_create_account)).click()

        # Проверяем, что отображается "аватар" пользователя и имя "User."
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.user_avatar)).is_displayed()
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.user_name)).text == "User."

 